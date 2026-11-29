#!/usr/bin/env bash
# Release-stage cloud VM script. Reads ingestion credentials from Secret Manager.
# Do not enable shell tracing (-x); streamName is a live broadcast credential.
set -euo pipefail
set +x

: "${GCP_PROJECT_ID:?Set GCP_PROJECT_ID}"
: "${YOUTUBE_LIVE_INGEST_SECRET:=youtube-live-ingest}"
: "${MASTER_PATH:?Set MASTER_PATH to the approved master file on the VM}"

INGEST_JSON="$(gcloud secrets versions access latest \
  --project "$GCP_PROJECT_ID" \
  --secret "$YOUTUBE_LIVE_INGEST_SECRET")"
INGEST_ADDRESS="$(jq -r '.rtmpsIngestionAddress' <<<"$INGEST_JSON")"
STREAM_NAME="$(jq -r '.streamName' <<<"$INGEST_JSON")"
unset INGEST_JSON

if [[ -z "$INGEST_ADDRESS" || "$INGEST_ADDRESS" == "null" || -z "$STREAM_NAME" || "$STREAM_NAME" == "null" ]]; then
  echo "Missing RTMPS connection values in Secret Manager." >&2
  exit 2
fi

# TRANSCODE=copy is permitted only after preflight confirms that the master
# already matches current YouTube ingest requirements. Otherwise transcode.
if [[ "${TRANSCODE_MODE:-transcode}" == "copy" ]]; then
  exec ffmpeg -hide_banner -loglevel warning -re -i "$MASTER_PATH" \
    -map 0:v:0 -map '0:a:0?' -c:v copy -c:a copy \
    -f flv "${INGEST_ADDRESS%/}/${STREAM_NAME}"
else
  # Baseline only. At final deployment, calculate output profile from the
  # approved master and the then-current YouTube encoder guidance.
  exec ffmpeg -hide_banner -loglevel warning -re -i "$MASTER_PATH" \
    -map 0:v:0 -map '0:a:0?' \
    -c:v libx264 -preset veryfast -pix_fmt yuv420p \
    -r "${OUTPUT_FPS:-30}" -g "${GOP_SIZE:-60}" \
    -b:v "${VIDEO_BITRATE:-4500k}" -maxrate "${VIDEO_MAXRATE:-4500k}" \
    -bufsize "${VIDEO_BUFSIZE:-9000k}" \
    -c:a aac -b:a "${AUDIO_BITRATE:-160k}" -ar 44100 \
    -f flv "${INGEST_ADDRESS%/}/${STREAM_NAME}"
fi
