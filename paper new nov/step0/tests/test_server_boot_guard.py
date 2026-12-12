"""Tests for server boot guard: Drive-sync fail-fast and FACTORY_ALLOW_DRIVE_SYNC override."""
from __future__ import annotations

import os
import sys
import tempfile
from pathlib import Path

import pytest

# step0 on sys.path so db_store / server import without packaging the tree.
STEP0_DIR = Path(__file__).resolve().parents[1]
if str(STEP0_DIR) not in sys.path:
    sys.path.insert(0, str(STEP0_DIR))

from db_store import FactoryDBStore, _assert_not_in_drive_sync  # noqa: E402


def test_drive_sync_boot_refused(tmp_path, monkeypatch):
    """FactoryDBStore construction refuses a SQLite path inside a Google Drive folder."""
    monkeypatch.delenv('NEON_DATABASE_URL', raising=False)
    monkeypatch.delenv('DATABASE_URL', raising=False)
    monkeypatch.delenv('FACTORY_ALLOW_DRIVE_SYNC', raising=False)

    risky = tmp_path / 'Google Drive' / 'My Drive' / 'factory.db'
    risky.parent.mkdir(parents=True)

    with pytest.raises(RuntimeError) as exc:
        FactoryDBStore(repo_root=tmp_path, sqlite_path=risky)

    assert 'cloud sync' in str(exc.value).lower()
    assert 'google drive' in str(exc.value).lower() or 'drive' in str(exc.value).lower()


def test_drive_sync_override_allows_boot(tmp_path, monkeypatch):
    """FACTORY_ALLOW_DRIVE_SYNC=1 permits construction even inside a sync folder."""
    monkeypatch.delenv('NEON_DATABASE_URL', raising=False)
    monkeypatch.delenv('DATABASE_URL', raising=False)
    monkeypatch.setenv('FACTORY_ALLOW_DRIVE_SYNC', '1')

    risky = tmp_path / 'Google Drive' / 'My Drive' / 'factory.db'
    risky.parent.mkdir(parents=True)

    store = FactoryDBStore(repo_root=tmp_path, sqlite_path=risky)
    assert store.backend == 'sqlite'
    assert store.sqlite_path == risky.resolve()


def test_onedrive_sync_also_refused(tmp_path, monkeypatch):
    """OneDrive sync folders are also detected and refused."""
    monkeypatch.delenv('NEON_DATABASE_URL', raising=False)
    monkeypatch.delenv('DATABASE_URL', raising=False)
    monkeypatch.delenv('FACTORY_ALLOW_DRIVE_SYNC', raising=False)

    risky = tmp_path / 'OneDrive' / 'Documents' / 'factory.db'
    risky.parent.mkdir(parents=True)

    with pytest.raises(RuntimeError) as exc:
        FactoryDBStore(repo_root=tmp_path, sqlite_path=risky)

    assert 'cloud sync' in str(exc.value).lower()


def test_assert_not_in_drive_sync_direct_call(tmp_path, monkeypatch):
    """The standalone _assert_not_in_drive_sync helper raises on sync paths."""
    monkeypatch.delenv('FACTORY_ALLOW_DRIVE_SYNC', raising=False)

    risky = tmp_path / 'gdrive' / 'factory.db'
    risky.parent.mkdir(parents=True)

    with pytest.raises(RuntimeError) as exc:
        _assert_not_in_drive_sync(risky)

    assert 'cloud sync' in str(exc.value).lower()

    # Override allows it
    monkeypatch.setenv('FACTORY_ALLOW_DRIVE_SYNC', 'true')
    _assert_not_in_drive_sync(risky)  # Should not raise


def test_postgres_backend_skips_drive_check(tmp_path, monkeypatch):
    """Postgres backend never calls the drive-sync check (no sqlite_path)."""
    monkeypatch.delenv('FACTORY_ALLOW_DRIVE_SYNC', raising=False)
    monkeypatch.setenv('DATABASE_URL', 'postgresql://user:pass@localhost/db')

    # Even with a risky-looking path, postgres backend should not raise.
    # ensure_schema is stubbed so no real Postgres connection is attempted;
    # this test is only about the drive-sync guard in __init__.
    from unittest.mock import patch
    with patch.object(FactoryDBStore, 'ensure_schema', lambda self: None):
        store = FactoryDBStore(repo_root=tmp_path, sqlite_path=tmp_path / 'Google Drive' / 'factory.db')
    assert store.backend == 'postgres'
    assert store.sqlite_path is None
