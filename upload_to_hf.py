import os
from huggingface_hub import HfApi, create_repo

# Configuration
token = os.getenv("HF_TOKEN")
if not token:
    print("[ERROR] Hugging Face write token not found. Please set the HF_TOKEN environment variable.")
    exit(1)

repo_id = "Lokesh131/smarttriage-models"
local_dir = "models"

print(f"[START] Initializing upload to Hugging Face: {repo_id}")
api = HfApi(token=token)

# Step 1: Create the repository if it doesn't exist
try:
    create_repo(repo_id, token=token, private=True, exist_ok=True)
    print(f"[OK] Repository {repo_id} is ready (set to Private)")
except Exception as e:
    print(f"[WARN] Note on repo creation: {e}")

# Step 2: Upload the models folder
print(f"[WAIT] Uploading files from {local_dir} (this may take a minute due to large files)...")
try:
    api.upload_folder(
        folder_path=local_dir,
        repo_id=repo_id,
        repo_type="model"
    )
    print("[SUCCESS] All models successfully uploaded to Hugging Face.")
except Exception as e:
    print(f"[ERROR] Failed to upload: {e}")
