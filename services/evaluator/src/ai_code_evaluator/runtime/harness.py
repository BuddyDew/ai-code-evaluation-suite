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


