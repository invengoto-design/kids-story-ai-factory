# Paste into a Google Colab notebook. Add HF_TOKEN in Colab Secrets or set it securely.
!apt-get update -qq
!apt-get install -y -qq ffmpeg espeak-ng fonts-dejavu-core
!git clone https://github.com/invengoto-design/kids-story-ai-factory.git
%cd kids-story-ai-factory
!pip install -r requirements.txt

from google.colab import drive
drive.mount('/content/drive')

import os
from google.colab import userdata
os.environ["HF_TOKEN"] = userdata.get("HF_TOKEN")
os.environ["HF_REPO_ID"] = "invengoto-design/kids-story-assets"

!python main.py --episode-id ep001 --theme kindness --render --upload-hf
!mkdir -p /content/drive/MyDrive/KidsStoryFactory
!cp -r output/ep001 /content/drive/MyDrive/KidsStoryFactory/
