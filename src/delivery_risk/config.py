# src/delivery_risk/config.py
"""Runtime configuration loaded from environment variables.

Every environment-specific value (catalog, schema, Volume path, hosts, tokens)
comes from env vars: locally from a `.env` file, in CI from GitHub Secrets, and
on Databricks from bundle variables or secret scopes. Nothing is hard-coded.
"""

from __future__ import annotations

import os
from collections.abc import Mapping
from dataclasses import dataclass
from typing import Literal

Environment = Literal["dev", "prod"]
_VALID_ENVIRONMENTS: tuple[str, ...] = ("dev", "prod")
_VALID_LOG_LEVELS: tuple[str, ...] = ("DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL")


class ConfigError(ValueError):
    """Raised when a required setting is missing or has an invalid value."""


@dataclass(frozen=True)
class Settings:
    """Typed, immutable project settings.

    Attributes:
        environment: Deployment target, matches the Asset Bundle target name.
        catalog: Unity Catalog catalog holding the medallion schemas.
        schema_prefix: Prefix for schemas; layers become `<prefix>_bronze`, etc.
        volume_path: Unity Catalog Volume path for raw files and checkpoints.
        log_level: Python logging level name.
    """

    environment: Environment
    catalog: str
    schema_prefix: str
    volume_path: str
    log_level: str = "INFO"

    def schema(self, layer: Literal["bronze", "silver", "gold"]) -> str:
        """Return the fully qualified `catalog.schema` for a medallion layer.

        Args:
            layer: One of "bronze", "silver", "gold".

        Returns:
            A string such as `workspace.delivery_risk_dev_bronze`.
        """
        return f"{self.catalog}.{self.schema_prefix}_{self.environment}_{layer}"

    def checkpoint_path(self, stream_name: str) -> str:
        """Return the checkpoint directory for a named streaming query.

        One checkpoint per query is what lets a restarted stream resume exactly
        where it stopped instead of reprocessing or skipping data.

        Args:
            stream_name: Stable, unique name of the streaming query.

        Returns:
            Path under the configured Volume, e.g. `/Volumes/.../checkpoints/order_events`.

        Raises:
            ConfigError: If `stream_name` is empty or contains a path separator.
        """
        if not stream_name or "/" in stream_name:
            raise ConfigError(f"Invalid stream name for checkpoint: {stream_name!r}")
        return f"{self.volume_path.rstrip('/')}/checkpoints/{stream_name}"


def _require(env: Mapping[str, str], key: str) -> str:
    value = env.get(key, "").strip()
    if not value:
        raise ConfigError(f"Required environment variable {key} is not set")
    return value


def load_settings(env: Mapping[str, str] | None = None) -> Settings:
    """Build `Settings` from environment variables, failing fast on bad input.

    Args:
        env: Mapping to read from. Defaults to `os.environ`; tests pass a dict.

    Returns:
        A validated `Settings` instance.

    Raises:
        ConfigError: If a required variable is missing or a value is invalid.
    """
    source = os.environ if env is None else env

    environment = source.get("DR_ENV", "dev").strip().lower()
    if environment not in _VALID_ENVIRONMENTS:
        raise ConfigError(f"DR_ENV must be one of {_VALID_ENVIRONMENTS}, got {environment!r}")

    log_level = source.get("DR_LOG_LEVEL", "INFO").strip().upper()
    if log_level not in _VALID_LOG_LEVELS:
        raise ConfigError(f"DR_LOG_LEVEL must be one of {_VALID_LOG_LEVELS}, got {log_level!r}")

    volume_path = _require(source, "DR_VOLUME_PATH")
    if not volume_path.startswith("/Volumes/"):
        raise ConfigError(f"DR_VOLUME_PATH must start with /Volumes/, got {volume_path!r}")

    return Settings(
        environment=environment,  # type: ignore[arg-type]  # validated above
        catalog=_require(source, "DR_CATALOG"),
        schema_prefix=_require(source, "DR_SCHEMA_PREFIX"),
        volume_path=volume_path,
        log_level=log_level,
    )
