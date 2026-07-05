from __future__ import annotations

import os
from pathlib import Path
from typing import Any, Iterable, Optional


class MissingEnvVarError(ValueError):
    def __init__(self, name: str, message: Optional[str] = None) -> None:
        self.name = name
        self.message = message or f"Environment variable '{name}' is not set."
        super().__init__(self.message)


class Env:
    def __init__(self, dotenv_path: str | os.PathLike[str] | None = None) -> None:
        self.dotenv_path = Path(dotenv_path) if dotenv_path is not None else Path(".env")
        self._load_dotenv()

    def _load_dotenv(self) -> None:
        if not self.dotenv_path.exists():
            return

        for raw_line in self.dotenv_path.read_text(encoding="utf-8").splitlines():
            line = raw_line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue

            key, value = line.split("=", 1)
            key = key.strip()
            value = value.strip().strip('"').strip("'")

            os.environ.setdefault(key, value)

    def get(self, name: str, default: Any = None) -> Any:
        return os.environ.get(name, default)

    def require(self, name: str) -> str:
        value = self.get(name)
        if value is None or value == "":
            raise MissingEnvVarError(name)
        return str(value)

    def bool(self, name: str, default: Optional[bool] = None) -> bool:
        value = self.get(name)
        if value is None or value == "":
            if default is not None:
                return default
            raise MissingEnvVarError(name)

        normalized = str(value).strip().lower()
        if normalized in {"1", "true", "yes", "y", "on"}:
            return True
        if normalized in {"0", "false", "no", "n", "off"}:
            return False
        raise ValueError(f"Invalid boolean value for '{name}': {value}")

    def int(self, name: str, default: Optional[int] = None) -> int:
        value = self.get(name)
        if value is None or value == "":
            if default is not None:
                return default
            raise MissingEnvVarError(name)

        try:
            return int(value)
        except (TypeError, ValueError) as exc:
            raise ValueError(f"Invalid integer value for '{name}': {value}") from exc

    def list(self, name: str, default: Optional[Iterable[str]] = None) -> list[str]:
        value = self.get(name)
        if value is None or value == "":
            if default is not None:
                return list(default)
            raise MissingEnvVarError(name)

        return [item.strip() for item in str(value).split(",") if item.strip()]
