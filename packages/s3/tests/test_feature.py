"""A run of the `skein` command on objects of a store, which is `moto`'s server."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from collections.abc import Iterator
from pathlib import Path
from typing import Any

import boto3
import pytest
from moto.server import ThreadedMotoServer

PROJECT = Path(__file__).parent / "project"
KEYS = {
    "SKEIN_DRIVERS__FILES__ACCESS_KEY_ID": "test-key",
    "SKEIN_DRIVERS__FILES__SECRET_ACCESS_KEY": "test-secret-0123456789",
}


@pytest.fixture
def server() -> Iterator[str]:
    running = ThreadedMotoServer(ip_address="127.0.0.1", port=0, verbose=False)
    running.start()
    host, port = running.get_host_and_port()
    yield f"http://{host}:{port}"
    running.stop()


@pytest.fixture
def store(server: str) -> Any:
    client = boto3.client(
        "s3",
        endpoint_url=server,
        region_name="us-east-1",
        aws_access_key_id="test-key",
        aws_secret_access_key="test-secret-0123456789",
    )
    client.create_bucket(Bucket="bucket")
    return client


def run(root: Path, server: str, *inputs: str) -> subprocess.CompletedProcess[str]:
    more = [part for given in inputs for part in ("--input", given)]
    environ = {
        **os.environ,
        **KEYS,
        "SKEIN_DRIVERS__FILES__ENDPOINT_URL": server,
        "SKEIN_DRIVERS__FILES__REGION": "us-east-1",
        "SKEIN_DRIVERS__FILES__ADDRESSING_STYLE": "path",
    }
    command = [str(Path(sys.executable).with_name("skein")), "run", "flows/count.skein", *more]
    return subprocess.run(
        command, cwd=root, env=environ, capture_output=True, text=True, timeout=100, check=False
    )


def test_a_run_on_an_object(server: str, store: Any, tmp_path: Path) -> None:
    root = tmp_path / "project"
    shutil.copytree(PROJECT, root)
    rows = [{"name": "Ada"}, {"name": "Grace"}]
    body = "".join(json.dumps(row) + "\n" for row in rows).encode()
    store.put_object(Bucket="bucket", Key="x.jsonl", Body=body)
    inputs = ("data=s3://bucket/x.jsonl", "out=s3://bucket/last.txt")
    done = run(root, server, *inputs)
    assert done.returncode == 0, done.stdout + done.stderr
    assert store.get_object(Bucket="bucket", Key="last.txt")["Body"].read() == b"Grace"

    missing = run(root, server, "data=s3://bucket/none.jsonl", "out=s3://bucket/last.txt")
    assert missing.returncode != 0
    assert "s3://bucket/none.jsonl does not exist" in missing.stdout + missing.stderr
