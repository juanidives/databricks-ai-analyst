"""Git-side guard: runs inside git as hooks of both repositories (decision 0003).

It works however git is launched (any shell, any spelling, any tool), so it backs up git_guard.py.
Installed by Juani with: py -3 scripts/hooks/install_guards.py
Agents never edit .git/; a change here takes effect only when Juani installs it again.

pre-commit:            refuses a commit on main, a staged .env file, a staged line that looks like a secret key or a
                       Databricks workspace address and, in the public repository, text copied from private/.
pre-push:              refuses a push to any repository but this clone's own, to main, to a tag, a deletion and a
                       non-fast-forward push. Scans the outgoing commits and their messages again. The installer passes the clone's own repository name.
reference-transaction: refuses any move of the local main except to a commit that is on origin/main
                       (git pull --ff-only and git fetch origin main:main still work), and deleting it.
Bypass for Juani only, in an emergency: --no-verify on commit and push (the agents' guard denies it).
"""
import os
import re
import subprocess
import sys

OWNER = "juanidives"
NAMES = {"databricks-ai-analyst", "databricks-ai-analyst-private"}
KEY = re.compile(r"(sk-(proj-|ant-|or-)?[A-Za-z0-9_-]{20,}|gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}"
                 r"|AIza[0-9A-Za-z_-]{30,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----|xox[abpr]-[A-Za-z0-9-]{10,}"
                 r"|(dapi|dose)[0-9a-f]{32}|KGAT_\w{20,}|\"key\"\s*:\s*\"[0-9a-f]{32}\"|eyJ[\w-]{20,}\.eyJ)")
ADDRESS = re.compile(r"(dbc-[0-9a-f]{8}-[0-9a-f]{4}|adb-[0-9]{10,}|[?&]o=[0-9]{6,}|/Users/[^/\s]+@"
                     r"|(?<![\w.-])(?!(docs|accounts)\.)[\w-]+(\.[\w-]+)*\."
                     r"(cloud\.databricks\.com|azuredatabricks\.net|gcp\.databricks\.com|databricksapps\.com))", re.I)
DIFF = ("-U0", "--no-color", "--text", "--no-ext-diff", "--no-textconv")
EMPTY_BLOB = "e69de29bb2d1d6434b8b29ae775ad8c2e48c5391"
LONG_LINE = 80


def git(*args):
    out = subprocess.run(["git", *args], capture_output=True, text=True, encoding="utf-8", errors="replace")
    return out.returncode, out.stdout.strip()


def zero(sha):
    return set(sha) == {"0"}


def refuse(message):
    print(f"[git-side guard] {message}", file=sys.stderr)
    sys.exit(1)


def leak(text):
    """What kind of secret or address the text holds, or an empty string."""
    text = text.replace("\0", "")
    if KEY.search(text):
        return "a secret key"
    return "a Databricks workspace address or user folder" if ADDRESS.search(text) else ""


def added_lines(diff):
    return [l[1:] for l in diff.replace("\0", "").split("\n") if l.startswith("+") and not l.startswith("+++ ")]


def private_lines(root):
    """Long lines of the private notes. The handover is left out: the public documents reuse its text by design."""
    lines = set()
    for folder, _, names in os.walk(os.path.join(root, "private", "logs")):
        for name in names:
            with open(os.path.join(folder, name), encoding="utf-8", errors="replace") as f:
                lines |= {l.strip(" -*|\t\r\n") for l in f}
    return {l for l in lines if len(l) >= LONG_LINE}


def copied(lines, root):
    return bool({l.strip(" -*|\t\r\n") for l in lines} & private_lines(root))


def check_private_copies(added):
    """Public repository only: no file that exists in private/, no long line from the private notes."""
    _, top = git("rev-parse", "--show-toplevel")
    private_git = os.path.join(top, "private", ".git")
    if not os.path.isdir(private_git):
        return
    rc, raw = git("diff", "--cached", "--raw", "--no-abbrev", "--no-renames")
    if rc != 0:
        refuse("could not read the staged files; try again")
    for line in raw.splitlines():
        sha = line.split()[3]
        if zero(sha) or sha == EMPTY_BLOB:
            continue
        if git("--git-dir", private_git, "cat-file", "-e", sha)[0] == 0:
            refuse(f"a staged file is a copy of a file in private/: {line.split(chr(9))[-1]}")
    if copied(added, top):
        refuse("a staged line is copied from private/logs/")


