"""Database integrity tests (Spec 16 US-25).

1. WAL concurrency: one long-lived reader (an SSE-style read transaction held
   open) while another thread writes 50 rows to the same SQLite file - neither
   side may ever raise 'database is locked'.
2. Drive-sync guard: the configured DB path is rejected when it sits inside a
   Google Drive sync folder, reusing db_store._assert_not_in_drive_sync
   instead of duplicating the hint logic.
"""

from __future__ import annotations

import os
import sqlite3
import sys
import tempfile
import threading
import unittest
from pathlib import Path

STEP0_DIR = Path(__file__).resolve().parents[1] / 'step0'
if str(STEP0_DIR) not in sys.path:
    sys.path.insert(0, str(STEP0_DIR))

import db_store  # noqa: E402


class TestWalReaderWriterConcurrency(unittest.TestCase):
    """A long read must not block a concurrent writer (SSE reads + job writes)."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.db_path = Path(self._tmp.name) / 'runtime' / 'factory.db'
        self.db_path.parent.mkdir(parents=True)
        conn = sqlite3.connect(str(self.db_path))
        conn.execute('PRAGMA journal_mode=WAL;')
        conn.execute('CREATE TABLE items (id INTEGER PRIMARY KEY AUTOINCREMENT, payload TEXT NOT NULL)')
        conn.commit()
        conn.close()

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_long_reader_and_writer_of_50_rows_never_lock(self) -> None:
        errors = []
        reader_holding = threading.Event()
        writer_done = threading.Event()

        def reader() -> None:
            try:
                conn = sqlite3.connect(str(self.db_path), timeout=30.0)
                conn.execute('PRAGMA journal_mode=WAL;')
                conn.execute('BEGIN')
                first = conn.execute('SELECT COUNT(*) FROM items').fetchone()[0]
                reader_holding.set()
                # Hold the read snapshot open while the writer works (SSE-style).
                if not writer_done.wait(timeout=15):
                    raise AssertionError('writer did not finish within 15s')
                second = conn.execute('SELECT COUNT(*) FROM items').fetchone()[0]
                conn.commit()
                conn.close()
                # WAL snapshot isolation: the reader keeps seeing its own snapshot.
                if first != 0 or second != 0:
                    errors.append(f'unexpected reader counts first={first} second={second}')
            except Exception as exc:  # noqa: BLE001 - collected for the assertion below
                errors.append(f'reader: {exc!r}')

        def writer() -> None:
            try:
                if not reader_holding.wait(timeout=15):
                    raise AssertionError('reader never started')
                conn = sqlite3.connect(str(self.db_path), timeout=30.0)
                conn.execute('PRAGMA journal_mode=WAL;')
                for i in range(50):
                    conn.execute('INSERT INTO items (payload) VALUES (?)', (f'row-{i}',))
                    conn.commit()
                conn.close()
            except Exception as exc:  # noqa: BLE001 - collected for the assertion below
                errors.append(f'writer: {exc!r}')
            finally:
                writer_done.set()

        threads = [threading.Thread(target=reader), threading.Thread(target=writer)]
        for t in threads:
            t.start()
        for t in threads:
            t.join(timeout=30)
        for t in threads:
            self.assertFalse(t.is_alive(), 'thread did not finish within 30s')

        locked = [e for e in errors if 'database is locked' in e.lower()]
        self.assertEqual(locked, [], f'database is locked under WAL reader+writer: {locked}')
        self.assertEqual(errors, [], f'unexpected errors during WAL concurrency: {errors}')

        conn = sqlite3.connect(str(self.db_path))
        count = conn.execute('SELECT COUNT(*) FROM items').fetchone()[0]
        conn.close()
        self.assertEqual(count, 50)


class TestDriveSyncPathRejected(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self._prev_override = os.environ.pop('FACTORY_ALLOW_DRIVE_SYNC', None)
        self.drive_path = (
            Path(self._tmp.name) / 'Google Drive' / 'My Drive' / 'learning-studio' / 'runtime' / 'factory.db'
        )
        self.drive_path.parent.mkdir(parents=True)

    def tearDown(self) -> None:
        if self._prev_override is None:
            os.environ.pop('FACTORY_ALLOW_DRIVE_SYNC', None)
        else:
            os.environ['FACTORY_ALLOW_DRIVE_SYNC'] = self._prev_override
        self._tmp.cleanup()

    def test_drive_path_is_rejected_by_guard(self) -> None:
        with self.assertRaises(RuntimeError) as ctx:
            db_store._assert_not_in_drive_sync(self.drive_path)
        self.assertIn('cloud sync folder', str(ctx.exception))

    def test_store_construction_rejects_drive_path(self) -> None:
        with self.assertRaises(RuntimeError):
            db_store.FactoryDBStore(
                repo_root=Path(self._tmp.name),
                sqlite_path=self.drive_path,
                postgres_url='',
            )

    def test_local_path_is_allowed(self) -> None:
        db_store._assert_not_in_drive_sync(Path(self._tmp.name) / 'runtime' / 'factory.db')

    def test_override_allows_drive_path(self) -> None:
        os.environ['FACTORY_ALLOW_DRIVE_SYNC'] = '1'
        db_store._assert_not_in_drive_sync(self.drive_path)  # must not raise


if __name__ == '__main__':
    unittest.main()
