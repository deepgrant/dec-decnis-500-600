"""Read-only local DEC Notes archive server. Run with python3 portal/server.py."""

import argparse
import contextlib
import datetime as dt
import errno
import json
import mimetypes
import re
import socket
import sqlite3
import sys
from http.client import HTTPConnection, HTTPException
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

BASE = Path(__file__).resolve().parent
SOURCES = {"easynet": "EasyNet", "decuserve": "DECUServe"}
PAGE = 20
THREAD_PAGE = 12
ADDRESS = re.compile(r"(?:[\w$.-]+)?::[\w$-]+", re.UNICODE)
FIELDS = {"all": "", "person": "{author pname}", "subject": "subject", "body": "body"}
MARK, END = "\x02", "\x03"


def connection(data, source):
    db = sqlite3.connect(
        (data / (source + ".sqlite")).resolve().as_uri() + "?mode=ro", uri=True
    )
    db.row_factory = sqlite3.Row
    return db


def bounds(params, key, default, maximum):
    value = int(params.get(key, default))
    if not 0 <= value <= maximum:
        raise ValueError(f"Invalid {key}")
    return value


def source_list(params):
    choice = params.get("archive", "all")
    if choice == "all":
        return SOURCES
    if choice not in SOURCES:
        raise ValueError("Unknown archive")
    return [choice]


def catalog(data):
    result = {}
    for src in SOURCES:
        with contextlib.closing(connection(data, src)) as db:
            rows = db.execute(
                "SELECT key,name,notes,bodies FROM conf ORDER BY name COLLATE NOCASE"
            )
            result[src] = [dict(row) for row in rows]
    return result


def match_expression(query):
    # Quote all user text for FTS5; expose phrases, not FTS syntax.
    terms = re.findall(r'"([^"]+)"|([^\s"]+)', query)
    phrases = [
        '"' + (a or b).replace('"', '""') + '"'
        for a, b in terms
        if re.search(r"\w", a or b)
    ]
    if not phrases:
        raise ValueError("Enter a name, an address or some words to find.")
    return " AND ".join(phrases)


def constraints(params):
    conditions, args = [], []
    if params.get("conf"):
        conditions.append("n.conf IN (SELECT id FROM conf WHERE name=? COLLATE NOCASE)")
        args.append(params["conf"])
    first, last = params.get("from"), params.get("to")
    if first and last and first > last:
        raise ValueError("The start date must come before the end date.")
    for value, op, after in ((first, ">=", 0), (last, "<", 1)):
        if value:
            day = dt.date.fromisoformat(value) + dt.timedelta(days=after)
            conditions.append("n.stamp " + op + " ?")
            args.append((day - dt.date(1970, 1, 1)).days * 86400)
    if params.get("text") == "1":
        conditions.append("n.body IS NOT NULL AND n.body != ''")
    return conditions, args


