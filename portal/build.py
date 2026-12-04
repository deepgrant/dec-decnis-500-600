"""Build local SQLite/FTS5 indexes from the original ZIPs, one archive at a time."""

import argparse
import contextlib
import fcntl
import os
import sqlite3
from pathlib import Path
from zipfile import ZipFile

DATA = Path(__file__).resolve().parent / "data"
FILES = {"easynet": "decnotes-2023-01-14.zip", "decuserve": "decuserve_conf.zip"}
SCHEMA = """
CREATE TABLE conf (id INTEGER PRIMARY KEY, key TEXT UNIQUE, name TEXT, member TEXT, notes INTEGER, bodies INTEGER);
CREATE TABLE notes (id INTEGER PRIMARY KEY, conf INTEGER, uid INTEGER, root INTEGER, topic INTEGER, reply INTEGER,
    stamp INTEGER, author TEXT, pname TEXT, subject TEXT, body TEXT);
"""
INDEXES = """
CREATE INDEX thread_idx ON notes(conf,root,reply);
CREATE INDEX topic_idx ON notes(conf,topic,reply);
CREATE VIRTUAL TABLE search USING fts5(author,pname,subject,body,content=notes,content_rowid=id,
  tokenize='unicode61');
INSERT INTO search(search) VALUES('rebuild');
"""


def build(source, folder):
    if source == "easynet":
        from easynet import conferences
    else:
        from decuserve import conferences
    target = folder / (source + ".sqlite")
    work = target.with_suffix(".building")
    with (folder / (source + ".lock")).open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        work.unlink(missing_ok=True)
        with (
            ZipFile(folder / FILES[source]) as archive,
            contextlib.closing(sqlite3.connect(work)) as db,
        ):
            db.executescript(
                "PRAGMA journal_mode=OFF; PRAGMA synchronous=OFF; PRAGMA cache_size=-196608;"
                + SCHEMA
            )
            for cid, (key, name, member, rows) in enumerate(conferences(archive), 1):
                start = db.execute("SELECT IFNULL(MAX(id),0) FROM notes").fetchone()[0]
                db.executemany(
                    "INSERT INTO notes(conf,uid,root,topic,reply,stamp,author,pname,subject,body) "
                    "VALUES(?,?,?,?,?,?,?,?,?,?)",
                    ((cid, *r) for r in rows),
                )
                count, bodies = db.execute(
                    "SELECT count(*),count(body) FROM notes WHERE id>?", (start,)
                ).fetchone()
                db.execute(
                    "INSERT INTO conf VALUES(?,?,?,?,?,?)",
                    (cid, key, name, member, count, bodies),
                )
                if cid % 100 == 0 or source == "decuserve":
                    print(
                        f"{source}: {cid} conferences, {start + count:,} notes",
                        flush=True,
                    )
            db.commit()
            print(f"{source}: indexing addresses, names, subjects and text", flush=True)
            db.executescript(INDEXES)
            db.execute("INSERT INTO search(search,rank) VALUES('integrity-check',1)")
            db.commit()
        os.replace(work, target)
        print(f"Ready: {target}", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archives", nargs="*", metavar="archive")
    parser.add_argument("--data", type=Path, default=DATA)
    args = parser.parse_args()
    for name in args.archives or FILES:
        if name not in FILES:
            parser.error("Choose easynet or decuserve")
        build(name, args.data)
