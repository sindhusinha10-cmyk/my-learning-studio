#!/usr/bin/env python3
"""Private local, page-level lexical PDF search. Search hits are leads, not verified facts."""
import argparse
import hashlib
import re
import sqlite3
import sys
from pathlib import Path

SOURCE_ID = re.compile(r'^[A-Za-z0-9][A-Za-z0-9._-]{0,79}$')
MIN_TEXT = 40
MAX_PAGES = 100


class SearchError(Exception):
    pass


def checksum(path):
    digest = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(block)
    return digest.hexdigest()


def safe_db(root, db):
    root = Path(root).resolve()
    scratch = root / 'scratch'
    if scratch.is_symlink():
        raise SearchError('scratch directory must not be a symlink')
    scratch = scratch.resolve()
    path = Path(db)
    if not path.is_absolute():
        path = root / path
    if path.is_symlink():
        raise SearchError('database file must not be a symlink')
    path = path.resolve()
    if not path.is_relative_to(scratch) or path == scratch:
        raise SearchError('database must be in the repository scratch directory')
    path.parent.mkdir(parents=True, exist_ok=True)
    return path


def connect(root, db):
    path = safe_db(root, db)
    try:
        connection = sqlite3.connect(path)
        connection.execute('PRAGMA foreign_keys=ON')
        connection.executescript('''
            CREATE TABLE IF NOT EXISTS documents (
                id TEXT PRIMARY KEY, subject TEXT NOT NULL, title TEXT NOT NULL,
                path TEXT NOT NULL, sha256 TEXT NOT NULL, pages_total INTEGER NOT NULL);
            CREATE TABLE IF NOT EXISTS pages (
                rowid INTEGER PRIMARY KEY, source_id TEXT NOT NULL REFERENCES documents(id),
                page INTEGER NOT NULL, text TEXT NOT NULL, UNIQUE(source_id, page));
            CREATE TABLE IF NOT EXISTS page_status (
                source_id TEXT NOT NULL REFERENCES documents(id), page INTEGER NOT NULL,
                status TEXT NOT NULL, chars INTEGER NOT NULL, PRIMARY KEY(source_id, page));
            CREATE VIRTUAL TABLE IF NOT EXISTS pages_fts USING fts5(text, content='pages', content_rowid='rowid');
            CREATE TRIGGER IF NOT EXISTS pages_insert AFTER INSERT ON pages BEGIN
                INSERT INTO pages_fts(rowid, text) VALUES (new.rowid, new.text);
            END;
            CREATE TRIGGER IF NOT EXISTS pages_delete AFTER DELETE ON pages BEGIN
                INSERT INTO pages_fts(pages_fts, rowid, text) VALUES('delete', old.rowid, old.text);
            END;
        ''')
        return connection
    except sqlite3.Error as exc:
        raise SearchError(f'SQLite/FTS5 error: {exc}') from exc


def pdf_reader(path):
    try:
        from pypdf import PdfReader
    except ImportError as exc:
        raise SearchError('pypdf is not installed; see the retrieval guide for local setup') from exc
    try:
        reader = PdfReader(path)
        if reader.is_encrypted:
            raise SearchError('encrypted PDF: obtain a permitted accessible copy')
        return reader
    except SearchError:
        raise
    except Exception as exc:
        raise SearchError(f'could not open PDF: {exc}') from exc


