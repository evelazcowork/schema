"""
Check if the upstream NaC schema has been updated.
Run: python check_updates.py
If updates found, run: git pull && python generate_docs.py
"""

import subprocess
import sys
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))


def run(cmd):
    result = subprocess.run(cmd, capture_output=True, text=True, shell=True)
    return result.stdout.strip(), result.returncode


def main():
    # Fetch without merging
    print("Checking for upstream changes...")
    out, rc = run("git fetch origin main")
    if rc != 0:
        print(f"ERROR: git fetch failed - check network connectivity")
        sys.exit(1)

    # Compare local vs remote
    local_hash, _ = run("git rev-parse HEAD")
    remote_hash, _ = run("git rev-parse origin/main")

    if local_hash == remote_hash:
        print("Schema is up to date. No changes detected.")
        return

    # Show what changed
    print(f"\nUPDATE AVAILABLE!")
    print(f"  Local:  {local_hash[:12]}")
    print(f"  Remote: {remote_hash[:12]}")
    print()

    # Show commit log of new changes
    log_out, _ = run(f'git log --oneline {local_hash}..{remote_hash}')
    if log_out:
        print("New commits:")
        for line in log_out.splitlines()[:20]:
            print(f"  {line}")

    print()
    print("To update:")
    print("  git pull")
    print("  python generate_docs.py")


if __name__ == "__main__":
    main()
