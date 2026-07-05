import os
from pathlib import Path

import pytest

from smartenv import Env, MissingEnvVarError


@pytest.fixture
def dotenv_file(tmp_path: Path) -> Path:
    env_path = tmp_path / ".env"
    env_path.write_text(
        "DATABASE_URL=postgres://user:pass@localhost:5432/db\n"
        "DEBUG=true\n"
        "PORT=8000\n"
        "ALLOWED_HOSTS=api,web\n",
        encoding="utf-8",
    )
    return env_path


def test_env_loads_dotenv_and_casts_values(dotenv_file: Path) -> None:
    env = Env(dotenv_file)

    assert env.require("DATABASE_URL") == "postgres://user:pass@localhost:5432/db"
    assert env.bool("DEBUG") is True
    assert env.int("PORT") == 8000
    assert env.list("ALLOWED_HOSTS") == ["api", "web"]


def test_env_uses_existing_environment_before_dotenv(monkeypatch: pytest.MonkeyPatch, dotenv_file: Path) -> None:
    monkeypatch.setenv("DEBUG", "false")

    env = Env(dotenv_file)

    assert env.bool("DEBUG") is False


def test_env_returns_default_when_missing(dotenv_file: Path) -> None:
    env = Env(dotenv_file)

    assert env.int("MISSING_PORT", default=3000) == 3000
    assert env.bool("MISSING_DEBUG", default=True) is True
    assert env.list("MISSING_HOSTS", default=["default"]) == ["default"]


def test_require_raises_helpful_error_for_missing_variables(dotenv_file: Path) -> None:
    env = Env(dotenv_file)

    with pytest.raises(MissingEnvVarError) as excinfo:
        env.require("MISSING_VAR")

    message = str(excinfo.value)
    assert "MISSING_VAR" in message
    assert "not set" in message.lower()