def ingest(root, db, *, pdf, source_id, subject, title, first, last, rights_confirmed):
    if not rights_confirmed:
        raise SearchError('confirm permission to create a private local index')
    if not SOURCE_ID.fullmatch(source_id) or not SOURCE_ID.fullmatch(subject):
        raise SearchError('source ID and subject must use letters, numbers, dots, hyphens or underscores')
    if not title.strip() or '\n' in title or '\r' in title:
        raise SearchError('title must be a nonempty single line')
    if first < 1 or last < first or last - first + 1 > MAX_PAGES:
        raise SearchError(f'use a valid PDF page range of at most {MAX_PAGES} pages')
    path = Path(pdf).expanduser().resolve()
    if not path.is_file() or path.suffix.lower() != '.pdf':
        raise SearchError('source PDF not found')
    initial_hash = checksum(path)
    reader = pdf_reader(path)
    total = len(reader.pages)
    if last > total:
        raise SearchError(f'PDF has only {total} pages')
    connection = connect(root, db)
    indexed, low_text = [], []
    try:
        with connection:
            existing = connection.execute('SELECT subject, sha256 FROM documents WHERE id=?', (source_id,)).fetchone()
            if existing and existing[0] != subject:
                raise SearchError('source ID already belongs to a different subject')
            if existing and existing[1] != initial_hash:
                connection.execute('DELETE FROM pages WHERE source_id=?', (source_id,))
                connection.execute('DELETE FROM page_status WHERE source_id=?', (source_id,))
            connection.execute('''INSERT INTO documents(id, subject, title, path, sha256, pages_total)
                VALUES(?, ?, ?, ?, ?, ?)
                ON CONFLICT(id) DO UPDATE SET title=excluded.title, path=excluded.path,
                sha256=excluded.sha256, pages_total=excluded.pages_total''',
                               (source_id, subject, title.strip(), str(path), initial_hash, total))
            for page_number in range(first, last + 1):
                try:
                    text = (reader.pages[page_number - 1].extract_text() or '').strip()
                except Exception as exc:
                    raise SearchError(f'extraction failed on PDF page {page_number}: {exc}') from exc
                connection.execute('DELETE FROM pages WHERE source_id=? AND page=?', (source_id, page_number))
                status = 'low_text' if len(text) < MIN_TEXT else 'indexed'
                connection.execute('''INSERT INTO page_status(source_id, page, status, chars) VALUES (?, ?, ?, ?)
                    ON CONFLICT(source_id, page) DO UPDATE SET status=excluded.status, chars=excluded.chars''',
                                   (source_id, page_number, status, len(text)))
                if status == 'low_text':
                    low_text.append(page_number)
                else:
                    connection.execute('INSERT INTO pages(source_id, page, text) VALUES(?, ?, ?)',
                                       (source_id, page_number, text))
                    indexed.append(page_number)
            if checksum(path) != initial_hash:
                raise SearchError('PDF changed during extraction; transaction rolled back')
        return {'sha256': initial_hash, 'pdf_pages': total, 'indexed': indexed, 'low_text': low_text}
    except sqlite3.Error as exc:
        raise SearchError(f'index transaction failed: {exc}') from exc
    finally:
        connection.close()


def existing_db(root, db):
    path = safe_db(root, db)
    if not path.is_file():
        raise SearchError('index does not exist; index permitted PDF pages first')
    return path


def inventory(root, db, subject):
    if not SOURCE_ID.fullmatch(subject):
        raise SearchError('invalid subject')
    existing_db(root, db)
    connection = connect(root, db)
    try:
        rows = connection.execute('SELECT id, title, path, sha256, pages_total FROM documents WHERE subject=? ORDER BY id', (subject,)).fetchall()
        result = []
        for source_id, title, path, digest, total in rows:
            statuses = connection.execute('SELECT page, status FROM page_status WHERE source_id=? ORDER BY page', (source_id,)).fetchall()
            try:
                matches = checksum(path) == digest
            except OSError:
                matches = False
            result.append({'source_id': source_id, 'title': title, 'sha256': digest,
                           'pdf_pages': total, 'indexed': [p for p, s in statuses if s == 'indexed'],
                           'low_text': [p for p, s in statuses if s == 'low_text'],
                           'source_matches_index': matches})
        return result
    finally:
        connection.close()


