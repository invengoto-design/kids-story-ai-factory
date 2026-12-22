import os
from huggingface_hub import HfApi

def upload_folder(folder, path_in_repo):
    token = os.environ.get("HF_TOKEN")
    repo_id = os.environ.get("HF_REPO_ID")
    if not token or not repo_id:
        raise RuntimeError("Set HF_TOKEN and HF_REPO_ID environment variables.")
    api = HfApi(token=token)
    api.create_repo(repo_id=repo_id, repo_type="dataset", private=True, exist_ok=True)
    api.upload_folder(
        folder_path=folder,
        repo_id=repo_id,
        repo_type="dataset",
        path_in_repo=path_in_repo,
        ignore_patterns=["*.wav", "silent.mp4"]
    )
    return f"https://huggingface.co/datasets/{repo_id}"
