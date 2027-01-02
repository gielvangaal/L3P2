"""Voer het volledige Mushroom ML-project uit en start de Streamlit-app."""

import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from urllib.request import urlopen


ROOT = Path(__file__).resolve().parent
NOTEBOOK_DIR = ROOT / "notebooks"
OUTPUT_DIR = NOTEBOOK_DIR / "executed"
DATASET = ROOT / "data" / "raw" / "primary_data_edited.csv"
MODEL = ROOT / "models" / "RF-original_I-02_v1.pkl"

DATASET_URL = (
    "https://raw.githubusercontent.com/ghattab/secondarydata/"
    "85201d1c7755929f8a183ea514f3809abbcf0fb1/data/primary_data_edited.csv"
)
DATASET_SHA256 = "d1848f62de569e91b654ba6f07e9505ca38f7aeb40206074b232ef4e5d63ec35"

NOTEBOOKS = [
    "02_I-01_data_understanding.ipynb",
    "03_I-01_data_preparation.ipynb",
    "04_I-01_v1-modeling.ipynb",
    "04_I-01_v2-modeling.ipynb",
    "03_I-02_data_preparation.ipynb",
    "04_I-02_v1-modeling.ipynb",
    "04_I-02_v2-modeling.ipynb",
    "05_evaluation.ipynb",
]


def ensure_dataset() -> None:
    if DATASET.is_file():
        return

    print("Oorspronkelijke dataset downloaden...", flush=True)
    with urlopen(DATASET_URL, timeout=30) as response:
        content = response.read()

    if hashlib.sha256(content).hexdigest() != DATASET_SHA256:
        raise RuntimeError("De gedownloade dataset komt niet overeen met de bronversie.")

    DATASET.parent.mkdir(parents=True, exist_ok=True)
    DATASET.write_bytes(content)


def run_notebooks() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Zorg dat alle notebooks draaien met dezelfde Python-interpreter als main.py.
    with tempfile.TemporaryDirectory() as temp_dir:
        kernel_dir = Path(temp_dir) / "kernels" / "l3p2-run"
        kernel_dir.mkdir(parents=True)
        (kernel_dir / "kernel.json").write_text(
            json.dumps({
                "argv": [sys.executable, "-m", "ipykernel_launcher", "-f", "{connection_file}"],
                "display_name": "L3P2",
                "language": "python"
            }),
            encoding="utf-8"
        )

        env = os.environ.copy()
        env["JUPYTER_PATH"] = os.pathsep.join(
            filter(None, [temp_dir, env.get("JUPYTER_PATH")])
        )
        env["PYTHONPATH"] = os.pathsep.join(
            filter(None, [str(ROOT), env.get("PYTHONPATH")])
        )

        # Chronologische volgorde van beide iteraties.
        for index, name in enumerate(NOTEBOOKS, start=1):
            print(f"[{index}/{len(NOTEBOOKS)}] {name}", flush=True)

            subprocess.run(
                [
                    sys.executable, "-m", "nbconvert",
                    "--to", "notebook", "--execute",
                    "--ExecutePreprocessor.kernel_name=l3p2-run",
                    "--ExecutePreprocessor.timeout=1200",
                    f"--output-dir={OUTPUT_DIR}",
                    f"--output={Path(name).stem}",
                    name
                ],
                cwd=NOTEBOOK_DIR,
                env=env,
                check=True
            )


def main() -> None:
    missing = [
        package for package in ("nbconvert", "ipykernel", "streamlit")
        if importlib.util.find_spec(package) is None
    ]
    if missing:
        raise RuntimeError(
            "Ontbrekende dependencies: " + ", ".join(missing)
            + ". Voer eerst python -m pip install -r requirements.txt uit."
        )

    ensure_dataset()
    (ROOT / "data" / "processed").mkdir(parents=True, exist_ok=True)
    (ROOT / "models").mkdir(parents=True, exist_ok=True)
    run_notebooks()

    if not MODEL.is_file():
        raise RuntimeError(f"Het definitieve model ontbreekt: {MODEL}")

    print(f"Uitgevoerde notebooks: {OUTPUT_DIR}", flush=True)
    print("Streamlit starten. Open de Local URL uit de terminal.", flush=True)

    subprocess.run(
        [
            sys.executable, "-m", "streamlit", "run", "app.py",
            "--server.fileWatcherType", "none",
            "--server.address", "localhost"
        ],
        cwd=ROOT,
        check=True
    )


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProject gestopt.")
    except (RuntimeError, OSError, subprocess.CalledProcessError) as error:
        print(f"Uitvoering gestopt: {error}", file=sys.stderr)
        sys.exit(1)
