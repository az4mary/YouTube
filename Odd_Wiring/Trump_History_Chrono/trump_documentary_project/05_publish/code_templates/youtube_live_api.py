#!/usr/bin/env python3
"""Create and control a YouTube Live broadcast from a cloud VM.

This is a release-stage template. It is deliberately inert unless a write
command is called with --confirm. Do not put OAuth refresh tokens or stream
keys in this file, a Git repository, GitHub Actions logs, or command output.

Expected Secret Manager secrets (pre-created by the deployment operator):
  YOUTUBE_OAUTH_CREDENTIALS_SECRET: Google authorized-user credential JSON
  YOUTUBE_LIVE_INGEST_SECRET: JSON containing RTMPS ingestion address + stream name

Expected environment:
  GCP_PROJECT_ID
  YOUTUBE_OAUTH_CREDENTIALS_SECRET (optional; default below)
  YOUTUBE_LIVE_INGEST_SECRET (optional; default below)
  STATE_FILE (optional; default below)
"""
from __future__ import annotations

import argparse
import json
import logging
import os
import pathlib
import sys
import time
from datetime import datetime, timezone
from typing import Any

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google.cloud import secretmanager
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

SCOPES = ["https://www.googleapis.com/auth/youtube"]
OAUTH_SECRET = os.getenv("YOUTUBE_OAUTH_CREDENTIALS_SECRET", "youtube-oauth-credentials")
INGEST_SECRET = os.getenv("YOUTUBE_LIVE_INGEST_SECRET", "youtube-live-ingest")
STATE_FILE = pathlib.Path(os.getenv("STATE_FILE", "/var/lib/old-wiring/live-state.json"))
API_SERVICE = "youtube"
API_VERSION = "v3"

