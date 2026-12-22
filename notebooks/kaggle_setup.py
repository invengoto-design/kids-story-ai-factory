# Paste into a Kaggle Notebook cell. Add HF_TOKEN using Kaggle Secrets.
!apt-get update -qq
!apt-get install -y -qq ffmpeg espeak-ng fonts-dejavu-core
!git clone https://github.com/invengoto-design/kids-story-ai-factory.git
%cd kids-story-ai-factory
!pip install -r requirements.txt

from kaggle_secrets import UserSecretsClient
import os
secrets = UserSecretsClient()
os.environ["HF_TOKEN"] = secrets.get_secret("HF_TOKEN")
os.environ["HF_REPO_ID"] = "invengoto-design/kids-story-assets"

!python main.py --episode-id ep001 --theme kindness --render --upload-hf
