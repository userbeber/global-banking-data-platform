"""Dependency-free Git naming and release policies for Stage 17."""

from __future__ import annotations

import re

_BRANCH_RE = re.compile(
    r"^(?:main|"
    r"(?:feat|fix|docs|refactor|test|chore|hotfix)/[a-z0-9]+(?:-[a-z0-9]+)*|"
    r"release/v(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*))$"
)
_COMMIT_RE = re.compile(
    r"^(?P<type>feat|fix|docs|style|refactor|perf|test|build|ci|chore|revert)"
    r"(?:\([a-z0-9][a-z0-9._/-]*\))?!?: .{1,72}$"
)
_TAG_RE = re.compile(
    r"^v(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)"
    r"(?:-(?:alpha|beta|rc)\.(0|[1-9][0-9]*))?$"
)


def validate_branch_name(name: str) -> tuple[bool, str]:
    """Return whether *name* follows the approved branch naming convention."""
    if name == "main":
        return True, "main is the protected integration branch"
    if _BRANCH_RE.fullmatch(name):
        return True, "branch name follows the approved prefix/slug convention"
    return False, (
        "use main or <feat|fix|docs|refactor|test|chore|hotfix|release>/<lowercase-slug>"
    )


def validate_commit_subject(subject: str) -> tuple[bool, str]:
    """Validate a Conventional Commit subject line (maximum 100 characters)."""
    normalized = subject.rstrip("\r\n")
    if len(normalized) > 100:
        return False, "commit subject must not exceed 100 characters"
    if _COMMIT_RE.fullmatch(normalized):
        return True, "commit subject follows Conventional Commits"
    return False, (
        "expected '<type>(<optional-scope>): <summary>' using an approved type; "
        "summary must contain 1-72 characters"
    )


def validate_release_tag(tag: str) -> tuple[bool, str]:
    """Validate a Semantic Versioning release tag with a leading v."""
    if _TAG_RE.fullmatch(tag):
        return True, "tag follows the approved vMAJOR.MINOR.PATCH format"
    return False, "expected vMAJOR.MINOR.PATCH or vMAJOR.MINOR.PATCH-(alpha|beta|rc).N"
