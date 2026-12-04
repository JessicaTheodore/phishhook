"""One-shot runner: build bank, calibrate, simulate, launch web app."""
import argparse, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
RESULTS = ROOT / "results"


def run(cmd, label):
    print(f"\n=== {label} ===\n$ {' '.join(cmd)}\n")
    result = subprocess.run(cmd, cwd=ROOT)
    if result.returncode != 0:
        print(f"FAILED: {label} (exit {result.returncode})")
        sys.exit(result.returncode)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--no-web", action="store_true")
    p.add_argument("--skip-calibrate", action="store_true")
    args = p.parse_args()

    DATA.mkdir(exist_ok=True)
    RESULTS.mkdir(exist_ok=True)

    if not (DATA / "email_bank.json").exists():
        run([sys.executable, "-m", "app.generator"], "Build email bank")
    else:
        print(f"Email bank already exists ({DATA / 'email_bank.json'}).")

    if not args.skip_calibrate:
        run([sys.executable, "-m", "app.calibrate"], "Calibrate")

    run([sys.executable, "-m", "app.simulate"], "Simulate")

    if not args.no_web:
        run([sys.executable, "-m", "app.web"], "Web app")


if __name__ == "__main__":
    main()