def pre_commit():
    _, branch = git("rev-parse", "--abbrev-ref", "HEAD")
    if branch in ("main", "HEAD", ""):
        refuse(f"commit on '{branch or 'unknown'}' refused; work on a branch (decision 0003)")
    _, names = git("diff", "--cached", "--name-only")
    bad = [n for n in names.splitlines() if re.search(r"(^|/)\.env($|\.)", n) and not n.endswith(".env.example")]
    if bad:
        refuse(f"secrets file staged: {', '.join(bad)}")
    rc, diff = git("diff", "--cached", *DIFF)
    if rc != 0:
        refuse("could not read the staged changes; try again")
    added = added_lines(diff)
    found = leak("\n".join(added))
    if found:
        refuse(f"a staged line looks like {found}; remove it, and rotate the key if it is one")
    check_private_copies(added)


def scan_outgoing(sha):
    rc1, messages = git("log", "--format=%B", sha, "--not", "--remotes=origin")
    rc2, diff = git("log", "-p", "--format=", *DIFF, sha, "--not", "--remotes=origin")
    if rc1 != 0 or rc2 != 0:
        refuse("could not read the outgoing commits; try again")
    found = leak(messages) or leak("\n".join(added_lines(diff)))
    if found:
        refuse(f"an outgoing commit looks like it holds {found}; stop and tell Juani")


def pre_push(expected, remote, url):
    if expected not in NAMES:
        refuse(f"hook installed without this clone's repository name ('{expected}'); reinstall it")
    own = rf"(https://github\.com/|git@github\.com:|ssh://git@github\.com/){OWNER}/{re.escape(expected)}(\.git)?/?"
    if not re.fullmatch(own, url or "", re.I):
        refuse(f"push to '{remote}' ({url}) refused; this clone pushes only to {OWNER}/{expected}")
    for line in sys.stdin.read().splitlines():
        parts = line.split()
        if len(parts) != 4:
            continue
        local_ref, local_sha, remote_ref, remote_sha = parts
        if remote_ref in ("refs/heads/main", "main"):
            refuse("push to main refused; open a pull request (decision 0003)")
        if remote_ref.startswith("refs/tags/"):
            refuse("pushing tags is refused")
        if zero(local_sha):
            refuse(f"deleting {remote_ref} refused; Juani deletes branches")
        if not zero(remote_sha):
            rc, _ = git("merge-base", "--is-ancestor", remote_sha, local_sha)
            if rc != 0:
                refuse(f"non-fast-forward push to {remote_ref} refused (history rewrite or unknown remote state)")
        scan_outgoing(local_sha)


def reference_transaction(state):
    updates = [line.split() for line in sys.stdin.read().splitlines() if len(line.split()) == 3]
    if state != "prepared":
        return
    fetched = {new for old, new, ref in updates if ref == "refs/remotes/origin/main"}
    for old, new, ref in updates:
        if ref != "refs/heads/main":
            continue
        if zero(new):
            refuse("deleting main refused")
        if new in fetched:
            continue
        rc, _ = git("merge-base", "--is-ancestor", new, "refs/remotes/origin/main")
        if rc != 0:
            refuse("main moves only to commits that are on origin/main; work on a branch (decision 0003)")


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    args = sys.argv[2:] + [""] * 3
    try:
        if mode == "pre-commit":
            pre_commit()
        elif mode == "pre-push":
            pre_push(args[0], args[1], args[2])
        elif mode == "reference-transaction":
            reference_transaction(args[0])
        else:
            refuse(f"unknown mode '{mode}'")
    except SystemExit:
        raise
    except Exception as e:  # fail closed
        refuse(f"guard error ({type(e).__name__}: {e})")


if __name__ == "__main__":
    main()
