# -*- coding: utf-8 -*-
"""Check that the pushed branch equals local HEAD (no shell variables needed)."""
import os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = "chengzhouSAMA/fermat-hodge-counts"

def run(*args):
    p = subprocess.run(args, cwd=ROOT, capture_output=True, text=True)
    return p.returncode, p.stdout.strip(), p.stderr.strip()

rc, local, err = run("git", "rev-parse", "HEAD")
if rc != 0:
    print("git rev-parse failed:", err); sys.exit(1)
rc, remote, err = run("gh", "api", "repos/%s/commits/main" % REPO, "--jq", ".sha")
if rc != 0:
    print("gh api failed:", err); sys.exit(1)
print("local  =", local)
print("remote =", remote)
if local != remote:
    print("MISMATCH"); sys.exit(1)
print("REMOTE_OK")