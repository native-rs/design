#!/usr/bin/env python3
"""Offline review gate for one candidate or release. Does not certify visual quality."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
from urllib.parse import urlparse

APP_CHECKS = {"ui", "keyboard", "theme", "scale"}
KINDS = {"app", "installer"}
HEX40 = re.compile(r"[0-9a-f]{40}\Z")
HEX64 = re.compile(r"[0-9a-f]{64}\Z")
NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*\Z")
REF = re.compile(r"refs/(?:heads|tags)/[A-Za-z0-9._/-]+\Z")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(value):
    return hashlib.sha256(value).hexdigest()


def git(repo, *args):
    return subprocess.run(
        ["git","-c","protocol.allow=never","--no-optional-locks","-C",str(repo), *args], stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL, check=True, timeout=8,
        env={**os.environ, "GIT_ALLOW_PROTOCOL": "", "GIT_NO_LAZY_FETCH": "1"},
    ).stdout


def resolve(repo, ref):
    require(HEX40.fullmatch(ref) or REF.fullmatch(ref), "Invalid exact Git ref")
    return git(repo, "rev-parse", "--verify", ref+"^{commit}").decode().strip()


def pinned_blob(repo, commit, path):
    key = PurePosixPath(path)
    require(not key.is_absolute() and ".." not in key.parts and key.as_posix() == path,
            f"Unsafe blob path: {path}")
    metadata = git(repo, "ls-tree", "--full-tree", commit, "--", path)
    left, sep, right = metadata.partition(b"\t")
    require(sep and right.rstrip(b"\n") == path.encode() and
            left.split()[:2] in ([b"100644",b"blob"],[b"100755",b"blob"]),
            f"Not a regular Git blob: {path}")
    return git(repo, "cat-file", "blob", left.split()[2].decode())


def compare(manifest, repos, artifacts):
    findings = []
    kind = manifest["kind"]
    require(manifest["schema"] == 1 and kind in ("candidate","release"), "Unsupported manifest")
    src = manifest["source"]
    repo, ref, commit = src["repo"], src["ref"], src["commit"]
    require(NAME.fullmatch(repo) and HEX40.fullmatch(commit), "Bad source identity")
    if kind == "release":
        require(ref.startswith("refs/tags/"), "Release requires an existing tag ref")
    else:
        require(not ref.startswith("refs/tags/"), "Candidate is not a release")
    if repo not in repos:
        findings.append(f"source: no local checkout for {repo}")
    elif resolve(repos[repo],ref) != commit:
        findings.append("source: exact ref does not resolve to declared commit")

    anchors = set()
    for entry in manifest["vendor"]:
        upstream = entry["upstream"]
        require(upstream in ("design","sdk") and HEX40.fullmatch(entry["upstream_commit"])
                and HEX64.fullmatch(entry["sha256"]), "Bad vendor pin")
        anchors.add(upstream)
        if repo not in repos or upstream not in repos:
            findings.append(f"vendor: cannot verify local {repo} and {upstream}")
            continue
        if resolve(repos[upstream],entry["upstream_commit"]) != entry["upstream_commit"]:
            findings.append(f"vendor: upstream commit not resolved for {upstream}")
            continue
        origin = pinned_blob(repos[upstream],entry["upstream_commit"],entry["upstream_path"])
        local = pinned_blob(repos[repo],commit,entry["path"])
        if digest(origin) != entry["sha256"] or digest(local) != entry["sha256"]:
            findings.append(f"vendor: {entry['path']} does not match pinned {upstream} bytes")
    if anchors != {"design","sdk"}:
        findings.append("vendor: missing Design/SDK source coverage; generated copies need a dedicated recipe")

    files = {}
    required = set()
    for item in manifest["artifacts"]:
        name = item["name"]
        require(NAME.fullmatch(name) and HEX64.fullmatch(item["sha256"]) and
                item["kind"] in KINDS and name not in files, "Bad or duplicate artifact")
        files[name] = item["sha256"]
        required.update((name,c) for c in (APP_CHECKS if item["kind"]=="app" else {"installer"}))
        path = artifacts / name if artifacts is not None else None
        if path is None or path.is_symlink() or not path.is_file():
            findings.append(f"artifact: missing local bytes for {name}")
        else:
            with path.open("rb") as source:
                if hashlib.file_digest(source,"sha256").hexdigest() != item["sha256"]:
                    findings.append(f"artifact: wrong bytes for {name}")
    require({a["kind"] for a in manifest["artifacts"]} == KINDS, "Need app and installer artifacts")

    seen = set()
    for check in manifest["checks"]:
        name, check_id, status = check["artifact"], check["id"], check["status"]
        key = (name,check_id)
        require(key in required and key not in seen and status in {"pass","fail","not_run"},
                "Invalid or duplicate check")
        seen.add(key)
        if check["subject_sha256"] != files[name] or check["source_commit"] != commit:
            findings.append(f"check: no exact build/asset binding for {name}/{check_id}")
        if status != "pass":
            findings.append(f"check: {name}/{check_id} is {status}")
        if status in {"pass","fail"}:
            loc = urlparse(check.get("evidence",""))
            if (loc.scheme != "https" or loc.netloc != "github.com" or
                    not re.match(r"/native-rs/[^/]+/actions/runs/[0-9]+(?:/|$)",loc.path)
                    or not str(check.get("scope","")).strip()):
                findings.append(f"check: missing recorded scope or run locator for {name}/{check_id}")
    for name, check in sorted(required-seen):
        findings.append(f"check: {name}/{check} is not recorded")
    return {"readiness": "not_ready" if findings else "ready_for_review",
            "kind":kind,"source_commit":commit,"findings":findings,
            "note":"Offline bytes and cross-references only. Review real runs and Windows pixels separately."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest",type=Path)
    parser.add_argument("--repo",action="append",default=[],metavar="NAME=CHECKOUT")
    parser.add_argument("--artifacts",type=Path,help="Existing directory of exact asset bytes; no fetch.")
    args = parser.parse_args()
    try:
        pairs = [item.split("=",1) for item in args.repo]
        repos = {name:Path(path) for name,path in pairs}
        require(len(repos) == len(pairs) and all(NAME.fullmatch(n) for n in repos),
                "Invalid or duplicate checkout selector")
        result = compare(json.loads(args.manifest.read_text(encoding="utf-8")),repos,args.artifacts)
    except (ValueError,TypeError,KeyError,OSError,subprocess.SubprocessError) as err:
        result = {"readiness":"not_ready","findings":[str(err)]}
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return 0 if result["readiness"]=="ready_for_review" else 1


if __name__ == "__main__":
    raise SystemExit(main())
