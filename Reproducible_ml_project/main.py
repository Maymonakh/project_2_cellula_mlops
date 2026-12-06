"""Entry point: runs the whole DVC pipeline (same as `dvc repro`)."""
import subprocess
import sys

sys.exit(subprocess.call(["dvc", "repro"]))
