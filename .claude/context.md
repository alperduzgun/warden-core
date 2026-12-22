# Project Context: CommerceMinder Mobile Workspace

## GitHub Account Configuration

**IMPORTANT**: This project requires the `alperduzgun-dev` GitHub account for all operations.

### Active Accounts
- **alperduzgun-dev** (REQUIRED): Work account with access to toptantr-dev organization
- **alperduzgun**: Personal account (fallback)

### Before GitHub Operations

Always check and switch to the correct account before:
- Creating/reviewing PRs
- Pushing commits
- Accessing toptantr-dev repositories

```bash
# Check current account
gh auth status

# Switch to dev account (REQUIRED for this project)
gh-switch dev
```

### Available Tools

#### GitHub Account Switcher
- **gh-switch**: Global command to switch GitHub accounts
  - Usage: `gh-switch dev` or `gh-switch personal`
  - Location: `~/.local/bin/gh-switch`

#### Git Branch Switcher
- **git-switch-branch**: Global command to switch branches in all repos
  - Usage: `git-switch-branch [branch-name]`
  - Location: `~/.local/bin/git-switch-branch`
  - Repos: mobile-workspace, toptantr_flutter, toptantr_seller_app
  - Features:
    - Switches branch in all repos simultaneously
    - Automatically pulls from remote
    - Checks for uncommitted changes
    - Updates submodule states
    - **Smart Skip**: Skips repos where branch doesn't exist (no error)

## Repository Information

- Organization: toptantr-dev
- Main repo: toptantr-flutter
- Working branch: development
- Repos: mobile-workspace (parent) + apps/toptantr_flutter (submodule)

### Branch Switching

```bash
# Show current branches
git-switch-branch

# Switch to development (both repos)
git-switch-branch development

# Switch to feature branch (both repos)
git-switch-branch feat/feature-name
```
