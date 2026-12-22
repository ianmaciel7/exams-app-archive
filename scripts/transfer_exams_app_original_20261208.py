#!/usr/bin/env python3
"""Transfer the original private Exams App recovery release into the public Archive.

Run from a trusted terminal with authenticated gh, age and Python 3.11+.
Use a private/encrypted temporary volume. age prompts for the passphrase;
keep it independently of GitHub. Never upload the plaintext bundle or logs.
No source deletion. Dry-run unless --apply is supplied.
"""
import argparse, hashlib, json, os, pathlib, subprocess, tarfile, tempfile, zipfile

SOURCE="ianmaciel7/exams-app"
ARCHIVE="ianmaciel7/exams-app-archive"
SOURCE_TAG="private-recovery-20261208"
DEST_TAG="exams-app-original-2026-12-08-encrypted"
PIN="649a6bc9e0ff656521f8a1adcb0981d940d2580c"
ASSETS={"exams-app-all-refs.bundle","refs.txt","dev-tree.txt","manifest.txt","SHA256SUMS.txt","exams-app-ci-recovery.zip","CI-SHA256SUMS.txt"}

def cmd(*args, **kw):
    return subprocess.check_output(args, **kw)
def gh(*args):
    return cmd("gh",*args)
def sha(p):
    with p.open("rb") as f: return hashlib.file_digest(f,"sha256").hexdigest()
def verify_sums(directory, filename):
    for line in (directory/filename).read_text().splitlines():
        digest,name=line.split(maxsplit=1)
        name=name.lstrip("*")
        if pathlib.Path(name).name!=name or sha(directory/name)!=digest:
            raise RuntimeError("Invalid checksum or path")
def project_export(dst):
    # Only Projects V2 linked to the source repository, not every account project.
    query='''query($endCursor:String) {
      repository(owner:"ianmaciel7",name:"exams-app") {
        projectsV2(first:100,after:$endCursor) {
          nodes { id number title url closed owner { ... on User { login } ... on Organization { login } } }
          pageInfo { hasNextPage endCursor }
        }
      }
    }'''
    try:
        pages=json.loads(gh("api","graphql","--paginate","--slurp","-f","query="+query))
        projects=[p for page in pages for p in page["data"]["repository"]["projectsV2"]["nodes"]]
        (dst/"projects.json").write_text(json.dumps(projects,indent=2))
        for p in projects:
            owner=p["owner"]["login"]; n=str(p["number"])
            for action,name in [("view","details"),("field-list","fields"),("item-list","items")]:
                args=["project",action,n,"--owner",owner,"--format","json"]
                if action!="view": args+=["--limit","10000"]
                (dst/f"{owner}-{n}-{name}.json").write_bytes(gh(*args))
        return {"status":"linked_projects_exported","count":len(projects),"limitation":"Current fields and items only; board view layout and historical field events not guaranteed."}
    except (subprocess.CalledProcessError,KeyError,ValueError,TypeError):
        return {"status":"incomplete","reason":"Projects V2 query or read scope unavailable; do not declare full recovery."}

def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument("--apply",action="store_true"); a=ap.parse_args()
    print(json.dumps({"source":SOURCE,"destination":ARCHIVE,"source_tag":SOURCE_TAG,"destination_tag":DEST_TAG,"apply":a.apply}))
    if not a.apply:return
    if not json.loads(gh("api","repos/"+SOURCE))["private"]:
        raise RuntimeError("Source privacy assumption changed")
    existing=json.loads(gh("release","list","-R",ARCHIVE,"--limit","1000","--json","tagName"))
    if any(r["tagName"]==DEST_TAG for r in existing):
        raise RuntimeError("Destination already exists; refusing overwrite")
    with tempfile.TemporaryDirectory(prefix="exams-recovery-") as tmp:
        root=pathlib.Path(tmp); payload=root/"payload"; payload.mkdir(mode=0o700)
        gh("release","download",SOURCE_TAG,"-R",SOURCE,"-D",str(payload))
        if not ASSETS.issubset({p.name for p in payload.iterdir()}): raise RuntimeError("Missing expected recovery assets")
        verify_sums(payload,"SHA256SUMS.txt"); verify_sums(payload,"CI-SHA256SUMS.txt")
        bundle=payload/"exams-app-all-refs.bundle"; restored=root/"restored.git"
        cmd("git","clone","--mirror",str(bundle),str(restored),stderr=subprocess.STDOUT)
        cmd("git","-C",str(restored),"fsck","--full",stderr=subprocess.STDOUT)
        if cmd("git","-C",str(restored),"rev-parse","refs/heads/recovery-dev-20261208").decode().strip()!=PIN:
            raise RuntimeError("Pinned original dev not restored")
        with zipfile.ZipFile(payload/"exams-app-ci-recovery.zip") as z:
            if z.testzip() is not None: raise RuntimeError("CI zip corrupt")
            ci=json.loads(z.read("MANIFEST.json"))
        projects=payload/"projects"; projects.mkdir()
        report={"source":SOURCE,"pinned_dev":PIN,"original_git_verified":True,
                "ci_logs":ci.get("log_count"),"ci_remaining_errors":ci.get("remaining_errors"),
                "projects":project_export(projects),"limitations":["Untracked local files, deleted or expired remote data, external attachments and project field history not guaranteed."]}
        (payload/"RECOVERY.json").write_text(json.dumps(report,indent=2))
        plain=root/"recovery.tar"; cipher=root/"exams-app-original-recovery.tar.age"
        with tarfile.open(plain,"w") as t:t.add(payload,arcname="payload")
        subprocess.run(["age","-p","-o",str(cipher),str(plain)],check=True)
        proof=root/"proof.tar"
        subprocess.run(["age","-d","-o",str(proof),str(cipher)],check=True)
        if sha(proof)!=sha(plain):raise RuntimeError("Decryption mismatch")
        proof.unlink()
        if cipher.stat().st_size>=2*1024**3:raise RuntimeError("Asset exceeds GitHub limit; partition securely")
        digest=sha(cipher)
        gh("release","create",DEST_TAG,"-R",ARCHIVE,"--target","main","--draft","--title","Encrypted Exams App original recovery","--notes","Authenticated age ciphertext. SHA-256: "+digest)
        gh("release","upload",DEST_TAG,str(cipher),"-R",ARCHIVE)
        returned=root/"redownload";returned.mkdir()
        gh("release","download",DEST_TAG,"-R",ARCHIVE,"-D",str(returned))
        remote=returned/cipher.name
        if sha(remote)!=digest:raise RuntimeError("Remote ciphertext checksum mismatch")
        subprocess.run(["age","-d","-o",str(proof),str(remote)],check=True)
        if sha(proof)!=sha(plain):raise RuntimeError("Remote decryption mismatch")
        gh("release","edit",DEST_TAG,"-R",ARCHIVE,"--draft=false")
        print(json.dumps({"encrypted_transfer_verified":True,"destination":DEST_TAG,"cipher_sha256":digest,**report},indent=2))
if __name__=="__main__":main()
