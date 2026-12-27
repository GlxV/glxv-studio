"""Offline suite runner. Fail on empty, wholly skipped or failing suites."""
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def check(directory):
    suite = unittest.TestLoader().discover(str(directory))
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    if not result.wasSuccessful() or result.testsRun <= len(result.skipped):
        raise SystemExit(f"No successful coverage in {directory}")


if __name__ == "__main__":
    for folder in ("examples/cache", "examples/jvm", "tools"):
        check(ROOT / folder)
    if "--media" in sys.argv:
        if not __debug__:
            raise SystemExit("Media assertions require Python without optimization")
        subprocess.run(["ffmpeg", "-version"], check=True)
        subprocess.run([sys.executable, str(ROOT / "tools/test_media.py")], check=True)
    else:
        print("Standalone media fixture not requested. Use --media.")