def search(data, params):
    query = params.get("q", "").strip()
    if len(query) > 240:
        raise ValueError("Use 240 characters or fewer.")
    field = params.get("field", "all")
    if field not in FIELDS:
        raise ValueError("Unknown search field")
    page = bounds(params, "page", 0, 10000)
    oldest = params.get("sort") == "oldest"
    browse = not query and bool(params.get("conf"))
    expr = "" if browse else match_expression(query)
    address = ADDRESS.fullmatch(query)
    if address:
        # A byline must match the full stored address or the final ::username.
        # Text mentions may have punctuation on either side.
        needle = query.casefold()
        rx = re.compile(
            (r"(?<![\w$.-])" if not needle.startswith("::") else "")
            + re.escape(query)
            + r"(?![\w$-])",
            re.IGNORECASE,
        )
    conditions, filter_args = constraints(params)
    hits = []
    limit = (page + 1) * PAGE + 1
    for source in source_list(params):
        with contextlib.closing(connection(data, source)) as db:
            if browse:
                order = "n.stamp,n.id" if oldest else "n.topic,n.reply,n.id"
                sql = f"""SELECT n.id,n.uid,n.root,n.topic,n.reply,n.stamp,n.author,n.pname,n.subject,
                    n.body IS NOT NULL AS has_text,c.name AS conference,c.key AS conf,
                    substr(n.body,1,180) AS excerpt FROM notes n JOIN conf c ON c.id=n.conf
                    WHERE {" AND ".join(conditions)} ORDER BY {order} LIMIT ?"""
                for row in db.execute(sql, (*filter_args, limit)):
                    hit = dict(row)
                    hits.append(
                        dict(
                            hit,
                            archive=source,
                            priority=0,
                            labels=[],
                            score=hit["topic"] * 65536 + hit["reply"],
                        )
                    )
                continue
            paths = [(FIELDS[field], 0, None)]
            if address:

                def authored(value):
                    value = (value or "").casefold()
                    return (
                        value.endswith(needle)
                        if needle.startswith("::")
                        else value == needle
                    )

                db.create_function("byline", 1, authored, deterministic=True)
                db.create_function(
                    "mentions",
                    1,
                    lambda value: bool(value and rx.search(value)),
                    deterministic=True,
                )
                paths = []
                if field in ("all", "person"):
                    paths.append(("author", 0, "byline(n.author)"))
                cols = {
                    "all": ["pname", "subject", "body"],
                    "person": ["pname"],
                    "subject": ["subject"],
                    "body": ["body"],
                }[field]
                check = (
                    "(" + " OR ".join("mentions(n." + col + ")" for col in cols) + ")"
                )
                if field in ("all", "person"):
                    check += " AND NOT byline(n.author)"
                paths.append(("{" + " ".join(cols) + "}", 1, check))
            for scope, priority, predicate in paths:
                match = f"{scope} : ({expr})" if scope else expr
                where = ["search MATCH ?", *conditions]
                if predicate:
                    where.append(predicate)
                order = "n.stamp, n.id" if oldest else "rank"
                sql = f"""SELECT n.id,n.uid,n.root,n.topic,n.reply,n.stamp,n.author,n.pname,n.subject,
                    n.body IS NOT NULL AS has_text,c.name AS conference,c.key AS conf,rank AS score,
                    highlight(search,0,char(2),char(3)) ha,highlight(search,1,char(2),char(3)) hp,
                    highlight(search,2,char(2),char(3)) hs,
                    snippet(search,3,char(2),char(3),' … ',26) excerpt
                    FROM search JOIN notes n ON n.id=search.rowid JOIN conf c ON c.id=n.conf
                    WHERE {" AND ".join(where)} ORDER BY {order} LIMIT ?"""
                for row in db.execute(sql, (match, *filter_args, limit)):
                    hit = dict(row)
                    labels = []
                    for col, label in (
                        ("ha", "Author"),
                        ("hp", "Personal name"),
                        ("hs", "Subject"),
                    ):
                        marked = hit.pop(col)
                        if MARK in (marked or ""):
                            labels.append(label)
                    if MARK in (hit["excerpt"] or ""):
                        labels.append("Message text")
                    hit.update(archive=source, labels=labels, priority=priority)
                    hits.append(hit)
    if oldest:
        hits.sort(key=lambda h: (h["stamp"], h["archive"], h["id"]))
    else:
        hits.sort(key=lambda h: (h["priority"], h["score"], h["archive"], h["id"]))
    start = page * PAGE
    return {
        "hits": hits[start : start + PAGE],
        "more": len(hits) > start + PAGE,
        "page": page,
    }


