# Remote YouTube Live broadcast architecture — final production stage

**Status:** Architecture and code scaffold prepared in Phase 3; not deployed, not authenticated, and not used to create or start a broadcast. Actual launch remains a final-stage action after master approval, channel identity confirmation and authorization.

## Viewer goal

Deliver the complete approved documentary in one continuous YouTube Live event with a replay/VOD retained when YouTube processing allows. This is the strongest path to the desired uninterrupted experience. A playlist of separately uploaded videos is the fallback, but YouTube cannot guarantee that the transition between different video IDs will be invisible or buffer-free.

## Recommended off-PC architecture

```text
GitHub private repo
  ├── source + tests + IaC + manifests
  └── GitHub Actions (validate / build / deploy / initiate finite commands)
           │ OIDC / Workload Identity Federation
           ▼
Google Cloud project
  ├── GCS private bucket (approved master + checksum + asset-rights manifest)
  ├── Secret Manager (OAuth refresh credentials + RTMPS ingest key)
  ├── Cloud Run behind IAP (one-time YouTube OAuth consent/callback)
  ├── Compute Engine VM (persistent FFmpeg encoder + systemd supervisor)
  └── Cloud Logging / Monitoring (health, encoder exit, stream status, alerts)
           │ RTMPS
           ▼
YouTube Live Streaming API
  ├── liveBroadcasts.insert
  ├── liveStreams.insert
  ├── liveBroadcasts.bind
  ├── active stream health check
  ├── liveBroadcasts.transition (testing → live)
  └── liveBroadcasts.transition (complete)
```

Google Compute Engine is the recommended encoder host. AWS EC2 is a viable alternative, but using one cloud reduces the operational surface. GitHub Actions deploys and runs finite control/validation jobs; it does not hold an FFmpeg process open. Google Colab is for experiments only, not production uptime or a scheduled premiere.

## Lifecycle

1. Confirm the Old Wiring YouTube channel identity and Live eligibility. The connected vidIQ account currently reports an “Odd Wiring” label, so do not infer the intended channel or call write APIs until the owner verifies the destination.
2. Complete one-time OAuth owner consent using the YouTube Data API scope. Store the refresh token in Secret Manager and restrict access with a dedicated service account.
3. Upload the rights-cleared master and manifest to private GCS. Validate checksum, audio, captions, frame rate, codec, archival credits and playback.
4. Use `youtube_live_api.py prepare` to create a scheduled broadcast and its RTMPS ingestion stream, then bind them. Persist resource IDs in a restricted VM state file to prevent duplicate creation after restarts.
5. Download/stream the master from GCS on Compute Engine. Start FFmpeg against the API-returned RTMPS address and stream name; never hard-code the key.
6. Poll `liveStreams.list` until `status.streamStatus == active`. Move to `testing`, verify monitor stream and AV sync, then explicitly transition to `live` at the authorized time.
7. At EOF, gracefully stop the encoder and transition the broadcast to `complete`. Check VOD/archive processing and save the release log.

## API and security details

- `liveBroadcasts.insert` creates the event and requires a title, scheduled start time and privacy status.
- `liveStreams.insert` creates an ingestion resource; set a supported ingestion type, resolution and frame rate. The API returns the primary RTMPS address and stream name. Store the latter only in Secret Manager.
- `liveBroadcasts.bind` associates the broadcast with the stream.
- Before `testing` or `live`, confirm the bound stream reports `active`; `transition` is not a substitute for starting the encoder.
- `liveBroadcasts.transition` supports `testing`, `live` and `complete`.
- Create a private/unlisted test event first. Public exposure is a deliberate final step.
- GitHub OIDC / Workload Identity Federation avoids long-lived cloud service-account keys in GitHub.
- Separate rights metadata from YouTube publishing metadata; do not schedule or publish media before rights verification.

## Code templates

See `05_publish/code_templates/`:
- `oauth_service.py` — one-time owner OAuth callback; stores credentials in Secret Manager.
- `youtube_live_api.py` — create/bind/read/transition resources; write operations require explicit `--confirm`.
- `ffmpeg_stream.sh` — cloud encoder with ingestion values read from Secret Manager and no shell tracing.
- `requirements.txt` — dependencies.
- `README.md` — setup sequence, security notes and final-stage commands.
- `github_workflows/validate-cloud-code.yml` — code validation workflow only; no deployment or broadcast calls.

The templates are not production-ready until the actual cloud project, OAuth client, verified channel, stream eligibility, quota, master encoding profile, VM startup/monitoring and YouTube API state machine have been validated.

## Cost/uptime tradeoffs

A GCE VM is billed while it runs; start it close to the scheduled event and shut it down after VOD verification if no other work is needed. Store media in GCS and keep the object private. Estimate the VM, disk, egress, storage and API quota against expected runtime only after the source-derived final master is approved; the film’s duration is not a preset cap.

## Official documentation

- Live Streaming API overview: https://developers.google.com/youtube/data/live/getting-started
- LiveBroadcasts resource: https://developers.google.com/youtube/data/live/reference/rest/v3/liveBroadcasts
- Create broadcast: https://developers.google.com/youtube/data/live/reference/rest/v3/liveBroadcasts/insert
- Bind broadcast: https://developers.google.com/youtube/data/live/reference/rest/v3/liveBroadcasts/bind
- Transition broadcast: https://developers.google.com/youtube/data/live/reference/rest/v3/liveBroadcasts/transition
- LiveStreams resource and RTMPS fields: https://developers.google.com/youtube/data/live/reference/rest/v3/liveStreams
- RTMPS ingest guidance: https://developers.google.com/youtube/data/live/guides/rtmps-ingestion
- GitHub Actions and usage limits: https://docs.github.com/en/actions/administering-github-actions/usage-limits-billing-and-administration
- GitHub OIDC → Google Cloud: https://github.com/google-github-actions/auth
- Google Colab FAQ: https://research.google.com/colaboratory/faq.html

## Final-stage gate

The owner has not authorized live-broadcast creation, channel writes, OAuth consent, cloud billing or deployment. These code templates are a planned final deliverable only. Do not execute them as part of Phase 3.
