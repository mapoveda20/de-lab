import pytest

from de_lab.config import load_settings


def test_defaults() -> None:
    settings = load_settings({})

    assert settings.postgres_host == "localhost"
    assert settings.postgres_port == 5432
    assert settings.postgres_db == "de_lab"


def test_override_from_mapping() -> None:
    settings = load_settings(
        {
            "POSTGRES_HOST": "db",
            "POSTGRES_PORT": "6543",
            "POSTGRES_DB": "laboratorio",
        }
    )

    assert settings.postgres_host == "db"
    assert settings.postgres_port == 6543
    assert settings.postgres_db == "laboratorio"


def test_invalid_port_raises() -> None:
    with pytest.raises(ValueError, match="POSTGRES_PORT"):
        load_settings({"POSTGRES_PORT": "abc"})


def test_reads_real_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("POSTGRES_PORT", "6544")

    assert load_settings().postgres_port == 6544
