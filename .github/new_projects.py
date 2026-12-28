"""Bring the packages that PyPI lacks there, a few each evening.

    python .github/new_projects.py room       # how many new projects PyPI allows now
    python .github/new_projects.py tonight    # start the job `publish` of the newest tag again

PyPI lets an account make 4 projects in 24 hours, for all repositories of Skein together. They
take their turn in the order of LINE: a repository waits until those before it have everything
there. It uploads nothing itself, and it does nothing when no package is missing.
"""

import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import UTC, datetime, timedelta
from typing import Any

LINE = ["skein-drivers", "skein-steps", "skein-platform", "skein-tools"]
OTHERS = ["skein-core", "skein-editor", "iraven-odin"]  # of the same account
LIMIT = 4
DAY = timedelta(hours=24, minutes=2)
PATIENCE = timedelta(hours=4)  # how long an evening waits until the day of the last ones is over
GITHUB = "https://api.github.com/repos/iRavenIO"


def fetch(url: str, method: str = "GET") -> bytes | None:
    """What an address answers; None when nothing is there. A question is asked again after a
    fault of the server, an order never."""
    headers = {"Cache-Control": "no-cache"}
    if url.startswith(GITHUB) and os.environ.get("GH_TOKEN"):
        headers["Authorization"] = f"Bearer {os.environ['GH_TOKEN']}"
    request = urllib.request.Request(url, headers=headers, method=method)
    for pause in (2, 8, 30, 90, None):
        try:
            with urllib.request.urlopen(request, timeout=30) as answer:
                return bytes(answer.read())
        except urllib.error.HTTPError as error:
            if error.code == 404:
                return None
            if method != "GET" or pause is None or error.code not in (429, 500, 502, 503, 504):
                raise
        except OSError:
            if method != "GET" or pause is None:
                raise
        time.sleep(pause)
    raise AssertionError("the last try answers or raises")


def ask(url: str) -> Any:
    answer = fetch(url)
    return None if answer is None else json.loads(answer)


def packages(repository: str) -> list[str]:
    """What a repository publishes, in its order."""
    order = fetch(f"https://raw.githubusercontent.com/iRavenIO/{repository}/main/.github/order.txt")
    # Without the file it is one package, with the name of the repository.
    return [repository] if order is None else order.decode().split()


def made(name: str) -> datetime | None:
    """When the project came to PyPI; None when it is not there."""
    page = ask(f"https://pypi.org/pypi/{name}/json")
    times = [
        datetime.fromisoformat(file["upload_time_iso_8601"])
        for files in (page or {"releases": {}})["releases"].values()
        for file in files
    ]
    return min(times, default=None)


def recent(times: list[datetime | None], now: datetime) -> list[datetime]:
    """The projects of the last 24 hours, the oldest first."""
    return sorted(at for at in times if at is not None and now - at < DAY)


def free_at(times: list[datetime | None], wanted: int, now: datetime) -> datetime:
    """The moment from which PyPI takes `wanted` new projects."""
    last = recent(times, now)
    over = len(last) + wanted - LIMIT
    return last[over - 1] + DAY if over > 0 else now


def everything() -> dict[str, datetime | None]:
    names = [name for repository in LINE for name in packages(repository)]
    return {name: made(name) for name in [*names, *OTHERS]}


def publish_again(repository: str) -> None:
    """Start the job `publish` of the newest tag again. The tag decides what is built, not main."""
    tags = [tag["name"] for tag in ask(f"{GITHUB}/{repository}/tags?per_page=100")]
    numbers = [tag for tag in tags if re.fullmatch(r"\d+\.\d+\.\d+", tag)]
    newest = max(numbers, key=lambda tag: [int(part) for part in tag.split(".")])
    runs = ask(
        f"{GITHUB}/{repository}/actions/workflows/release.yml/runs?event=push&branch={newest}"
    )
    if not runs["workflow_runs"]:
        sys.exit(f"the tag {newest} has no run of release.yml")
    run = runs["workflow_runs"][0]
    if run["status"] != "completed":
        print(f"the run of {newest} is not over: it publishes by itself")
        return
    jobs = ask(f"{GITHUB}/{repository}/actions/runs/{run['id']}/jobs")["jobs"]
    job = next(job for job in jobs if job["name"] == "publish")
    if fetch(f"{GITHUB}/{repository}/actions/jobs/{job['id']}/rerun", "POST") is None:
        sys.exit(f"GitHub did not start the job publish of {newest} again")
    print(f"started the job publish of {newest} again: {run['html_url']}")


def tonight(repository: str) -> None:
    there = everything()
    for before in LINE[: LINE.index(repository)]:
        if waiting := [name for name in packages(before) if there[name] is None]:
            print(f"{before} comes first: it still lacks {len(waiting)}")
            return
    missing = [name for name in packages(repository) if there[name] is None]
    if not missing:
        print("every package is on PyPI")
        return
    now = datetime.now(UTC)
    start = free_at(list(there.values()), min(LIMIT, len(missing)), now)
    if start - now > PATIENCE:
        print(f"{len(missing)} are missing, and PyPI takes new ones from {start:%d %B %H:%M} UTC")
        return
    print(f"{len(missing)} are missing; starting at {max(start, now):%H:%M} UTC", flush=True)
    time.sleep(max(0.0, (start - now).total_seconds()))
    publish_again(repository)
    for _ in range(40):
        time.sleep(30)
        if new := [name for name in missing if made(name) is not None]:
            print(f"new on PyPI: {', '.join(new)}")
            return
    sys.exit("nothing new came to PyPI in 20 minutes: see the run of release.yml")


if __name__ == "__main__":
    if sys.argv[1:] == ["room"]:
        print(max(0, LIMIT - len(recent(list(everything().values()), datetime.now(UTC)))))
    elif sys.argv[1:] == ["tonight"]:
        tonight(os.environ["GITHUB_REPOSITORY"].partition("/")[2])
    else:
        sys.exit(__doc__)
