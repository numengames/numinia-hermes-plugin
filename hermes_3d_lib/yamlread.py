# SPDX-FileCopyrightText: 2026 Numen Games S.L.
# SPDX-License-Identifier: MIT

"""Reading YAML through Hermes core, so the plugin declares no YAML dependency of its own.

Hermes core ships ``hermes_yaml`` (``safe_load`` and ``YAMLError``); every YAML read of the plugin goes
through it. A Hermes that predates that module falls back to PyYAML when it happens to be installed.
The plugin never writes ``config.yaml``: Hermes' own ``hermes config set`` does.
"""

from __future__ import annotations

from typing import Any

try:
    from hermes_yaml import YAMLError
    from hermes_yaml import safe_load as _safe_load
except ImportError:  # pragma: no cover - a Hermes older than hermes_yaml
    from yaml import YAMLError
    from yaml import safe_load as _safe_load

YAML_ERRORS: tuple[type[BaseException], ...] = (YAMLError,)


def safe_load(text: str | bytes) -> Any:
    """Parse one YAML document with Hermes' own reader."""
    return _safe_load(text)


__all__ = ["YAML_ERRORS", "YAMLError", "safe_load"]