def search(root, db, subject, query, limit=5):
    if not SOURCE_ID.fullmatch(subject) or not query.strip() or len(query) > 200 or not 1 <= limit <= 20:
        raise SearchError('subject, query or result limit is invalid')
    # Quote the entire input so it is a literal phrase, not executable FTS query syntax.
    literal = '"' + query.strip().replace('"', '""') + '"'
    existing_db(root, db)
    connection = connect(root, db)
    try:
        rows = connection.execute('''SELECT d.id, d.title, d.path, d.sha256, p.page,
            snippet(pages_fts, 0, '', '', ' ... ', 18)
            FROM pages_fts JOIN pages p ON p.rowid=pages_fts.rowid
            JOIN documents d ON d.id=p.source_id
            WHERE pages_fts MATCH ? AND d.subject=? ORDER BY bm25(pages_fts) LIMIT ?''',
                                  (literal, subject, limit)).fetchall()
        checks = {}
        results = []
        for source_id, title, path, digest, page, snippet in rows:
            if path not in checks:
                try:
                    checks[path] = checksum(path)
                except OSError:
                    checks[path] = None
            results.append({'source_id': source_id, 'title': title, 'sha256': digest,
                            'pdf_page': page, 'snippet': ' '.join(snippet.split())[:240],
                            'source_matches_index': checks[path] == digest})
        return results
    except sqlite3.Error as exc:
        raise SearchError(f'search failed: {exc}') from exc
    finally:
        connection.close()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', default='.')
    parser.add_argument('--db', default='scratch/pdf-search/index.sqlite3')
    sub = parser.add_subparsers(dest='command', required=True)
    add = sub.add_parser('index')
    for field in ('pdf', 'source-id', 'subject', 'title'):
        add.add_argument('--' + field, required=True)
    add.add_argument('--first', type=int, required=True)
    add.add_argument('--last', type=int, required=True)
    add.add_argument('--rights-confirmed', action='store_true')
    status = sub.add_parser('status')
    status.add_argument('--subject', required=True)
    find = sub.add_parser('search')
    find.add_argument('--subject', required=True)
    find.add_argument('--query', required=True)
    find.add_argument('--limit', type=int, default=5)
    args = parser.parse_args(argv)
    try:
        if args.command == 'index':
            result = ingest(args.root, args.db, pdf=args.pdf, source_id=args.source_id,
                            subject=args.subject, title=args.title, first=args.first,
                            last=args.last, rights_confirmed=args.rights_confirmed)
            print(f"PDF SHA-256: {result['sha256']}; total PDF pages: {result['pdf_pages']}")
            print('Indexed PDF pages:', ', '.join(map(str, result['indexed'])) or 'none')
            print('Low-text pages needing visual or OCR review:', ', '.join(map(str, result['low_text'])) or 'none')
        elif args.command == 'status':
            for doc in inventory(args.root, args.db, args.subject):
                print(f"{doc['source_id']} | {doc['title']} | SHA-256 {doc['sha256']} | PDF pages {doc['pdf_pages']} | source matches: {doc['source_matches_index']}")
                print('  Indexed pages:', ', '.join(map(str, doc['indexed'])) or 'none')
                print('  Low-text pages:', ', '.join(map(str, doc['low_text'])) or 'none')
            print('Unlisted pages were not indexed. Text extraction quality has not been verified.')
        else:
            results = search(args.root, args.db, args.subject, args.query, args.limit)
            for hit in results:
                state = 'source matches index' if hit['source_matches_index'] else 'STALE OR MISSING SOURCE - do not cite'
                print(f"{hit['source_id']} | {hit['title']} | PDF page {hit['pdf_page']} | SHA-256 {hit['sha256']} | {state}")
                print('  Lead:', hit['snippet'])
            print(f'{len(results)} hit(s). A missing hit is not proof of absence. Open the actual page; PDF page is not necessarily printed page.')
        return 0
    except (SearchError, OSError, ValueError) as exc:
        print('Error: ' + str(exc), file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
