from __future__ import annotations

import os
from collections.abc import Mapping
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    postgres_host: str
    postgres_port: int
    postgres_db: str


def load_settings(env: Mapping[str, str] | None = None) -> Settings:
    values = os.environ if env is None else env
    raw_port = values.get("POSTGRES_PORT", "5432")
    try:
        port = int(raw_port)
    except ValueError as exc:
        raise ValueError(f"POSTGRES_PORT no es entero: {raw_port!r}") from exc
    return Settings(
        postgres_host=values.get("POSTGRES_HOST", "localhost"),
        postgres_port=port,
        postgres_db=values.get("POSTGRES_DB", "de_lab"),
    )
