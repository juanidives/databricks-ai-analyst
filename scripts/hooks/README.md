# The guards

Two programs check what the AI agents do with git and GitHub in this project. They exist so the agents can work alone without breaking `main`, losing history or leaking anything private. Rules: decision 0003 in `docs/decisions/`.

## 1. The agents' guard: `git_guard.py`

Claude Code runs it before every command an agent types in the terminal (Bash or PowerShell). If it says no, the command does not run and the agent sees why.

It blocks:

- writing to `main`: commits, pushes, merges, closing or approving pull requests (only Juani does that);
- force pushes, history rewrites, and deleting branches or tags;
- any command that names the `.env` file, and commits or pull request texts that hold a secret key or a Databricks workspace address;
- Databricks commands that show or create a credential, and reading the Databricks credential files;
- recursive `grep` (it prints ignored files; agents have their own search tool);
- reading files outside the project, or sending anything to a repository that is not one of the two project repositories;
- changing, moving, copying over or removing the guard, the settings or `.git/` from the terminal, also with git or with the folder that holds them;
- removing or moving them with `find`, or with a list that another command sends;
- going back to an old version of the guard, or taking a commit that the guard cannot read;
- fetching or opening pull requests from other people;
- tricks that hide a command: `bash -c`, names built from variables, quotes or wildcards, git inside another program;
- a branch with 20 commits or 48 hours without a pull request.

**Where it runs from:** a copy in `~/.guards/databricks-ai-analyst/` (your user folder), outside the project. No branch, checkout or agent can change the copy that runs. Only this project's `.claude/settings.json` points to it, so other projects are not affected.

## 2. The git-side guard: `git_side_guard.py`

Git itself runs it, in both repositories (`.git/hooks`), however git is started. It is the second line if something gets past the first.

- `pre-commit`: no commit on `main`, no `.env` file, no secret key, no Databricks workspace address. In the public repository, no file or long line copied from `private/`.
- `pre-push`: each folder pushes only to its own repository (`private/` can never push to the public one); no push to `main`, no tags, no deletions, no force push. It scans the outgoing commits again.
- `reference-transaction`: the local `main` only moves to match GitHub (`git pull`), never with new work.

It applies to Juani's own git commands too, but it only stops what he never does anyway.

## 3. Permissions: `.claude/settings.json`

The guard and the permissions ask Juani before a Databricks command that deletes, drops, replaces or destroys something, or that deploys to `prod`.

The guard alone also asks before a command that:

- runs a job or a pipeline in `prod`, or runs one without the bundle, where the command does not show if it is in `prod`;
- changes an agent, a job, a pipeline or a warehouse by its ID, because the ID does not show if it is in `prod`;
- creates or changes something in a catalog of `prod`, or in a schema with the access rules, such as a view, a function or a row;
- gives or changes access: a permission, an owner, a user, a group, a share, a row filter or a mask;
- names the access list or the mask key, also only to read them: one has e-mails, and the other undoes the masks. The same for the functions of the row filter and of the mask.

Reading any other permission does not ask.

All these rules read the text of a command. They catch mistakes; they cannot see inside a script or a SQL file. The hard rules in `CLAUDE.md` still apply there, and the safest secret is one that is not on disk: log in to Databricks with OAuth and keep no `.env` in this project.

Agents run git and `gh` through Bash only; the permissions refuse them in PowerShell.

When an agent finishes and files changed that day, `retro_check.py` asks for the retrospective if it is missing (decision 0002).

## Install or update

### First time

1. Commit everything on `main` in both repositories, `.claude/settings.json` included. From the moment that file exists until step 4, Claude Code blocks every agent command.
2. Create the private repository on GitHub as **private**, and push it.
3. Create the public repository, and push it.
4. Run `py -3 scripts/hooks/install_guards.py`. It checks that each folder points to its own GitHub repository. From then on nobody commits on `main` or pushes to it.
5. Close Claude Code and open it again. The project manager marks the guards as installed in `docs/pipeline.md`, on a branch.

### After a change

After a pull request that changes `scripts/hooks/` is merged, in VS Code open **Terminal → New Terminal**, then:

```powershell
cd C:\Workspace\projetos\databricks-ai-analyst
git switch main
git pull --ff-only
py -3 scripts/hooks/install_guards.py
```

The installer checks itself. It must print `refused (good)` three times, `allowed (good)` once, and `done.`

Claude Code reloads `.claude/settings.json` as soon as it changes on disk. If a merged pull request changes where the guard runs from, install right after `git pull`, before you ask the agents for anything: until then every command is blocked.

The project manager runs `py -3 scripts/hooks/test_installed.py` at the start of each session, and says when the installed copies are out of date.

## Tests

Run both after every change to a guard, on a work branch in both repositories (on `main` the guard refuses the commit and push cases):

```powershell
py -3 scripts/hooks/test_git_guard.py
py -3 scripts/hooks/test_git_side_guard.py
```

Each one must end with `failures: 0`. Every bypass an audit finds becomes a new case.

## If something locks

The lock only affects this project; other projects keep working.

1. Run the installer again (steps above). It puts back the copy.
2. If Claude Code still blocks every command, open `.claude/settings.json` in VS Code, delete the `"PreToolUse"` block, save, and reopen Claude Code. The project then runs without the agents' guard (the git-side guard still works). Tell the project manager, and put the block back after the fix.
3. If a session locks right after an agent switched branches, run `git switch main` in a terminal before you open Claude Code again.
