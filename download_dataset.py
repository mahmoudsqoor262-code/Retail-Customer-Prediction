"""Obtain the original, publicly available Online Retail dataset from UCI."""
from pathlib import Path
import io
import urllib.request
import zipfile

URL = "https://archive.ics.uci.edu/static/public/352/online%2Bretail.zip"

def download_dataset(destination="Online Retail.xlsx"):
    destination = Path(destination)
    if destination.exists():
        return destination
    print("Downloading Online Retail data from UCI (about 23 MB)...")
    try:
        with urllib.request.urlopen(URL, timeout=120) as response:
            payload = response.read()
        with zipfile.ZipFile(io.BytesIO(payload)) as archive:
            workbook = next(
                name for name in archive.namelist()
                if Path(name).name.lower() == "online retail.xlsx"
            )
            destination.write_bytes(archive.read(workbook))
    except Exception as exc:
        raise RuntimeError(
            "Unable to obtain the workbook. Download it from "
            "https://archive.ics.uci.edu/dataset/352/online+retail "
            "and extract Online Retail.xlsx beside the notebook, then rerun."
        ) from exc
    print(f"Dataset saved at {destination}")
    return destination

if __name__ == "__main__":
    download_dataset()
