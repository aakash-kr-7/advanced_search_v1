from pathlib import Path
import subprocess


BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_PATH = BASE_DIR / "temp" / "dev_users.csv"


def dev_output_path():
    return OUTPUT_PATH


def run_dev_pipeline():
    try:
        OUTPUT_PATH.parent.mkdir(exist_ok=True)
        subprocess.run(
            ["python", "main.py"],
            cwd=str(BASE_DIR / "dev_pipeline"),
            check=True,
        )
    except Exception as exc:
        print(f"[dev_service] pipeline failed: {exc}")
