from pathlib import Path
from urllib.request import urlopen
import hashlib
import zipfile


ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw" / "challenge-2012"
SET_A_URL = "https://physionet.org/files/challenge-2012/1.0.0/set-a.zip"
OUTCOMES_URL = "https://physionet.org/files/challenge-2012/1.0.0/Outcomes-a.txt"
EXPECTED_SET_A_SHA256 = "1433638192fda622e8bb11a4559b8af2dbb1c69f0e1c3b5b606cc12aabd0a4c5"


def download(url: str, destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    with urlopen(url, timeout=60) as response, destination.open("wb") as handle:
        while True:
            chunk = response.read(1024 * 1024)
            if not chunk:
                break
            handle.write(chunk)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> None:
    RAW.mkdir(parents=True, exist_ok=True)
    set_a_zip = RAW / "set-a.zip"
    outcomes = RAW / "Outcomes-a.txt"

    download(SET_A_URL, set_a_zip)
    download(OUTCOMES_URL, outcomes)

    actual_hash = sha256(set_a_zip)
    if actual_hash.lower() != EXPECTED_SET_A_SHA256:
        raise RuntimeError(
            f"Set A SHA-256 mismatch: expected {EXPECTED_SET_A_SHA256}, got {actual_hash}"
        )

    with zipfile.ZipFile(set_a_zip) as archive:
        archive.extractall(RAW / "set-a")

    text_files = list((RAW / "set-a").rglob("*.txt"))
    if len(text_files) != 4000:
        raise RuntimeError(f"Expected 4000 Set A text files, found {len(text_files)}")

    print(f"Downloaded and verified Set A: {len(text_files)} files")
    print(f"Set A SHA-256: {actual_hash}")


if __name__ == "__main__":
    main()
