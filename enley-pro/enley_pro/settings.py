# -*- coding: utf-8 -*-
from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path

from pydantic import AliasChoices, Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    # Persistent app data (optional allm_config.json with {"api_key": "..."})
    enley_data_dir: str = Field(
        default_factory=lambda: str(Path.home() / ".enley_pro"),
        validation_alias=AliasChoices("ENLEY_DATA_DIR"),
    )

    allm_url: str = Field(default="http://localhost:3001", validation_alias=AliasChoices("ALLM_URL"))
    allm_api_key: str = Field(
        default="",
        validation_alias=AliasChoices("ALLM_API_KEY", "ALLM_KEY"),
    )

    enley_api_secret: str = Field(default="", validation_alias=AliasChoices("ENLEY_API_SECRET"))

    # Login web opcional: si usuario y contraseña están definidos, la API exige cookie de sesión.
    enley_web_user: str = Field(default="", validation_alias=AliasChoices("ENLEY_WEB_USER"))
    enley_web_pass: str = Field(default="", validation_alias=AliasChoices("ENLEY_WEB_PASS"))
    enley_web_display_name: str = Field(
        default="",
        validation_alias=AliasChoices("ENLEY_WEB_DISPLAY_NAME"),
    )
    enley_session_secret: str = Field(default="", validation_alias=AliasChoices("ENLEY_SESSION_SECRET"))


def effective_allm_api_key(settings: Settings) -> str:
    """Bearer token for AnythingLLM.

    Priority matches the unified hub pattern: ``allm_config.json`` in ``ENLEY_DATA_DIR``,
    then environment variables ``ALLM_API_KEY`` / ``ALLM_KEY``.
    """
    path = Path(settings.enley_data_dir).expanduser() / "allm_config.json"
    if path.is_file():
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            k = (data.get("api_key") or "").strip()
            if k:
                return k
        except Exception:
            pass
    return (settings.allm_api_key or "").strip()


@lru_cache
def get_settings() -> Settings:
    return Settings()
