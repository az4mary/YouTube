# Cloud YouTube Live code templates

These are **final-stage scaffolds only**. They have not been deployed, connected to a channel, run against the YouTube API, or used to start a broadcast.

## Target architecture

1. **GitHub private repository** stores source, configuration templates, IaC and tests. No OAuth tokens, stream keys or production media are committed.
2. **GitHub Actions** performs linting, container builds and cloud deployment/control tasks. It is not the video encoder.
3. **Google Cloud Storage** stores the approved, checksum-verified master and manifest.
4. **Google Compute Engine** runs FFmpeg to transmit the master in real time over RTMPS. An instance startup/service manager restarts a failed process and emits health logs without exposing the stream key.
5. **Google Secret Manager** stores the OAuth refresh credentials and the per-broadcast RTMPS ingestion address/stream name.
6. **YouTube Data API Live Streaming resources** create the scheduled broadcast and ingestion stream, bind them, verify active stream health, transition to testing/live and finally complete.
7. **Cloud Monitoring/Logging** tracks VM health, encoder exit code, stream health, dropped frames, API errors and broadcast state.

## Files

- `oauth_service.py`: one-time browser OAuth consent/callback service; store the refresh token JSON in Secret Manager. Deploy behind owner-only access (Google Cloud IAP or equivalent), with a registered HTTPS callback.
- `youtube_live_api.py`: create and bind resources, read broadcast status, and transition a prepared broadcast. Write operations require `--confirm`. State IDs are stored in a private file on the VM to reduce duplicate creation risk.
- `ffmpeg_stream.sh`: read RTMPS ingestion values from Secret Manager and send the approved master. Shell tracing is disabled to avoid logging the stream key.
- `requirements.txt`: Python dependencies.
- `../github_workflows/validate-cloud-code.yml`: basic GitHub validation; no deployment, API calls or broadcast creation.

## Cloud setup sequence (performed only at final-stage authorization)

1. Create a Google Cloud project and enable billing, Compute Engine, Cloud Run (for OAuth callback), Secret Manager, Cloud Storage, Artifact Registry, Cloud Build and the YouTube Data API v3.
2. Configure YouTube Data API OAuth consent and a Web application OAuth client. Register the exact HTTPS callback URL. The OAuth scope is `https://www.googleapis.com/auth/youtube`. User consent is required; an API key alone cannot create or manage a private broadcast.
3. Pre-create secrets: `youtube-oauth-client` (the OAuth web-client JSON), `youtube-oauth-credentials` (empty secret for authorized-user token versions), and `youtube-live-ingest` (empty secret for stream connection data). Grant only the relevant Cloud Run/VM service accounts access; separate secret access where practical.
4. Deploy `oauth_service.py` behind IAP/owner authentication. Owner visits `/oauth/start`, grants channel-specific access, and returns to `/oauth/callback`. Refresh-token JSON is written to Secret Manager. Do not put the token in GitHub Secrets unless there is a compelling architecture reason; Secret Manager is preferred.
5. Upload the approved final master and manifest to a private GCS bucket. Verify checksum, duration, frame rate, codec, audio channels, captions, archival rights and credits.
6. On the VM, install FFmpeg, `gcloud`, `jq`, and this code. Mount/use a private state directory with mode `0700` and `STATE_FILE=/var/lib/old-wiring/live-state.json`.
7. Create one broadcast and one stream (private/unlisted test first):

   ```bash
   python youtube_live_api.py prepare \\
     --title 'Old Wiring — Complete Donald Trump History' \\
     --description 'A source-led chronological documentary.' \\
     --scheduled-start '2027-01-20T01:00:00Z' \\
     --privacy private --confirm
   ```

8. Start FFmpeg from the VM with `MASTER_PATH` pointed at the GCS-downloaded master. Wait until YouTube reports `streamStatus=active`, then call:

   ```bash
   python youtube_live_api.py transition --status testing --confirm
   python youtube_live_api.py status
   ```

   After private/unlisted monitoring, exact channel, title, video, audio, captions and rights checks, the final public transition is an independent production action:

   ```bash
   python youtube_live_api.py transition --status live --confirm
   ```

9. After FFmpeg exits cleanly at end-of-file, call:

   ```bash
   python youtube_live_api.py transition --status complete --confirm
   ```

10. Record the broadcast URL, API resource IDs, VM/region, final master checksum, encoder log, monitoring outcome and YouTube archive/VOD status. Rotate or retire the ingestion secret after completion.

The example scheduled timestamp above is illustrative only; final scheduling is selected at release time. The code must be updated for current API quotas, YouTube eligibility, recommended encoder settings, account permissions and the exact master file before use.

## Why not Colab or a GitHub runner as the live encoder?

Colab is suitable for a prototype or short test but its notebook sessions are dynamic and can time out. GitHub-hosted runners are designed for finite jobs (the standard maximum job duration is limited); they should validate code, build images and deploy infrastructure, not host a continuous media encoder. A dedicated, monitored VM is a more controllable choice for a scheduled stream.

## Critical limitations

- The currently connected vidIQ channel label differs from the approved Old Wiring public brand. Do not authorize YouTube writes until the intended channel is verified.
- YouTube Live API writes and public exposure require OAuth authorization for the correct channel, live-streaming eligibility and suitable API quota.
- The encoder profile in `ffmpeg_stream.sh` is a baseline template, not a guarantee. Match it to the actual master and current YouTube ingest recommendations at final deployment.
- A broadcast created as private does not become public merely because the encoder starts. The status transition is explicit.
- A single continuous broadcast is the intended no-interruption viewer experience. Separately uploaded playlist parts may buffer or show a transition; a playlist cannot guarantee a seamless handoff.
- Never store stream keys, refresh tokens or source files in a public repository or log them in CI output.

### VM process supervision

`old-wiring-ffmpeg.service` is a systemd template for the encoder process. At deployment, set the unprivileged `oldwiring` account, install the script at `/opt/old-wiring/ffmpeg_stream.sh`, create a restricted `/etc/old-wiring/stream.env`, and grant the VM service account access only to the required GCS object and `youtube-live-ingest` secret. Do not put the stream key in the environment file; the script fetches it at runtime from Secret Manager. The final deployment must add an explicit one-shot EOF/complete action to the runbook after FFmpeg exits cleanly.