logging.basicConfig(level=os.getenv("LOG_LEVEL", "INFO"), format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger("old-wiring-live")


def project_id() -> str:
    value = os.getenv("GCP_PROJECT_ID")
    if not value:
        raise RuntimeError("Set GCP_PROJECT_ID in the cloud runtime environment.")
    return value


def sm_client() -> secretmanager.SecretManagerServiceClient:
    return secretmanager.SecretManagerServiceClient()


def read_secret(secret_name: str) -> bytes:
    name = f"projects/{project_id()}/secrets/{secret_name}/versions/latest"
    response = sm_client().access_secret_version(request={"name": name})
    return response.payload.data


def add_secret_version(secret_name: str, payload: bytes) -> None:
    parent = f"projects/{project_id()}/secrets/{secret_name}"
    sm_client().add_secret_version(
        request={"parent": parent, "payload": {"data": payload}}
    )


def youtube_client():
    info = json.loads(read_secret(OAUTH_SECRET).decode("utf-8"))
    credentials = Credentials.from_authorized_user_info(info, scopes=SCOPES)
    if credentials.expired and credentials.refresh_token:
        credentials.refresh(Request())
    if not credentials.valid:
        raise RuntimeError("YouTube OAuth credentials are not valid or have no refresh token.")
    return build(API_SERVICE, API_VERSION, credentials=credentials, cache_discovery=False)


def load_state() -> dict[str, Any]:
    if not STATE_FILE.exists():
        return {}
    return json.loads(STATE_FILE.read_text(encoding="utf-8"))


def save_state(state: dict[str, Any]) -> None:
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    tmp = STATE_FILE.with_suffix(".tmp")
    tmp.write_text(json.dumps(state, indent=2), encoding="utf-8")
    os.chmod(tmp, 0o600)
    tmp.replace(STATE_FILE)
    os.chmod(STATE_FILE, 0o600)


def validate_rfc3339(value: str) -> str:
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise argparse.ArgumentTypeError("Use an ISO-8601/RFC3339 datetime, e.g. 2027-01-20T01:00:00Z") from exc
    if parsed.tzinfo is None:
        raise argparse.ArgumentTypeError("Scheduled time must include a timezone or Z.")
    return parsed.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def prepare(args: argparse.Namespace) -> None:
    if not args.confirm:
        raise RuntimeError("Refusing to create broadcast resources without --confirm.")
    state = load_state()
    if state.get("broadcast_id") and state.get("stream_id"):
        raise RuntimeError("A broadcast/stream pair already exists in the state file. Reuse it; do not create duplicates.")

    yt = youtube_client()
    now = datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
    state.setdefault("created_at_utc", now)
    state["title"] = args.title
    state["scheduled_start_time"] = args.scheduled_start
    state["privacy"] = args.privacy
    save_state(state)

    if not state.get("broadcast_id"):
        body = {
            "snippet": {
                "title": args.title,
                "description": args.description,
                "scheduledStartTime": args.scheduled_start,
            },
            "status": {"privacyStatus": args.privacy},
            "contentDetails": {
                "enableDvr": True,
                "enableEmbed": True,
                "enableAutoStart": False,
                "enableAutoStop": False,
                "recordFromStart": True,
                "monitorStream": {"enableMonitorStream": True},
            },
        }
        broadcast = yt.liveBroadcasts().insert(
            part="snippet,status,contentDetails", body=body
        ).execute()
        state["broadcast_id"] = broadcast["id"]
        state["broadcast_url"] = f"https://www.youtube.com/watch?v={broadcast['id']}"
        save_state(state)
        log.info("Created broadcast resource %s", state["broadcast_id"])

    if not state.get("stream_id"):
        stream_body = {
            "snippet": {"title": f"{args.title} — ingestion"},
            "cdn": {
                "ingestionType": "rtmp",
                "resolution": args.resolution,
                "frameRate": args.frame_rate,
            },
            "contentDetails": {"isReusable": False},
        }
        stream = yt.liveStreams().insert(
            part="snippet,cdn,contentDetails", body=stream_body
        ).execute()
        ingestion = stream.get("cdn", {}).get("ingestionInfo", {})
        address = ingestion.get("rtmpsIngestionAddress")
        stream_name = ingestion.get("streamName")
        if not address or not stream_name:
            raise RuntimeError("YouTube did not return an RTMPS ingestion address and stream name.")
        state["stream_id"] = stream["id"]
        save_state(state)
        # Store the ingest secret only in Secret Manager; never log or print it.
        add_secret_version(
            INGEST_SECRET,
            json.dumps({"rtmpsIngestionAddress": address, "streamName": stream_name}).encode("utf-8"),
        )
        log.info("Created stream resource %s; ingest details saved to Secret Manager.", state["stream_id"])

    if not state.get("bound"):
        yt.liveBroadcasts().bind(
            part="id,contentDetails,status", id=state["broadcast_id"], streamId=state["stream_id"]
        ).execute()
        state["bound"] = True
        save_state(state)
        log.info("Bound broadcast to stream.")

    log.info("Prepared broadcast resource. Broadcast URL: %s", state.get("broadcast_url"))


def get_stream_status(yt, stream_id: str) -> dict[str, Any]:
    response = yt.liveStreams().list(part="id,status,cdn", id=stream_id).execute()
    items = response.get("items", [])
    if not items:
        raise RuntimeError("The stream resource was not found for the saved stream ID.")
    return items[0]


def transition(args: argparse.Namespace) -> None:
    state = load_state()
    if not state.get("broadcast_id") or not state.get("stream_id") or not state.get("bound"):
        raise RuntimeError("Broadcast and stream must be prepared and bound first.")
    if not args.confirm:
        raise RuntimeError(f"Refusing transition to {args.status} without --confirm.")
    yt = youtube_client()
    if args.status in {"testing", "live"}:
        stream = get_stream_status(yt, state["stream_id"])
        stream_status = stream.get("status", {}).get("streamStatus", "unknown")
        if stream_status != "active":
            raise RuntimeError(
                f"YouTube stream is not active (streamStatus={stream_status}). Start the RTMPS encoder and retry."
            )
    if args.status == "live" and state.get("privacy") == "private":
        log.warning("The broadcast was created private; confirm the intended privacy state in YouTube Studio before going live.")
    result = yt.liveBroadcasts().transition(
        part="id,snippet,status", id=state["broadcast_id"], broadcastStatus=args.status
    ).execute()
    state["last_transition"] = args.status
    state["last_transition_at_utc"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
    save_state(state)
    log.info("Broadcast transition accepted: %s", result.get("status", {}).get("lifeCycleStatus", "unknown"))


def status(args: argparse.Namespace) -> None:
    state = load_state()
    if not state.get("broadcast_id") or not state.get("stream_id"):
        print("No saved broadcast/stream resources.")
        return
    yt = youtube_client()
    stream = get_stream_status(yt, state["stream_id"])
    broadcast = yt.liveBroadcasts().list(part="id,snippet,status", id=state["broadcast_id"]).execute().get("items", [])
    result = {
        "broadcast_id": state["broadcast_id"],
        "broadcast_url": state.get("broadcast_url"),
        "broadcast_status": broadcast[0].get("status", {}).get("lifeCycleStatus") if broadcast else "not-found",
        "stream_id": state["stream_id"],
        "stream_status": stream.get("status", {}).get("streamStatus"),
        "stream_health": stream.get("status", {}).get("healthStatus", {}).get("status"),
    }
    print(json.dumps(result, indent=2))


def main() -> int:
    parser = argparse.ArgumentParser(description="Cloud-side YouTube Live resource manager")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("prepare", help="Create and bind a scheduled broadcast and RTMPS stream")
    p.add_argument("--title", required=True)
    p.add_argument("--description", default="")
    p.add_argument("--scheduled-start", required=True, type=validate_rfc3339)
    p.add_argument("--privacy", choices=["private", "unlisted", "public"], default="private")
    p.add_argument("--resolution", choices=["720p", "1080p", "1440p", "2160p", "variable"], default="1080p")
    p.add_argument("--frame-rate", choices=["30fps", "60fps", "variable"], default="30fps")
    p.add_argument("--confirm", action="store_true", help="Explicitly allow API resource creation")
    p.set_defaults(func=prepare)

    t = sub.add_parser("transition", help="Move a prepared broadcast to testing, live or complete")
    t.add_argument("--status", choices=["testing", "live", "complete"], required=True)
    t.add_argument("--confirm", action="store_true", help="Explicitly allow broadcast state change")
    t.set_defaults(func=transition)

    st = sub.add_parser("status", help="Read current broadcast and stream states")
    st.set_defaults(func=status)

    args = parser.parse_args()
    try:
        args.func(args)
        return 0
    except (HttpError, RuntimeError, ValueError, KeyError, json.JSONDecodeError) as exc:
        log.error("Operation failed: %s", exc)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
