import subprocess
import sys


class TestRunner:
    def run_tests(self):
        result = subprocess.run(
            [sys.executable, "-m", "pytest", "tests/"],
            capture_output=True,
            text=True
        )

        print(result.stdout)
        return result.returncode == 0