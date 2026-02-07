import subprocess
import sys

# Runs the pipeline from the ai folder
cmd = [sys.executable, "ai/run_pipeline.py"]
raise SystemExit(subprocess.call(cmd))
