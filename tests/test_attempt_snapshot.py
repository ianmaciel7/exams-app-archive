import hashlib
from contextlib import closing
from pathlib import Path
import sqlite3
import sys
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts" if (ROOT/"scripts").is_dir() else ROOT/"canonical"/"scripts"))
sys.path.insert(0,str(Path(__file__).resolve().parent))
import attempt_snapshot as a

SHA="a"*40

class SnapshotTest(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.db=Path(self.temp.name)/"snapshot.sqlite"
        with closing(sqlite3.connect(self.db)) as c:
            c.executescript("CREATE TABLE repositories(id INTEGER,name TEXT,source TEXT); CREATE TABLE attempt_01_provenance(repo_id INTEGER,sha TEXT,path TEXT,zip_member TEXT,sha256 TEXT,git_blob TEXT,bytes INTEGER); CREATE VIRTUAL TABLE attempt_01_body_fts USING fts5(path,body,sha UNINDEXED,repo_id UNINDEXED);")
            c.execute("INSERT INTO repositories VALUES(1,?,?)",(a.REPO,"release://test"))
            c.commit()
        self.add("docs/intent.md","Approved reading questions in Portuguese.\r\nAprovação de questões.")
        self.add(".env","secret placeholder")
        self.add("docs/tampered.md","approved stale body",tamper=True)
        self.add("docs/sensitive.md","ghp_"+"a"*30)

    def tearDown(self):
        self.temp.cleanup()

    def add(self,path,text,tamper=False):
        raw=text.encode()
        digest=hashlib.sha256(raw).hexdigest()
        blob=hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()
        with closing(sqlite3.connect(self.db)) as c:
            c.execute("INSERT INTO attempt_01_provenance VALUES(1,?,?,?,?,?,?)",(SHA,path,path,digest,blob,len(raw)))
            c.execute("INSERT INTO attempt_01_body_fts VALUES(?,?,?,1)",(path,text+"tampered" if tamper else text,SHA))
            c.commit()

    def test_exact_read_and_readonly(self):
        before=hashlib.sha256(self.db.read_bytes()).hexdigest()
        r=a.read(self.db,a.REPO,SHA,"docs/intent.md",0,8)
        self.assertEqual(r["text"],"Approved")
        self.assertEqual(r["next_offset"],8)
        self.assertEqual(r["source"],"release://test")
        self.assertEqual(hashlib.sha256(self.db.read_bytes()).hexdigest(),before)
        with closing(a._open(self.db)) as c:
            with self.assertRaises(sqlite3.OperationalError):
                c.execute("CREATE TABLE forbidden(x)")
        with self.assertRaises(sqlite3.OperationalError):
            a.tree(self.db.with_name("missing.sqlite"),a.REPO,SHA)
        self.assertFalse(self.db.with_name("missing.sqlite").exists())

    def test_paths_identity_checksums_secrets(self):
        for path in ("../docs/intent.md","C:/x",".env",".aws/credentials","/x","docs\\intent.md"):
            with self.assertRaises(ValueError):
                a.read(self.db,a.REPO,SHA,path)
        for path in ("docs/tampered.md","docs/sensitive.md"):
            with self.assertRaises(ValueError):
                a.read(self.db,a.REPO,SHA,path)
        with self.assertRaises(ValueError):
            a.tree(self.db,"another",SHA)
        with self.assertRaises(ValueError):
            a.read(self.db,a.REPO,"HEAD","docs/intent.md")

    def test_tree_search_bounded_provenance(self):
        t=a.tree(self.db,a.REPO,SHA,0,1)
        self.assertEqual(t["total"],3)
        self.assertEqual(t["withheld_paths"],1)
        self.assertEqual(len(t["paths"]),1)
        r=a.search(self.db,'approved OR "',a.REPO)
        self.assertEqual(r["results"],[])
        r=a.search(self.db,"approved",a.REPO)
        self.assertEqual(len(r["results"]),1)
        self.assertEqual(r["results"][0]["commit_sha"],SHA)
        self.assertIn("snapshot",r["coverage_warning"])
        self.assertEqual(r["withheld_candidates"],1)

if __name__=="__main__":
    unittest.main()
