"""Prepare a public Grok mirror and append only its rows to an existing archive."""
import contextlib
import argparse, hashlib, os, pathlib, re, shutil, sqlite3, stat, subprocess, sys, tempfile, zipfile
SHA = '72e6317d9fbc3a0eb9e21df2b6ed38b2f62441cd5d529f897255a4b9ecdf67c2'
REPO = 'grok-bot-public-evidence-2026-12-19'
PREFIX = 'References/design/grok-bot/'
TABLES = {'refs':'name,sha','commits':'sha,date,subject','changes':'sha,status,path,previous_path','images':'path,blob,commit_sha,kind,bytes','commit_fts':'subject,sha','change_fts':'path,sha,status'}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--zip',required=True,type=pathlib.Path)
    p.add_argument('--mirror',required=True,type=pathlib.Path)
    p.add_argument('--db',required=True,type=pathlib.Path)
    p.add_argument('--canonical-scripts',required=True,type=pathlib.Path)
    p.add_argument('--apply',action='store_true', help='Write mirror and append its public rows; otherwise stage and verify only.')
    a=p.parse_args()
    if a.zip.stat().st_size>2_000_000 or hashlib.sha256(a.zip.read_bytes()).hexdigest()!=SHA:
        raise ValueError('Unexpected ZIP SHA-256')
    mirror=a.mirror.resolve()
    if mirror.name!=REPO+'.git' or not mirror.parent.is_dir() or not a.db.is_file():
        raise ValueError('Supply an existing history DB and the expected new mirror path')
    sys.path.insert(0,str(a.canonical_scripts.resolve()))
    from archive_index import ingest, open_db
    env={**os.environ,'GIT_AUTHOR_NAME':'Public evidence','GIT_AUTHOR_EMAIL':'archive@example.invalid','GIT_COMMITTER_NAME':'Public evidence','GIT_COMMITTER_EMAIL':'archive@example.invalid','GIT_AUTHOR_DATE':'2026-12-19T12:00:00Z','GIT_COMMITTER_DATE':'2026-12-19T12:00:00Z','GIT_CONFIG_NOSYSTEM':'1','GIT_CONFIG_GLOBAL':os.devnull}
    def git(*args):
        return subprocess.check_output(['git','-c','core.hooksPath='+os.devnull,'-c','core.autocrlf=false','-c','commit.gpgSign=false',*map(str,args)],env=env,stderr=subprocess.DEVNULL,text=True).strip()
    with tempfile.TemporaryDirectory(prefix=REPO+'-') as td:
        tmp=pathlib.Path(td); tree=tmp/'project';tree.mkdir()
        with zipfile.ZipFile(a.zip) as z:
            items=z.infolist()
            if len(items)!=14 or sum(i.file_size for i in items)>2_000_000:
                raise ValueError('Unexpected ZIP contents')
            seen=set()
            for i in items:
                path=i.filename
                if not path.startswith(PREFIX) or not re.fullmatch(r'[A-Za-z0-9_./-]+',path) or any(part in ('','.','..') or part.startswith('.') for part in path.split('/')) or path.casefold() in seen or pathlib.Path(path).suffix.lower() not in {'.png','.md','.json'} or stat.S_ISLNK(i.external_attr>>16):
                    raise ValueError('Unexpected member')
                seen.add(path.casefold())
                data=z.read(i)
                if path.endswith('.png') and not data.startswith(b'\x89PNG\r\n\x1a\n'): raise ValueError('Invalid PNG')
                target=tree/path;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(data)
        zip_path=PREFIX+'GROK-BOT-DESIGN-SYSTEM.zip'
        shutil.copyfile(a.zip,tree/zip_path)
        git('init','-q','--object-format=sha1','-b','main',tree)
        git('-C',tree,'add','--','References')
        git('-C',tree,'commit','-q','-m','Grok Bot public design evidence')
        ref=git('-C',tree,'rev-parse','HEAD')
        scratch=tmp/(REPO+'.git')
        git('clone','--quiet','--bare',tree,scratch)
        index=tmp/'public.sqlite'; c=open_db(index)
        data=ingest(scratch,REPO,c)
        if data['images']!=2 or data['changes']!=15 or data['commits']!=1: raise ValueError('Unexpected indexed coverage')
        if c.execute("SELECT COUNT(*) FROM change_fts WHERE change_fts MATCH 'grok' AND path=?",(zip_path,)).fetchone()[0]!=1: raise ValueError('ZIP missing from FTS')
        c.close()
        print(dict(data,ref=ref,zip_path=zip_path,apply=a.apply))
        if not a.apply: return
        if mirror.exists() and git('--git-dir='+str(mirror),'rev-parse','refs/heads/main')!=ref:
            raise ValueError('Existing mirror diverges')
        with contextlib.closing(sqlite3.connect(a.db.resolve().as_uri()+'?mode=rw',uri=True,timeout=5)) as db:
            db.execute('ATTACH DATABASE ? AS stage',(str(index),))
            db.execute('BEGIN IMMEDIATE')
            current=db.execute('SELECT id,source FROM main.repositories WHERE name=?',(REPO,)).fetchone()
            if current:
                if current[1]!=str(mirror) or not mirror.is_dir() or db.execute('SELECT sha FROM main.refs WHERE repo_id=? AND name=?',(current[0],'refs/heads/main')).fetchone()!=(ref,):
                    raise ValueError('Existing source differs; no changes made')
                for t,cols in TABLES.items():
                    actual=db.execute(f'SELECT {cols} FROM main.{t} WHERE repo_id=? ORDER BY {cols}',(current[0],)).fetchall()
                    expected=db.execute(f'SELECT {cols} FROM stage.{t} ORDER BY {cols}').fetchall()
                    if actual!=expected: raise ValueError('Existing indexed source differs; no changes made')
                return
            for t,cols in TABLES.items():
                db.execute(f'SELECT repo_id,{cols} FROM main.{t} LIMIT 0')
                if db.execute(f'SELECT COUNT(*) FROM stage.{t}').fetchone()[0]==0: raise ValueError(f'Missing staging rows in {t}')
            if not mirror.exists():
                with tempfile.TemporaryDirectory(prefix='.grok-mirror-',dir=mirror.parent) as m:
                    staging=pathlib.Path(m)/'mirror'
                    shutil.copytree(scratch,staging)
                    staging.rename(mirror)
            try:
                rid=db.execute("INSERT INTO main.repositories(name,source,indexed_at) SELECT name,?,indexed_at FROM stage.repositories",(str(mirror),)).lastrowid
                for t,cols in TABLES.items():
                    db.execute(f'INSERT INTO main.{t}(repo_id,{cols}) SELECT ?,{cols} FROM stage.{t}',(rid,))
                if db.execute("SELECT COUNT(*) FROM main.change_fts WHERE change_fts MATCH 'grok' AND repo_id=?", (rid,)).fetchone()[0]!=15: raise ValueError('Destination search check failed')
                db.commit()
            except BaseException:
                db.rollback()
                # Public mirror left inert for retry; existing mirror is never deleted.
                raise

if __name__=='__main__': main()
