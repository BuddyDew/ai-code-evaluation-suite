"""Execute one submission inside the disposable container.

This module intentionally depends only on the Python standard library because it
is copied into the small runner image for every evaluation.
"""

from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import math
import sys
import time
from collections.abc import Callable
from pathlib import Path
from types import ModuleType
from typing import Any

OUTPUT_LIMIT = 16_000


def _load_module(path: Path) -> ModuleType:
    spec = importlib.util.spec_from_file_location("submission", path)
    if spec is None or spec.loader is None:
        raise ImportError("The submission module could not be loaded.")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _same(actual: Any, expected: Any) -> bool:
    if isinstance(actual, float) and isinstance(expected, (int, float)):
        return math.isclose(actual, float(expected), rel_tol=1e-9, abs_tol=1e-9)
    return actual == expected


def _direct(function: Callable[..., Any], case: dict[str, Any]) -> tuple[bool, str | None]:
    details = case["input"]
    expected_exception = case.get("expected_exception")
    try:
        actual = function(*details.get("args", []), **details.get("kwargs", {}))
    except Exception as exc:
        if expected_exception == type(exc).__name__:
            return True, None
        return False, f"Raised {type(exc).__name__}: {str(exc)[:240]}"

    if expected_exception:
        return False, f"Expected {expected_exception}, but no exception was raised."
    if _same(actual, case.get("expected")):
        return True, None
    return False, f"Expected {case.get('expected')!r}, received {actual!r}."


def _retry(function: Callable[..., Any], case: dict[str, Any]) -> tuple[bool, str | None]:
    details = case["input"]
    calls = 0
    delays: list[float] = []

    def operation() -> Any:
        nonlocal calls
        calls += 1
        if calls <= details["failures_before_success"]:
            raise ValueError("temporary failure")
        return details.get("result")

    def sleeper(delay: float) -> None:
        delays.append(delay)

    expected_exception = case.get("expected_exception")
    try:
        actual = function(
            operation,
            max_attempts=details["max_attempts"],
            base_delay=details["base_delay"],
            max_delay=details["max_delay"],
            sleep=sleeper,
        )
    except Exception as exc:
        if expected_exception != type(exc).__name__:
            return False, f"Raised {type(exc).__name__}: {str(exc)[:240]}"
        actual = None
    else:
        if expected_exception:
            return False, f"Expected {expected_exception}, but no exception was raised."

    if calls != details["expected_calls"]:
        return False, f"Expected {details['expected_calls']} calls, observed {calls}."
    if delays != details["expected_delays"]:
        return False, f"Expected delays {details['expected_delays']!r}, received {delays!r}."
    if not expected_exception and not _same(actual, case.get("expected")):
        return False, f"Expected {case.get('expected')!r}, received {actual!r}."
    return True, None


def _pagination(function: Callable[..., Any], case: dict[str, Any]) -> tuple[bool, str | None]:
    details = case["input"]
    requested: list[str | None] = []
    pages = details["pages"]

    def fetch_page(cursor: str | None) -> dict[str, Any]:
        requested.append(cursor)
        key = "__start__" if cursor is None else cursor
        if key not in pages:
            raise LookupError(f"Unexpected cursor: {cursor}")
        return pages[key]

    expected_exception = case.get("expected_exception")
    try:
        actual = function(
            fetch_page,
            start_cursor=details.get("start_cursor"),
            max_pages=details.get("max_pages", 100),
        )
    except Exception as exc:
        if expected_exception != type(exc).__name__:
            return False, f"Raised {type(exc).__name__}: {str(exc)[:240]}"
        actual = None
    else:
        if expected_exception:
            return False, f"Expected {expected_exception}, but no exception was raised."

    if requested != details["expected_cursors"]:
        return (
            False,
            f"Expected cursor requests {details['expected_cursors']!r}, got {requested!r}.",
        )
    if not expected_exception and not _same(actual, case.get("expected")):
        return False, f"Expected {case.get('expected')!r}, received {actual!r}."
    return True, None

