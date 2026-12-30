"""Small S3 storage adapter for SeaweedFS and AWS-compatible object stores."""

# Import JSON encoding and path utilities.
import json
from pathlib import Path
from typing import Any

# Import Boto3 and its S3 connection configuration.
import boto3
from botocore.config import Config


# Create an S3 client using the local endpoint and local-only credentials.
def create_s3_client(settings):
    # Configure path-style addressing for the local S3-compatible service.
    client_config = Config(
        signature_version="s3v4",
        s3={"addressing_style": "path"},
        retries={"max_attempts": 3, "mode": "standard"},
    )

    # Return a Boto3 client targeting the SeaweedFS endpoint.
    return boto3.client(
        "s3",
        endpoint_url=settings.s3_endpoint_url,
        aws_access_key_id=settings.s3_access_key,
        aws_secret_access_key=settings.s3_secret_key,
        region_name=settings.s3_region,
        config=client_config,
    )


# Upload bytes to a named object key.
def put_bytes(
    client,
    bucket: str,
    key: str,
    body: bytes,
    content_type: str = "application/octet-stream",
    metadata: dict[str, str] | None = None,
) -> None:
    # Upload the object with content type and optional metadata.
    client.put_object(
        Bucket=bucket,
        Key=key,
        Body=body,
        ContentType=content_type,
        Metadata=metadata or {},
    )


# Upload a local file to object storage.
def put_file(
    client,
    bucket: str,
    key: str,
    path: Path,
    content_type: str = "application/octet-stream",
    metadata: dict[str, str] | None = None,
) -> None:
    # Read the local file bytes.
    body = path.read_bytes()

    # Store those bytes in the configured bucket.
    put_bytes(client, bucket, key, body, content_type, metadata)


# Upload a JSON manifest using stable UTF-8 formatting.
def put_json(
    client,
    bucket: str,
    key: str,
    payload: dict[str, Any],
    metadata: dict[str, str] | None = None,
) -> None:
    # Serialize the JSON document without credentials or extra whitespace.
    body = json.dumps(
        payload,
        sort_keys=True,
        separators=(",", ":"),
        default=str,
    ).encode("utf-8")

    # Upload the manifest as a JSON object.
    put_bytes(
        client,
        bucket,
        key,
        body,
        content_type="application/json",
        metadata=metadata,
    )
