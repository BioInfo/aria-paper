"""Tests for the reference kernel and the status tool. They read nothing from evidence/."""
import importlib.util
from pathlib import Path

from kernel import Pool, PoolEntry, run_loop
from kernel.self_heal import classify

SPEC = importlib.util.spec_from_file_location(
    "aria_status", Path(__file__).parent.parent / "tools" / "aria-status.py"
)
aria_status = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(aria_status)


def test_loop_archives_each_entry_once(tmp_path):
    pool = Pool(tmp_path / "pool")
    for i in range(2):
        pool.add(PoolEntry(idea_id=f"idea_{i}", title="t", hypothesis="h", score=i))
    run_loop(pool, max_iterations=2)
    assert not list((tmp_path / "pool" / "active").glob("*.yaml"))
    assert len(list((tmp_path / "pool" / "archived").glob("*.yaml"))) == 2


def test_missing_module_is_dependency_drift():
    assert classify("No module named 'torch'") == "dependency_drift"


def test_self_heal_skips_over_later_debug_commits(monkeypatch):
    # git log order, newest first
    log = "c [RUN] exp session-12\nb [DEBUG] second try\na [DEBUG] first try\n"

    class Done:
        stdout = log

    monkeypatch.setattr(aria_status.subprocess, "run", lambda *a, **k: Done)
    assert aria_status.self_heal_rate(Path("."), 3) == (2, 2, 1.0)
