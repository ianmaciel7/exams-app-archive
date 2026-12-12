"""Regression coverage for bounded, read-only historical FTS retrieval."""
import hashlib
import importlib.util
from pathlib import Path
import sqlite3
import tempfile
import unittest
import os

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("content_index", ROOT / "scripts" / "content_index.py")
index = importlib.util.module_from_spec(spec)
spec.loader.exec_module(index)


def baseline(conn, filters, limit=17):
    """Original direct FTS/occurrence join, retained as an independent SQL oracle."""
    sql = """SELECT o.repo, o.ref, o.commit_sha, o.path, o.previous_path,
                    o.status, f.content, bm25(content_fts) AS score
             FROM content_fts f JOIN content_occurrences o ON o.blob_sha=f.blob_sha
             WHERE content_fts MATCH ?"""
    params = ['"sidebar"* AND "navigation"*']
    for key, column in [('repo','repo'),('ref','ref'),('previous_path','previous_path'),
                        ('status','status'),('language','language'),('source_sha','commit_sha')]:
        if key in filters:
            sql += f" AND o.{column}=?"
            params.append(filters[key])
    if 'branch' in filters:
        sql += ' AND (o.ref=? OR o.ref=?)'
        params += [filters['branch'], 'refs/heads/' + filters['branch']]
    if 'path' in filters:
        sql += " AND (o.path=? OR o.previous_path=? OR substr(o.path,-length(?)-1)='/'||? OR substr(o.previous_path,-length(?)-1)='/'||?)"
        params += [filters['path']] * 6
    if 'extension' in filters:
        sql += ' AND o.extension=?'
        params.append('.' + filters['extension'].lstrip('.'))
    sql += ' ORDER BY score,o.repo,o.ref,o.path,CAST(f.start_line AS INTEGER) LIMIT ?'
    params.append(limit)
    return [tuple(row[:-1]) + (round(row[-1], 6),) for row in conn.execute(sql, params)]


class LexicalRegression(unittest.TestCase):
    def setUp(self):
        descriptor, filename = tempfile.mkstemp(prefix='lexical-fixture-', suffix='.sqlite', dir=ROOT / 'tests')
        os.close(descriptor)
        self.db = Path(filename)
        self.conn = index.open_db(self.db)
        for n, content in enumerate(['sidebar navigation archived intent', 'sidebar repeated sidebar navigation', 'recovery requirement semantic bilingual']):
            blob = f'{n:040x}'
            self.conn.execute('INSERT INTO content_fts(content,blob_sha,chunk_id,start_line,end_line,language) VALUES(?,?,?,?,?,?)', (content,blob,n,1,1,'typescript'))
            for k in range(150):
                self.conn.execute('INSERT INTO content_occurrences(repo,ref,commit_sha,path,previous_path,extension,language,blob_sha,status) VALUES(?,?,?,?,?,?,?,?,?)', ('repo' if k%2 else 'other','refs/heads/main' if k%3 else 'history/old',f'{k:040x}',f'src/{k}.tsx','src/removed.tsx' if k%5==0 else '', '.tsx','typescript',blob,'renamed' if k%5==0 else 'commit'))
        self.conn.commit()

    def tearDown(self):
        self.conn.close()
        self.db.unlink(missing_ok=True)

    def test_ranking_filters_multiplicity(self):
        cases = [{}, {'repo':'repo'}, {'ref':'history/old'}, {'branch':'main'}, {'previous_path':'src/removed.tsx'}, {'path':'removed.tsx'}, {'status':'renamed','extension':'tsx','language':'typescript'}, {'source_sha':f'{5:040x}'}, {'repo':'absent'}]
        fields = ['repository','ref','commit_sha','path','previous_path','status','snippet','score']
        for filters in cases:
            with self.subTest(filters=filters):
                actual = index.search(self.conn, 'sidebar navigation', limit=17, **filters)
                self.assertEqual(baseline(self.conn, filters), [tuple(row[field] for field in fields) for row in actual])

    def test_readonly_never_creates_or_writes(self):
        before = hashlib.sha256(self.db.read_bytes()).hexdigest()
        conn = index.open_read_db(self.db)
        try:
            self.assertTrue(index.search(conn,'sidebar',repo='repo',limit=2))
            with self.assertRaises(sqlite3.OperationalError):
                conn.execute('CREATE TABLE forbidden(n)')
        finally:
            conn.close()
        self.assertEqual(before,hashlib.sha256(self.db.read_bytes()).hexdigest())
        missing = self.db.with_suffix('.missing.sqlite')
        with self.assertRaises(sqlite3.OperationalError):
            index.open_read_db(missing)
        self.assertFalse(missing.exists())

    def test_database_error_not_empty_success(self):
        conn = sqlite3.connect(':memory:')
        try:
            with self.assertRaises(RuntimeError):
                index.search(conn,'sidebar')
        finally:
            conn.close()


if __name__ == '__main__':
    unittest.main(verbosity=2)
