"""Load Stage 15 local settings without printing credentials."""

# Import standard-library modules for paths, environment and dataclasses.
import os
from dataclasses import dataclass, field
from pathlib import Path


# Define a settings object shared by the producer and pipeline.
@dataclass(frozen=True)
class Settings:
    # Store the repository root.
    repo_root: Path

    # Store the Kafka bootstrap endpoint.
    kafka_bootstrap_servers: str

    # Store the payment events topic.
    kafka_topic: str

    # Store the S3-compatible endpoint.
    s3_endpoint_url: str

    # Store the S3 bucket name.
    s3_bucket: str

    # Store the local S3 access key.
    s3_access_key: str = field(repr=False)

    # Store the local S3 secret key.
    s3_secret_key: str = field(repr=False)

    # Store the AWS signing region used by the S3 client.
    s3_region: str

    # Store the Stage 12 v1 JSON Schema path.
    schema_path: Path

    # Store the ignored local environment file path.
    local_env_path: Path


# Load simple KEY=VALUE pairs from the private local environment file.
def load_env_file(path: Path) -> None:
    # Do nothing when the optional local file is absent.
    if not path.is_file():
        return

    # Read the file one line at a time.
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        # Remove surrounding whitespace.
        line = raw_line.strip()

        # Skip blank lines and comments.
        if not line or line.startswith("#") or "=" not in line:
            continue

        # Split only on the first equals sign.
        key, value = line.split("=", 1)

        # Normalize the key and the value.
        key = key.strip()
        value = value.strip().strip('"').strip("'")

        # Never replace a value already supplied by the process environment.
        if key and key not in os.environ:
            os.environ[key] = value


# Build validated settings for the local pipeline.
def load_settings(repo_root: Path | None = None) -> Settings:
    # Resolve the repository root from the caller or the current directory.
    root = (repo_root or Path.cwd()).resolve()

    # Locate the Stage 15 private environment file.
    local_env_path = root / "infra" / "local" / ".env"

    # Load only local non-secret settings and credentials into the process.
    load_env_file(local_env_path)

    # Read the local S3 access key.
    access_key = os.getenv("SEAWEEDFS_ACCESS_KEY", "")

    # Read the local S3 secret key.
    secret_key = os.getenv("SEAWEEDFS_SECRET_KEY", "")

    # Read the bucket name.
    bucket = os.getenv("S3_BUCKET", "banking-lakehouse")

    # Fail early if the local access credentials are absent.
    if not access_key or not secret_key:
        raise RuntimeError(
            "SeaweedFS credentials are missing; verify ignored infra/local/.env."
        )

    # Fail early if the bucket name is blank.
    if not bucket.strip():
        raise RuntimeError("S3_BUCKET is empty in the local environment.")

    # Return the immutable settings object.
    return Settings(
        repo_root=root,
        kafka_bootstrap_servers=os.getenv(
            "KAFKA_BOOTSTRAP_SERVERS", "localhost:19092"
        ),
        kafka_topic=os.getenv(
            "KAFKA_PAYMENT_TOPIC", "global-banking.payment.events.v1"
        ),
        s3_endpoint_url=os.getenv(
            "S3_ENDPOINT_URL", "http://127.0.0.1:8333"
        ),
        s3_bucket=bucket,
        s3_access_key=access_key,
        s3_secret_key=secret_key,
        s3_region=os.getenv("S3_REGION", "us-east-1"),
        schema_path=root / "schemas" / "json" / "payment-event-v1.schema.json",
        local_env_path=local_env_path,
    )
