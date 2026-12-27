"""Check the published version manifest. Offline unless --online is explicitly supplied."""
import argparse
import datetime as dt
import json
import os
from pathlib import Path
import re
import tempfile
import time
import urllib.request

REPO = "ruodou233/de-ai-taste"
SKILL = "de-ai-taste"
LOCAL = "v2026.12.28.5"
TTL = 86400


def key(tag):
    if not isinstance(tag, str):
        return None
    m = re.fullmatch(r"v([0-9]{4})\.([0-9]{2})\.([0-9]{2})(?:\.([1-9][0-9]{0,8}))?", tag)
    if m:
        y, month, d, n = m.groups()
        try:
            return dt.date(int(y), int(month), int(d)), int(n or 0)
        except ValueError:
            pass
    return None


def fetch():
    url = "https://raw.githubusercontent.com/" + REPO + "/main/skill-updates.json"
    with urllib.request.urlopen(url, timeout=3) as response:
        versions = json.loads(response.read(32768))
    if not isinstance(versions, dict):
        raise ValueError("Invalid versions")
    return versions


def version_of(entries):
    record = entries.get(SKILL) if isinstance(entries, dict) else None
    return record.get("version") if isinstance(record, dict) else None


def check(online):
    result = {"source": REPO, "skill": SKILL, "installed": LOCAL, "status": "unknown"}
    now = int(time.time())
    try:
        base = Path(os.environ.get("XDG_CACHE_HOME") or Path.home() / ".cache")
        if not base.is_absolute():
            return result
        path = base / "ruodou233" / (REPO.split("/")[1] + "-updates.json")
    except RuntimeError:
        return result
    cache = {}
    try:
        saved = json.loads(path.read_text(encoding="utf-8"))
        if (isinstance(saved, dict) and saved.get("source") == REPO and
                type(saved.get("time")) is int and 0 <= now - saved["time"] < TTL and
                isinstance(saved.get("versions"), dict) and key(version_of(saved["versions"]))):
            cache = saved
    except (OSError, ValueError):
        pass
    if not cache and online:
        try:
            versions = fetch()
        except (OSError, ValueError, EOFError):
            return result
        if not key(version_of(versions)) or key(version_of(versions)) < key(LOCAL):
            return result
        cache = dict(source=REPO, time=now, versions=versions)
        try:
            path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
            with tempfile.NamedTemporaryFile("w", dir=path.parent, delete=False) as f:
                json.dump(cache, f)
            os.replace(f.name, path)
        except OSError:
            pass
    remote = version_of(cache.get("versions"))
    if key(remote) and key(LOCAL):
        if key(remote) > key(LOCAL):
            url = "https://github.com/" + REPO + "/releases/tag/" + remote
            result.update(status="update", latest=remote, release_url=url)
            summary = cache["versions"][SKILL].get("summary")
            if isinstance(summary, str) and summary.strip() and summary.isprintable() and len(summary)<=120:
                result["summary"] = summary.strip()
        elif remote == LOCAL:
            result.update(status="current")
        if result["status"] != "unknown":
            result.update(checked_at=dt.datetime.fromtimestamp(cache["time"], dt.timezone.utc).isoformat())
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--online", action="store_true", help="Allow a GitHub request if the cache expired")
    try:
        print(json.dumps(check(parser.parse_args().online)))
    except Exception:
        print(json.dumps({"status": "unknown"}))
