#!/usr/bin/env bash
# Stop the script when a command fails, an unset variable is used, or a pipeline fails.
set -Eeuo pipefail

# Store the absolute path to the repository root for clear diagnostic output.
REPO_ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"

# Initialize counters for required checks that pass or fail.
PASS_COUNT=0
# Initialize the counter for required checks that fail.
FAIL_COUNT=0
# Initialize the counter for optional checks that are unavailable.
WARN_COUNT=0

# Print a clearly separated section heading in the terminal.
print_section() {
  # Print the supplied heading as a readable section title.
  printf '\n=== %s ===\n' "$1"
}

# Check whether a required command can be found on the PATH.
check_required_command() {
  # Store the command name passed to this function.
  local command_name="$1"
  # Check whether the command exists without running the command itself.
  if command -v "$command_name" >/dev/null 2>&1; then
    # Report a successful required-command check.
    printf '[PASS] Required command is available: %s\n' "$command_name"
    # Increase the number of successful required checks.
    PASS_COUNT=$((PASS_COUNT + 1))
  else
    # Report that a required command is missing.
    printf '[FAIL] Required command is missing: %s\n' "$command_name"
    # Increase the number of failed required checks.
    FAIL_COUNT=$((FAIL_COUNT + 1))
  fi
}

# Check whether an optional command can be found on the PATH.
check_optional_command() {
  # Store the optional command name passed to this function.
  local command_name="$1"
  # Check whether the optional command exists.
  if command -v "$command_name" >/dev/null 2>&1; then
    # Report that the optional tool is available.
    printf '[PASS] Optional command is available: %s\n' "$command_name"
    # Increase the number of successful required checks for summary purposes.
    PASS_COUNT=$((PASS_COUNT + 1))
  else
    # Report that the optional tool is not installed yet.
    printf '[WARN] Optional command is not available: %s\n' "$command_name"
    # Increase the number of optional warnings.
    WARN_COUNT=$((WARN_COUNT + 1))
  fi
}

# Print the repository and operating-system details before checking dependencies.
print_section 'Project and operating-system information'
# Show the absolute path of the repository being checked.
printf 'Repository root: %s\n' "$REPO_ROOT"
# Show the Linux distribution name when the os-release file is available.
if [[ -r /etc/os-release ]]; then
  # Read and print the human-readable distribution name.
  . /etc/os-release
  # Display the detected distribution name or a safe fallback.
  printf 'Linux distribution: %s\n' "${PRETTY_NAME:-Unknown Linux distribution}"
else
  # Explain that the standard Linux distribution metadata was not found.
  printf 'Linux distribution: metadata file /etc/os-release was not found.\n'
fi
# Detect whether the Linux kernel identifies itself as running under WSL.
if grep -qi 'microsoft\|wsl' /proc/version 2>/dev/null; then
  # Report that the current Linux environment appears to be WSL.
  printf 'WSL detection: yes\n'
else
  # Report that the current Linux environment does not appear to be WSL.
  printf 'WSL detection: no or not detectable\n'
fi

# Display CPU, memory, and filesystem information when their tools are available.
print_section 'Visible hardware resources'
# Show the number of logical processors visible to the Linux environment.
if command -v nproc >/dev/null 2>&1; then
  # Print the detected logical processor count.
  printf 'Logical CPU threads: %s\n' "$(nproc)"
fi
# Show the memory total and currently available memory in a readable format.
if command -v free >/dev/null 2>&1; then
  # Print the memory summary reported by Linux.
  free -h
else
  # Explain why memory information could not be displayed.
  printf 'Memory information unavailable because the free command is missing.\n'
fi
# Show the free space available on the filesystem that contains the repository.
if command -v df >/dev/null 2>&1; then
  # Print filesystem capacity and available space for the repository path.
  df -h "$REPO_ROOT"
else
  # Explain why disk capacity could not be displayed.
  printf 'Disk information unavailable because the df command is missing.\n'
fi

# Check the core tools needed for source control and Python development.
print_section 'Required development tools'
# Check that Git is available for version control operations.
check_required_command git
# Check that Python 3 is available for project development and tests.
check_required_command python3
# Check that the Bash shell is available for Linux automation scripts.
check_required_command bash

# Check supporting tools used by environment setup and diagnostics.
print_section 'Optional platform tools'
# Check for Docker, which will run local platform services in containers.
check_optional_command docker
# Check for Terraform, which will validate infrastructure-as-code examples.
check_optional_command terraform
# Check for the AWS CLI, which is optional because no AWS account is required.
check_optional_command aws
# Check for kubectl, which is optional because Kubernetes is an advanced track.
check_optional_command kubectl
# Check for curl, which will be used to test local APIs and endpoints.
check_optional_command curl
# Check for unzip, which is used to extract downloaded archives.
check_optional_command unzip
# Check for make, which may be used for convenient development commands later.
check_optional_command make
# Check whether the Docker Compose v2 plugin can run successfully.
if command -v docker >/dev/null 2>&1 && docker compose version >/dev/null 2>&1; then
  # Report that the Docker Compose v2 plugin is available.
  printf '[PASS] Docker Compose v2 is available.\n'
  # Increase the number of successful checks.
  PASS_COUNT=$((PASS_COUNT + 1))
else
  # Explain that Docker Compose v2 is not available yet.
  printf '[WARN] Docker Compose v2 is not available yet.\n'
  # Increase the number of optional warnings.
  WARN_COUNT=$((WARN_COUNT + 1))
fi

# Print a final summary so the user can share the diagnostic result.
print_section 'Environment check summary'
# Display the count of successful checks.
printf 'Passed checks: %s\n' "$PASS_COUNT"
# Display the count of failed required checks.
printf 'Failed required checks: %s\n' "$FAIL_COUNT"
# Display the count of unavailable optional tools.
printf 'Optional warnings: %s\n' "$WARN_COUNT"

# Exit with an error status when at least one required command is missing.
if (( FAIL_COUNT > 0 )); then
  # Explain that the required environment is not yet ready.
  printf '\nThe environment is not ready: install the missing required tools and run this script again.\n'
  # Return a non-zero exit code so automated checks can detect the failure.
  exit 1
fi

# Explain that required baseline tools are available and optional tools can be added later.
printf '\nThe required development-tool checks passed. Continue with the Phase 0 installation guide for any optional tools you need.\n'
