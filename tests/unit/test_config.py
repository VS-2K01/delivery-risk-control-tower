# tests/unit/test_config.py
import pytest

from delivery_risk.config import ConfigError, Settings, load_settings

VALID_ENV = {
    "DR_ENV": "dev",
    "DR_CATALOG": "workspace",
    "DR_SCHEMA_PREFIX": "delivery_risk",
    "DR_VOLUME_PATH": "/Volumes/workspace/delivery_risk_dev_bronze/raw",
}


def test_load_settings_reads_all_values() -> None:
    settings = load_settings(VALID_ENV)

    assert settings == Settings(
        environment="dev",
        catalog="workspace",
        schema_prefix="delivery_risk",
        volume_path="/Volumes/workspace/delivery_risk_dev_bronze/raw",
        log_level="INFO",
    )


def test_env_defaults_to_dev_and_is_case_insensitive() -> None:
    without_env = {k: v for k, v in VALID_ENV.items() if k != "DR_ENV"}
    assert load_settings(without_env).environment == "dev"
    assert load_settings({**VALID_ENV, "DR_ENV": "PROD"}).environment == "prod"


@pytest.mark.parametrize("missing", ["DR_CATALOG", "DR_SCHEMA_PREFIX", "DR_VOLUME_PATH"])
def test_missing_required_variable_fails_fast(missing: str) -> None:
    env = {k: v for k, v in VALID_ENV.items() if k != missing}
    with pytest.raises(ConfigError, match=missing):
        load_settings(env)


def test_blank_required_variable_counts_as_missing() -> None:
    with pytest.raises(ConfigError, match="DR_CATALOG"):
        load_settings({**VALID_ENV, "DR_CATALOG": "   "})


@pytest.mark.parametrize(
    ("key", "bad_value"),
    [
        ("DR_ENV", "staging"),
        ("DR_LOG_LEVEL", "LOUD"),
        ("DR_VOLUME_PATH", "/dbfs/tmp/raw"),
    ],
)
def test_invalid_values_are_rejected(key: str, bad_value: str) -> None:
    with pytest.raises(ConfigError, match=key):
        load_settings({**VALID_ENV, key: bad_value})


def test_schema_name_includes_environment_and_layer() -> None:
    settings = load_settings({**VALID_ENV, "DR_ENV": "prod"})
    assert settings.schema("silver") == "workspace.delivery_risk_prod_silver"


def test_checkpoint_path_is_one_folder_per_stream() -> None:
    settings = load_settings({**VALID_ENV, "DR_VOLUME_PATH": VALID_ENV["DR_VOLUME_PATH"] + "/"})
    assert settings.checkpoint_path("order_events") == (
        "/Volumes/workspace/delivery_risk_dev_bronze/raw/checkpoints/order_events"
    )


@pytest.mark.parametrize("bad_name", ["", "a/b"])
def test_checkpoint_path_rejects_unsafe_names(bad_name: str) -> None:
    settings = load_settings(VALID_ENV)
    with pytest.raises(ConfigError):
        settings.checkpoint_path(bad_name)


def test_settings_are_immutable() -> None:
    settings = load_settings(VALID_ENV)
    with pytest.raises(AttributeError):
        settings.catalog = "other"  # type: ignore[misc]
