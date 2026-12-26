import subprocess
import sys

def run_tests(path="demo"):
    r = subprocess.run([sys.executable, "-m", "pytest", path, "-q"],
                       capture_output=True, text=True)
    return r.returncode == 0, r.stdout + r.stderr

if __name__ == "__main__":
    passed, log = run_tests()
    print("PASSED" if passed else "FAILED")
    print(log)