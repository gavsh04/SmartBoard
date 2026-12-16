# Contributing to SmartBoard

How the five of us work in this repository. Keep it simple: short-lived branches, small pull requests, a clean history on `main`.

**New to the team?** Set up your computer first with [docs/DEVELOPMENT.md](docs/DEVELOPMENT.md) (tools, environment variables, running and testing each component, troubleshooting). Then come back here for how we work with Git.

## 1. Workflow at a glance

1. `main` is the stable integration branch. **Nobody pushes to it directly.**
2. Every change starts from an issue and happens on a short-lived branch.
3. Changes reach `main` only through a pull request (PR) with passing CI and one approval.
4. PRs are **squash-merged**, so each PR becomes one commit on `main`.
5. Feature branches are kept up to date by **rebasing** onto `main`.

## 2. Branch names

```
<type>/<issue-number>-<short-description>
```

| Type | Use for |
|---|---|
| `feat` | a new feature or user story |
| `fix` | a bug fix |
| `docs` | documentation only |
| `chore` | tooling, CI, dependencies, repo maintenance |
| `test` | adding or fixing tests only |
| `refactor` | code change that alters no behaviour |

Examples: `feat/42-tenant-maintenance-request`, `fix/57-login-token-expiry`, `docs/61-erd-update`.

Rules: lowercase, hyphens, under about 50 characters, always include the issue number. Do not put people's names in branch names; the PR author and assignee show who owns the work. Branches live for days, not weeks. If a story is large, split it into slices.

## 3. Commit messages and PR titles

We use [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <imperative summary, up to 72 characters>

Optional body explaining why, not what.

Closes #42
```

- **Types:** `feat`, `fix`, `docs`, `chore`, `test`, `refactor`, `perf`, `ci`, `build`.
- **Scope** (optional): a component (`backend`, `web`, `mobile`, `ml`, `infra`, `docs`) or a backend domain (`auth`, `property`, `maintenance`, ...).
- Mark breaking API changes with `!` (`feat(api)!: ...`) or a `BREAKING CHANGE:` footer.
- Examples: `feat(maintenance): add request submission endpoint`, `fix(auth): reject expired refresh tokens`.

Because PRs are squash-merged, **the PR title becomes the commit message on `main`**. A CI check enforces the format on PR titles. Commits inside your branch should follow the convention where practical, but they are squashed away.

## 4. Pull request workflow

1. Pick an issue, assign yourself, and create a branch from the latest `main` (see section 8).
2. Commit small and often. Push early. Open a **draft PR** if the work will take more than a day.
3. Before asking for review: rebase on `main`, run the checks for your component (section 9), and fill in the PR template. Link the issue with `Closes #42`.
4. Mark the PR "Ready for review". Reviewers respond within about 24 hours.
5. Merge requires: CI passing, **one approval from someone other than the author**, and all review conversations resolved.
6. The author squash-merges and deletes the branch.
7. Keep PRs small and focused. If a PR is hard to review, split it.

### Reviewing

Check that the change does what the issue asks, is tested, and does not introduce secrets, unrelated changes or generated files. Suggest, don't demand, on style. Approve when you would be comfortable maintaining it.

### Security-sensitive changes

These need extra scrutiny: a **second approval, ideally from the team's security lead**, and the `security-review` label.

- authentication or authorisation (`backend/.../auth/`, security configuration in `shared/`)
- secrets, `.env.example`, credentials, tokens, CORS settings
- `docker-compose.yml`, Dockerfiles, `infrastructure/`
- `.github/` workflows and CODEOWNERS
- anything that changes who can see or modify other users' data

When unsure, treat it as security-sensitive and tick the box in the PR template.

## 5. Keeping your branch up to date: rebase

We rebase feature branches onto `main` to keep history linear.

```
git fetch origin
git rebase origin/main
git push --force-with-lease      # only your own feature branch
```

- Rebase before opening the PR, and again whenever `main` has moved and your PR needs it.
- `--force-with-lease` is allowed **only on your own feature branch**. Never force-push `main`.
- Do not rebase a branch someone else is also committing to. Agree who owns it first.
- Start each day with `git switch main && git pull --ff-only`.

## 6. Resolving conflicts

1. Update first so you resolve against the latest `main`: `git fetch origin && git rebase origin/main`.
2. Run `git status` to list conflicted files. In each file, find the `<<<<<<<`, `=======` and `>>>>>>>` markers.
3. Edit the file into the correct combination of both sides, not just one. Remove all markers.
4. Do not hand-edit lockfiles (`package-lock.json`) or generated files. Take the version from `main` (`git checkout --ours <file>` during a rebase gives you `main`'s version), then re-run `npm install` to regenerate it.
5. `git add <file>` for each resolved file, then `git rebase --continue`. Repeat until the rebase finishes.
6. Re-run the tests, then `git push --force-with-lease`.
7. If it goes wrong, `git rebase --abort` returns you to where you started.
8. If the conflict is in code you did not write, ask its author before deciding. Small PRs and clear ownership of areas prevent most conflicts.

## 7. Secrets

Never commit `.env` files, keys or credentials. Only `.env.example` (placeholders) is tracked. If a secret is committed, even briefly, treat it as leaked: rotate it and tell the team immediately. Removing it in a later commit does not remove it from history.

## 8. Command reference

One-time setup:

```
git config --global pull.ff only
git config --global fetch.prune true
git config --global rebase.autoStash true
```

Daily use:

```
git switch main && git pull --ff-only                  # start from the latest main
git switch -c feat/42-short-description                # create a branch
git add -p                                             # stage changes interactively
git commit -m "feat(scope): summary"                   # commit
git push -u origin HEAD                                # first push of the branch
git fetch origin && git rebase origin/main             # update your branch
git push --force-with-lease                            # after a rebase (own branch only)
git status                                             # what changed
git log --oneline --graph -10                          # recent history
git rebase --abort                                     # bail out of a bad rebase
```

After your PR is squash-merged:

```
git switch main && git pull --ff-only
git branch -D feat/42-short-description    # -D is required: squash merges hide the original commits
git branch -vv | grep ': gone]'            # find other local branches deleted on GitHub
```

## 9. Checks to run before opening a PR

CI runs these for the components you changed (and everything on `main`).

| Component | Commands (run inside the folder) |
|---|---|
| `backend` | `./mvnw verify` (needs Docker for Testcontainers) |
| `web` | `npm ci && npm run lint && npm test && npm run build` |
| `mobile` | `npm ci && npm run typecheck && npm test` |
| `ml-service` | `pip install -r requirements-dev.txt && pytest` |

See each component's README for setup. The `ci-passed` check on a PR summarises all of them.

## 10. Reporting issues

Use GitHub Issues with one of the templates (*Bug report*, *User story*, *Task*). Search existing issues first, and keep to one problem per issue.

A good bug report has numbered steps to reproduce, what you expected, what happened, the exact error text, and your OS and tool versions. Details and examples are in [docs/DEVELOPMENT.md](docs/DEVELOPMENT.md#12-reporting-issues).

**This repository is public.** Never put passwords, tokens, `.env` contents or real personal data in issues, PRs or screenshots. Report security problems (for example, a way to see another user's data) **privately** to the security lead, not as a public issue.

## 11. Getting help

1. Check the [troubleshooting table](docs/DEVELOPMENT.md#13-troubleshooting).
2. Ask in the team chat with the exact error text, what you ran, your OS and versions, and what you have already tried.
3. If the fix was not obvious, add it to the troubleshooting table in a small `docs` PR so the next person does not hit it.
4. Do not delete and re-clone the repository to escape a Git problem. Run `git status` and ask first.
