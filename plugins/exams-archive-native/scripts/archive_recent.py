"""Read-only retrieval of fixed December archive records; no arbitrary paths."""
import hashlib, io, json, subprocess, tempfile, zipfile
from pathlib import Path
from urllib.request import urlopen
from urllib.parse import quote

class GithubReadError(RuntimeError):
    pass

REPO = "ianmaciel7/exams-app-archive"
BASE = "snapshots/exams-app/2026-12-08"
TAG = "exams-app-local-project-2026-12-09"
TIMELINE = "archive/2026-12-08-projects-timeline"
MEMBERS = {
    "project": ("exams-app-local-and-project-20261209.zip", "project.json"),
    "project_items": ("exams-app-local-and-project-20261209.zip", "project-items.json"),
    "project_fields": ("exams-app-local-and-project-20261209.zip", "project-fields.json"),
    "local_commits": ("exams-app-local-and-project-20261209.zip", "local-only-commits.txt"),
    "local_refs": ("exams-app-local-and-project-20261209.zip", "local-refs.txt"),
    "public_project": ("exams-app-public-fields-20261209.zip", "project-public.json"),
    "issue_field_definitions": ("exams-app-public-fields-20261209.zip", "issue-field-definitions-public.json"),
    "issue_field_values": ("exams-app-public-fields-20261209.zip", "issue-field-values.json"),
}
# Public, immutable December snapshot fallback. Never use for private sources.
FALLBACK = json.loads(Path(__file__).with_name("archive_recent_public_manifest.json").read_text(encoding="utf-8-sig"))
MAX_BYTES = 20_000_000

def gh(*args):
    try:
        r = subprocess.run(["gh", *args], capture_output=True, timeout=20)
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise GithubReadError("GitHub CLI unavailable or timed out") from exc
    if r.returncode:
        raise GithubReadError("GitHub CLI read failed; check authentication or rate limit")
    return r.stdout

def public_read(url):
    # Only call with fixed archive URLs derived from the trusted manifest.
    with urlopen(url, timeout=30) as response:
        content = response.read(MAX_BYTES + 1)
    if len(content) > MAX_BYTES:
        raise RuntimeError("Public response exceeds limit")
    return content

def api(path):
    return json.loads(gh("api", path))

def pinned(path, ref="main"):
    try:
        sha = api(f"repos/{REPO}/commits/{ref}")["sha"]
        raw = gh("api", "-H", "Accept: application/vnd.github.raw", f"repos/{REPO}/contents/{path}?ref={sha}")
    except GithubReadError:
        sha = FALLBACK["refs"][ref]
        raw = public_read(f"https://raw.githubusercontent.com/{REPO}/{sha}/{quote(path, safe='/')}")
    return raw, f"https://github.com/{REPO}/blob/{sha}/{path}", sha

def assets():
    try:
        return api(f"repos/{REPO}/releases/tags/{TAG}")["assets"]
    except GithubReadError:
        return FALLBACK["assets"]

def member(asset, name):
    a = next((x for x in assets() if x["name"] == asset), None)
    if not a or not a.get("digest", "").startswith("sha256:") or a["size"] > 20_000_000:
        raise RuntimeError("Asset integrity metadata unavailable or exceeds limit")
    with tempfile.TemporaryDirectory() as d:
        try:
            gh("release", "download", TAG, "-R", REPO, "--pattern", asset, "--dir", d)
            raw = Path(d, asset).read_bytes()
        except GithubReadError:
            known = next((x for x in FALLBACK["assets"] if x["name"] == asset), None)
            if not known or known["digest"] != a["digest"] or known["size"] != a["size"]:
                raise RuntimeError("No verified public fallback for this asset")
            raw = public_read(f"https://github.com/{REPO}/releases/download/{TAG}/{quote(asset, safe='')}")
        digest = hashlib.sha256(raw).hexdigest()
        if len(raw) != a["size"] or "sha256:" + digest != a["digest"]:
            raise RuntimeError("Release asset SHA-256 mismatch")
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            info = z.getinfo(name)
            if info.file_size > 20_000_000:
                raise RuntimeError("Member exceeds limit")
            content = z.read(info)
    return content, a["browser_download_url"] + "#" + name, digest

def record(kind, number=None, offset=0, limit=12000):
    if number is not None and not 1 <= number <= 1000000:
        raise ValueError("Invalid record number")
    if kind in ("issue", "pull_request", "timeline"):
        if number is None:
            raise ValueError("Record number required")
        directory = {"issue":"issues","pull_request":"pull-requests","timeline":"timelines"}[kind]
        name = str(number) if kind == "timeline" else f"{number:03d}"
        raw, source, revision = pinned(f"{BASE}/github/{directory}/{name}.json", TIMELINE if kind == "timeline" else "main")
    elif kind in MEMBERS:
        raw, source, revision = member(*MEMBERS[kind])
    elif kind in ("ci_runs", "snapshot_manifest", "recovery_gaps"):
        path = {"ci_runs":"github/actions/workflow-runs.json","snapshot_manifest":"MANIFEST.json","recovery_gaps":"verification/original-public-mirror.json"}[kind]
        raw, source, revision = pinned(f"{BASE}/{path}")
    else:
        raise ValueError("Unsupported record kind")
    content = raw.decode("utf-8-sig")
    if number is not None and kind in ("project_items", "issue_field_values"):
        obj = json.loads(content)
        rows = obj["issues"] if kind == "issue_field_values" else obj["items"]
        matches = [x for x in rows if (x.get("number") if kind == "issue_field_values" else x.get("content", {}).get("number")) == number]
        content = json.dumps(matches, ensure_ascii=False)
    offset, limit = max(0, offset), min(24000, max(1, limit))
    end = min(len(content), offset + limit)
    return {"ok": True, "kind": kind, "source": source, "revision_or_asset_sha256": revision,
            "source_bytes_sha256": hashlib.sha256(raw).hexdigest(), "total_chars": len(content),
            "offset": offset, "next_offset": end if end < len(content) else None,
            "text": content[offset:end], "coverage": "archived record; not complete Git restoration"}

def status():
    raw, source, sha = pinned(f"{BASE}/MANIFEST.json")
    gaps, gap_source, _ = pinned(f"{BASE}/verification/original-public-mirror.json")
    timeline, timeline_source, _ = pinned(f"{BASE}/github/timelines/MANIFEST.json", TIMELINE)
    t = json.loads(timeline)
    return {"ok":True,"manifest_source":source,"manifest_sha":sha,"counts":json.loads(raw).get("counts"),
            "gaps":json.loads(gaps),"gaps_source":gap_source,
            "timeline_source":timeline_source,"timeline_records":t.get("saved"),"timeline_events":t.get("events"),
            "supplement_release":TAG,"assets":[{"name":a["name"],"size":a["size"],"digest":a.get("digest"),"url":a["browser_download_url"]} for a in assets()],
            "coverage":"December records; legacy index and unavailable CI logs are separate"}
