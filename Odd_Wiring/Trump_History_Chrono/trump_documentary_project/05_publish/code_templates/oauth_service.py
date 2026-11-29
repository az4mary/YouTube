#!/usr/bin/env python3
"""Minimal Cloud Run OAuth callback service for YouTube channel authorization.

Place behind Google Cloud IAP or equivalent owner-only access. The OAuth client
JSON and resulting authorized-user credentials live only in Secret Manager.
Set these environment variables in Cloud Run:
  GCP_PROJECT_ID
  YOUTUBE_OAUTH_CLIENT_SECRET (secret name holding OAuth web-client JSON)
  YOUTUBE_OAUTH_CREDENTIALS_SECRET (pre-created secret name for token versions)
  OAUTH_REDIRECT_URI (registered HTTPS callback URL)
  FLASK_SESSION_SECRET (random secret stored in Secret Manager)

This service is a release-stage template and has not been deployed or run.
"""
import json
import os
from flask import Flask, abort, redirect, request, session
from google.cloud import secretmanager
from google_auth_oauthlib.flow import Flow

SCOPES = ["https://www.googleapis.com/auth/youtube"]
PROJECT = os.environ["GCP_PROJECT_ID"]
CLIENT_SECRET = os.getenv("YOUTUBE_OAUTH_CLIENT_SECRET", "youtube-oauth-client")
TOKEN_SECRET = os.getenv("YOUTUBE_OAUTH_CREDENTIALS_SECRET", "youtube-oauth-credentials")
REDIRECT_URI = os.environ["OAUTH_REDIRECT_URI"]

app = Flask(__name__)
app.secret_key = os.environ["FLASK_SESSION_SECRET"]
app.config.update(SESSION_COOKIE_SECURE=True, SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SAMESITE="Lax")
sm = secretmanager.SecretManagerServiceClient()


def secret_bytes(name: str) -> bytes:
    result = sm.access_secret_version(request={"name": f"projects/{PROJECT}/secrets/{name}/versions/latest"})
    return result.payload.data


def save_token_json(data: bytes) -> None:
    sm.add_secret_version(
        request={
            "parent": f"projects/{PROJECT}/secrets/{TOKEN_SECRET}",
            "payload": {"data": data},
        }
    )


def make_flow(state=None):
    client_config = json.loads(secret_bytes(CLIENT_SECRET).decode("utf-8"))
    flow = Flow.from_client_config(client_config, scopes=SCOPES, state=state)
    flow.redirect_uri = REDIRECT_URI
    return flow


@app.get("/oauth/start")
def oauth_start():
    flow = make_flow()
    url, state = flow.authorization_url(
        access_type="offline", include_granted_scopes="true", prompt="consent"
    )
    session["oauth_state"] = state
    return redirect(url)


@app.get("/oauth/callback")
def oauth_callback():
    expected = session.pop("oauth_state", None)
    returned = request.args.get("state")
    if not expected or not returned or expected != returned:
        abort(400, "OAuth state validation failed")
    flow = make_flow(state=expected)
    flow.fetch_token(authorization_response=request.url)
    if not flow.credentials.refresh_token:
        abort(400, "No refresh token was returned. Revoke this app's access and repeat with consent prompt.")
    save_token_json(flow.credentials.to_json().encode("utf-8"))
    return "YouTube authorization stored in Secret Manager. You may close this tab."


@app.get("/healthz")
def healthz():
    return {"status": "ok"}