def thread(data, params):
    src = params.get("archive")
    if src not in SOURCES:
        raise ValueError("Choose an archive")
    topic = bounds(params, "topic", 0, 65535)
    reply = bounds(params, "reply", 0, 65535)
    with contextlib.closing(connection(data, src)) as db:
        conf = db.execute(
            "SELECT * FROM conf WHERE key=?", (params.get("conf"),)
        ).fetchone()
        if conf is None:
            raise LookupError("Conference not found")
        where = "conf=? AND topic=? AND reply=?"
        values = [conf["id"], topic, reply]
        if params.get("uid"):
            where += " AND uid=?"
            values.append(bounds(params, "uid", 0, 2**32 - 1))
        row = db.execute(
            "SELECT * FROM notes WHERE " + where + " ORDER BY id LIMIT 1", values
        ).fetchone()
        if row is None:
            raise LookupError("Note not found")
        group = (conf["id"], row["root"])
        condition = " FROM notes WHERE conf=? AND root=?"
        total = db.execute("SELECT count(*)" + condition, group).fetchone()[0]
        before = db.execute(
            "SELECT count(*)" + condition + " AND (reply,id)<(?,?)",
            (*group, row["reply"], row["id"]),
        ).fetchone()[0]
        page = bounds(params, "page", before // THREAD_PAGE, (total - 1) // THREAD_PAGE)
        notes = db.execute(
            "SELECT uid,topic,reply,stamp,author,pname,subject,body"
            + condition
            + " ORDER BY reply,id LIMIT ? OFFSET ?",
            (*group, THREAD_PAGE, page * THREAD_PAGE),
        )
        base = db.execute(
            "SELECT subject" + condition + " AND reply=0 ORDER BY id LIMIT 1", group
        ).fetchone()
        return {
            "archive": src,
            "conference": conf["name"],
            "member": conf["member"],
            "subject": base[0] if base else "",
            "root": row["root"],
            "selected": row["uid"],
            "page": page,
            "pages": (total + THREAD_PAGE - 1) // THREAD_PAGE,
            "total": total,
            "notes": [dict(n) for n in notes],
        }


class DualStackServer(ThreadingHTTPServer):
    address_family = socket.AF_INET6

    def server_bind(self):
        self.socket.setsockopt(socket.IPPROTO_IPV6, socket.IPV6_V6ONLY, 0)
        super().server_bind()


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlsplit(self.path)
        params = {k: v[-1] for k, v in parse_qs(url.query).items()}
        status = 200
        try:
            if url.path in ("/api/search", "/api/thread", "/api/catalog"):
                if url.path == "/api/catalog":
                    result = self.server.catalog
                else:
                    action = search if url.path == "/api/search" else thread
                    result = action(self.server.data, params)
                content = json.dumps(result, ensure_ascii=True).encode()
                mime = "application/json"
            else:
                paths = {
                    "/": "index.html",
                    "/thread": "index.html",
                    "/collections": "index.html",
                    "/styles.css": "styles.css",
                    "/app.js": "app.js",
                }
                if url.path not in paths:
                    raise LookupError("Page not found")
                path = BASE / "static" / paths[url.path]
                content = path.read_bytes()
                mime = mimetypes.guess_type(path)[0]
        except (ValueError, LookupError, OverflowError) as exc:
            status = 404 if isinstance(exc, LookupError) else 400
            content = json.dumps({"error": str(exc)}).encode()
            mime = "application/json"
        except sqlite3.Error as exc:
            print(f"Search database error: {exc}", file=sys.stderr)
            status, mime = 500, "application/json"
            content = b'{"error":"The archive index could not be read."}'
        self.send_response(status)
        self.send_header("Content-Type", mime + "; charset=utf-8")
        self.send_header("Content-Length", str(len(content)))
        if url.path == "/api/catalog" and self.server.server_address[0] in (
            "::",
            "0.0.0.0",
        ):
            self.send_header("X-DEC-Notes-Listen", "all")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        try:
            self.wfile.write(content)
        except (BrokenPipeError, ConnectionResetError):
            pass


def serving_catalog(port, expected, lan=False):
    """Recognize an existing local portal by the two archive catalogues it serves."""
    with contextlib.closing(HTTPConnection("127.0.0.1", port, timeout=2)) as client:
        try:
            client.request("GET", "/api/catalog")
            response = client.getresponse()
            if (
                response.status != 200
                or response.headers.get_content_type() != "application/json"
                or (lan and response.getheader("X-DEC-Notes-Listen") != "all")
            ):
                return False
            limit = len(json.dumps(expected)) + 1
            payload = response.read(limit)
            return len(payload) < limit and json.loads(payload) == expected
        except (OSError, HTTPException, ValueError, RecursionError):
            return False


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8741)
    parser.add_argument(
        "--lan", action="store_true", help="listen on all network interfaces"
    )
    parser.add_argument("--data", type=Path, default=BASE / "data")
    args = parser.parse_args()
    for source in SOURCES:
        if not (args.data / (source + ".sqlite")).is_file():
            parser.exit(1, "Build the indexes first with python3 portal/build.py\n")
    index_catalog = catalog(args.data)
    server_class, host = ThreadingHTTPServer, "127.0.0.1"
    if args.lan:
        server_class, host = (
            (DualStackServer, "::")
            if socket.has_dualstack_ipv6()
            else (ThreadingHTTPServer, "0.0.0.0")
        )
    try:
        listener = server_class((host, args.port), Handler)
    except OSError as exc:
        if exc.errno != errno.EADDRINUSE:
            raise
        if serving_catalog(args.port, index_catalog, args.lan):
            print(
                f"DEC Notes archive is already running at http://127.0.0.1:{args.port}/"
            )
            sys.exit(0)
        parser.exit(
            1,
            f"Port {args.port} is already in use. Add --port 0 to start the portal on a free port.\n",
        )
    with listener as server:
        server.data = args.data
        server.catalog = index_catalog
        print(f"DEC Notes archive: http://127.0.0.1:{server.server_port}/", flush=True)
        if args.lan:
            print(
                f"Listening on all network interfaces, port {server.server_port}.",
                flush=True,
            )
        server.serve_forever()
