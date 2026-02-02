"""Tests for task list (add, list, delete)."""

import tempfile
from pathlib import Path

import pytest

# Patch DATA_FILE before importing task_list so tests use a temp file
import task_list as tl


def test_load_tasks_empty_when_missing(monkeypatch):
    with tempfile.TemporaryDirectory() as d:
        monkeypatch.setattr(tl, "DATA_FILE", Path(d) / "tasks.json")
        assert tl.load_tasks() == []


def test_save_and_load_tasks(monkeypatch):
    with tempfile.TemporaryDirectory() as d:
        monkeypatch.setattr(tl, "DATA_FILE", Path(d) / "tasks.json")
        tl.save_tasks(["a", "b"])
        assert tl.load_tasks() == ["a", "b"]


def test_add_task(monkeypatch, capsys):
    with tempfile.TemporaryDirectory() as d:
        monkeypatch.setattr(tl, "DATA_FILE", Path(d) / "tasks.json")
        tl.add_task("Buy milk")
        assert tl.load_tasks() == ["Buy milk"]
        out = capsys.readouterr().out
        assert "Added: Buy milk" in out


def test_list_tasks_empty(monkeypatch, capsys):
    with tempfile.TemporaryDirectory() as d:
        monkeypatch.setattr(tl, "DATA_FILE", Path(d) / "tasks.json")
        tl.list_tasks()
        out = capsys.readouterr().out
        assert "No tasks" in out


def test_list_tasks_non_empty(monkeypatch, capsys):
    with tempfile.TemporaryDirectory() as d:
        monkeypatch.setattr(tl, "DATA_FILE", Path(d) / "tasks.json")
        tl.save_tasks(["First", "Second"])
        tl.list_tasks()
        out = capsys.readouterr().out
        assert "1. First" in out and "2. Second" in out


def test_delete_task(monkeypatch, capsys):
    with tempfile.TemporaryDirectory() as d:
        monkeypatch.setattr(tl, "DATA_FILE", Path(d) / "tasks.json")
        tl.save_tasks(["A", "B", "C"])
        tl.delete_task(2)
        assert tl.load_tasks() == ["A", "C"]
        out = capsys.readouterr().out
        assert "Deleted: B" in out


def test_delete_task_invalid_index(monkeypatch, capsys):
    with tempfile.TemporaryDirectory() as d:
        monkeypatch.setattr(tl, "DATA_FILE", Path(d) / "tasks.json")
        tl.save_tasks(["A"])
        tl.delete_task(99)
        assert tl.load_tasks() == ["A"]
        out = capsys.readouterr().out
        assert "Invalid index" in out
