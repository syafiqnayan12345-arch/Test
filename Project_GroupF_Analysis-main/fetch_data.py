## Fetch Data
from datetime import datetime, timezone
import json
from pathlib import Path
import pandas as pd

# Define target directory and manifest output path
RAW_DIR = Path("data/raw")
MANIFEST_PATH = RAW_DIR / "MANIFEST.json"

# Configure official OpenDOSM direct CSV download source
SOURCES = {
    "lfs_state_sex": {
        "url": "https://storage.dosm.gov.my/labour/lfs_state_sex.csv",
        "filename": "lfs_state_sex.csv",
        "description": "Annual Labour Force Statistics by State and Sex (OpenDOSM)",
    }
}

def fetch_data():
    df = pd.read_csv("data/raw/lfs_state_sex.csv")
    print("Data set is loaded successfully")

    records = []

    for name, meta in SOURCES.items():
        ## Set destination path for the downloaded file
        destination = RAW_DIR / meta["filename"]
        records.append(
                {
                    "name": name,
                    "filename": meta["filename"],
                    "url": meta["url"],
                    "description": meta["description"]
                }
        )

    manifest = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "files": records,
    }

    ##Generate json file
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2), encoding="utf-8")

    return df

#-- Run Fetch Data--
fetch_data()