# Phase 0 — Environment Preparation and Repository Foundation

## Objective

Prepare Ubuntu on WSL2 as the controlled Linux development environment, establish the GitHub repository foundation, and record the machine's capabilities before installing the complete platform stack.

## 1. Open the correct terminal

Open your Ubuntu application from Windows 11. Run the following commands inside Ubuntu, not in Windows Command Prompt.

```bash
# Show the Linux distribution and version installed in WSL2.
cat /etc/os-release

# Show the Linux kernel and WSL kernel details.
uname -a

# Show the number of logical CPU threads visible to Linux.
nproc

# Show total, used, free, and available memory visible to Linux.
free -h

# Show free space on the Linux root filesystem.
df -h /
```

## 2. Run the environment preflight script

From the repository root, run:

```bash
# Run the repository's environment diagnostic script with Bash.
bash scripts/check_environment.sh
```

The script reports required tools, optional tools, CPU count, visible memory, and available disk space. It does not install software or change machine settings.

## 3. Planned prerequisites

The detailed installation instructions will be pinned to tested versions in this phase as the implementation proceeds. The expected tools are:

- Ubuntu on WSL2.
- Git.
- Python 3 and `venv` support.
- Docker Desktop with WSL integration, or a supported Docker Engine installation inside WSL2.
- Docker Compose v2.
- Terraform CLI for infrastructure-as-code validation.
- AWS CLI only for validating future AWS-facing examples; no AWS account is required for the local project.
- `curl`, `unzip`, and standard Linux command-line utilities.

Do not install every data-platform service directly into Ubuntu. Services will be run in controlled containers and started in groups.

## 4. GitHub repository setup

Create a public repository named `global-banking-data-platform` in your GitHub account. Do not initialize it with a second README, license, or `.gitignore` if you are uploading this prepared repository as the first commit.

After creating the empty repository, use the Git commands in the repository README or the next guided implementation step to initialize and push the code. Keep credentials and personal access tokens out of the repository.

## 5. Resource management

The local standard profile will use small sample datasets and resource limits. Do not start Kafka, Spark, Airflow, the database, object storage, and BI services all at once unless the specific exercise requires them. Kubernetes remains optional.

## 6. Completion checklist

- [ ] Ubuntu opens successfully in WSL2.
- [ ] `bash scripts/check_environment.sh` completes and its output is saved for review.
- [ ] Git is installed and reports a version.
- [ ] Python 3 is installed and reports a version.
- [ ] Docker and Docker Compose are available, or their absence is recorded for the installation task.
- [ ] The GitHub repository is created as public when ready for portfolio publication.
- [ ] No secrets, real customer data, or personal credentials are committed.

## 7. Troubleshooting evidence

When a check fails, copy the exact command and complete error output. Do not guess at the cause or run random installation commands. The next implementation step will use the output to select the correct installation path for your Ubuntu release and Docker setup.
