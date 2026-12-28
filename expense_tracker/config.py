
"""Configuration settings for the Personal Expense Tracker."""

import json
from pathlib import Path


def load_settings():
    """Load local settings or use default values."""
    settings = {
        "database_path": "expenses.db",
        "currency": "EUR",
        "default_export_path": "transactions.csv"
    }

    settings_path = Path(__file__).resolve().parent.parent / "settings.json"

    if settings_path.exists():
        with open(settings_path, "r", encoding="utf-8") as file:
            settings.update(json.load(file))

    return settings


settings = load_settings()

DATABASE_PATH = settings["database_path"]
CURRENCY = settings["currency"]
DEFAULT_EXPORT_PATH = settings["default_export_path"]