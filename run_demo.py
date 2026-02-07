import subprocess
import sys

cmd = [sys.executable, "-m", "ai.run_pipeline"]
raise SystemExit(subprocess.call(cmd))

