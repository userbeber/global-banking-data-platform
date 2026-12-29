# Stage 02 — Define Complex KPIs and Use Cases

## Installation into the existing repository

1. Extract this archive to a temporary folder.
2. From the repository root, copy the archive's `docs/` contents into your existing `docs/` directory, preserving the directory structure.
3. Copy `README_STAGE_02.md` to the repository root.
4. Inspect `git status`, stage the new Stage 02 files, run `git diff --cached --check`, then commit and push only after review.

Example from Ubuntu WSL2, assuming the archive is in Windows Downloads and your Windows username/path is adjusted to your own machine:

```bash
# Navigate to the existing Git repository.
cd ~/projects/global-banking-data-platform

# Create a temporary extraction directory.
mkdir -p /tmp/global-bank-stage-02

# Extract the archive; replace the Windows path with your actual archive location.
python3 -m zipfile -e /mnt/c/Users/YOUR_WINDOWS_USERNAME/Downloads/global-banking-data-platform-stage-02.zip /tmp/global-bank-stage-02

# Copy Stage 02 documentation into the existing docs tree.
cp -a /tmp/global-bank-stage-02/global-banking-data-platform-stage-02/docs/. docs/

# Copy the Stage 02 installation guide to the repository root.
cp /tmp/global-bank-stage-02/global-banking-data-platform-stage-02/README_STAGE_02.md .

# Remove the temporary extraction directory.
rm -rf /tmp/global-bank-stage-02

# List the new KPI and use-case documents.
find docs/kpi docs/use-cases -maxdepth 1 -type f -print | sort

# Review added files before staging.
git status --short
```

Do not run `git add`, commit or push until you have inspected the files. All targets are proposed portfolio/pilot objectives unless explicitly approved by the fictional business owner. See the KPI measurement framework before using any metric in a dashboard.
