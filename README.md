# Kids Story AI Factory (cloud-first, €0 target)

A reproducible starter for producing illustrated children's stories, rendering them with FFmpeg,
storing assets on Hugging Face Hub, and optionally publishing through official YouTube and
Instagram APIs.

## What this starter does

- Creates an original, structured five-minute story from a configurable story template.
- Renders 25 illustrated scenes using Pillow (no paid image-generation API).
- Creates narration with `espeak-ng` when installed; otherwise writes a narration script and
  stops before rendering audio-dependent video.
- Assembles a 1920x1080 MP4 with FFmpeg, narration, subtitles and gentle pan/zoom.
- Creates a 9:16 vertical cut for Instagram.
- Uploads artifacts to a Hugging Face **private dataset repository** by default.
- Provides opt-in YouTube and Instagram publishing modules.

## Important limits / honest expectations

- This is a working starter pipeline, not a guarantee of three finished episodes every day.
  Free GPU/notebook quotas are variable. This illustrated Pillow/FFmpeg workflow is mostly CPU
  work; enable a GPU only if you later add a GPU-dependent model.
- Hugging Face free private storage is limited (currently documented as 100 GB for free users).
  Public storage is best-effort. Large videos count toward quota. Check current limits.
- Instagram's publishing API needs a publicly fetchable media URL. A private Hugging Face
  repository cannot be fetched by Meta. For Instagram API publishing, use a public Hugging Face
  dataset repository only if you are comfortable making media public, or provide another
  public HTTPS media host. No private-token URL is assumed to work.
- YouTube API upload requires Google OAuth consent and API enablement. New/unverified API
  projects may have upload restrictions. `madeForKids` is set true in the sample uploader.
- Instagram publishing requires an eligible professional account, app setup, permissions and
  a valid access token. API access/approval is not guaranteed.
- No service can guarantee virality. Every episode should be reviewed before publication,
  especially because the audience is children.

## 1. Create accounts

1. Create a GitHub repository and upload this project.
2. Create a Hugging Face account and a **private Dataset repository** named
   `kids-story-assets` (or set `HF_REPO_ID` to your own `username/repo`).
3. Create a Hugging Face read/write token and store it as a Kaggle Secret named `HF_TOKEN`.
4. Create a Kaggle notebook, add this GitHub repo as input or clone it, and add secrets:
   `HF_TOKEN`, plus publishing credentials only after manual testing.
5. For optional backup, create a Google Drive folder. Colab can mount Drive; Kaggle does not
   provide a general always-on Google Drive mount. Use HF as the primary storage in Kaggle.

## 2. Run locally in a notebook / Kaggle

Install system tools in a Kaggle notebook cell:

```bash
!apt-get update -qq
!apt-get install -y -qq ffmpeg espeak-ng fonts-dejavu-core
!pip install -r requirements.txt
```

Set environment variables (use Kaggle Secrets; never commit secrets):

```python
import os
os.environ["HF_REPO_ID"] = "YOUR_HF_USERNAME/kids-story-assets"
# HF_TOKEN should come from Kaggle Secrets, not a literal string.
```

Generate one episode:

```bash
python main.py --episode-id ep001 --theme kindness --render
```

The output appears in `output/ep001/`. Upload it to Hugging Face:

```bash
python main.py --episode-id ep001 --theme kindness --render --upload-hf
```

For a quick smoke test without audio/rendering:

```bash
python main.py --episode-id smoke001 --theme sharing
```

## 3. Hugging Face storage

Use a private dataset repository for unpublished scripts and assets. Uploading the final video
to a private repo is suitable for storage, but it does **not** make a usable public media URL for
Instagram publishing. The code intentionally does not make your repository public.

Create the repo at https://huggingface.co/new-dataset and create a token at
https://huggingface.co/settings/tokens.

## 4. YouTube publishing (optional)

1. In Google Cloud Console, create a project and enable YouTube Data API v3.
2. Configure OAuth consent screen and create an OAuth Client ID (Desktop app).
3. Download the OAuth client JSON as `client_secret.json` into the project root (do not commit).
4. Install requirements and run:

```bash
python publishing/youtube_upload.py output/ep001/episode.mp4 \
  --title "The Little Lantern" \
  --description "An original story about kindness." \
  --made-for-kids
```

The first run opens an OAuth flow. For unattended publishing, securely persist the generated
`youtube_token.json` as a secret/file in your cloud environment. Refresh-token handling and
Google OAuth verification policies may affect unattended operation.

## 5. Instagram Reels publishing (optional)

Requirements:
- Instagram professional account and eligible Meta app/API access.
- `IG_USER_ID` and a valid `IG_ACCESS_TOKEN`.
- `IG_PUBLIC_VIDEO_URL`: an HTTPS URL Meta can fetch without authentication. This must point
  directly to an MP4; a private HF repo URL will not work.
- The media should be publicly available and accessible while Meta processes it.

Set secrets in the notebook environment and run:

```bash
export IG_USER_ID="..."
export IG_ACCESS_TOKEN="..."
python publishing/instagram_publish.py \
  --video-url "https://YOUR-PUBLIC-HOST/path/reel.mp4" \
  --caption "A little story about kindness. #kindness #kidsstories"
```

The script uses the Instagram Graph API container + publish flow. API versions and permissions
can change; check Meta's current documentation before production use.

## 6. Google Drive backup (Colab)

In Colab:

```python
from google.colab import drive
drive.mount('/content/drive')
```

Then copy output:

```bash
!mkdir -p /content/drive/MyDrive/KidsStoryFactory
!cp -r output/ep001 /content/drive/MyDrive/KidsStoryFactory/
```

Do not put OAuth tokens or Hugging Face tokens in Drive folders shared with others.

## 7. Recommended production controls

- Start with one episode per day and manually approve it.
- Run a duplicate check using `episode_id` and the publishing ledger.
- Check every rendered MP4 with `ffprobe`.
- Keep music off until you have a properly licensed, child-safe track. This starter uses no music.
- Add language variants only after the English pipeline is stable.
- For a three-episode schedule, create three distinct episodes in the queue; do not clone a story
  and merely change names.
