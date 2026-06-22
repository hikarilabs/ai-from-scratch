import sys
import subprocess

CHECKS = [
    ("Python 3.10+", lambda: sys.version_info >= (3, 10), f"Python {sys.version}"),
    ("NumPy", lambda: __import__("numpy"), None),
    ("Matplotlib", lambda: __import__("matplotlib"), None),
    ("Git", lambda: subprocess.run(["git", "--version"], capture_output=True).returncode == 0, None),
    ("Node.js", lambda: subprocess.run(["node", "--version"], capture_output=True).returncode == 0, None),
    ("Rust (cargo)", lambda: subprocess.run(["cargo", "--version"], capture_output=True).returncode == 0, None),
]

GPU_CHECKS = [
    ("PyTorch", lambda: __import__("torch"), None),
    (
        "Apple Silicon GPU (MPS)",
        lambda: __import__("torch").mps.is_available(), None
    ),
]

def run_check(name, check_fn, detail_fn=None):
    try:
        result = check_fn()
        if result is False:
            raise Exception(f"{name} check failed")
        detail = ""
        if detail_fn:
            if callable(detail_fn):
                detail = f" ({detail_fn()})"
            else:
                detail = f" ({detail_fn()})"
        print(f" [PASS]{name}{detail}")
        return True
    except Exception as e:
        print(f"{name} check failed: {e}")


def main():
    print("\n=== AI Engineering from Scratch — Environment Check ===\n")

    print("Core:")
    for name, fn, detail in CHECKS:
        run_check(name, fn, detail)

    print("\nGPU:")
    for name, fn, detail in GPU_CHECKS:
        run_check(name, fn, detail)


if __name__ == "__main__":
    sys.exit(main())