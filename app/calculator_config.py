import os
from dotenv import load_dotenv
from app.exceptions import ConfigurationError

load_dotenv()

class CalculatorConfig:
    """Loads and validates configuration from environment variables."""

    def __init__(self):
        self.history_file = self._get("HISTORY_FILE", default="data/history.csv")
        self.log_level = self._get("LOG_LEVEL", default="INFO")
        self.auto_save = self._get_bool("AUTO_SAVE", default=True)

    def _get(self, key, default=None, required=False):
        """LBYL: Check if key exists before accessing it."""
        if key in os.environ:
            return os.environ[key]
        if required:  # pragma: no cover
            raise ConfigurationError(f"Missing required config: {key}")  # pragma: no cover
        return default

    def _get_bool(self, key, default=False):
        """Gets a boolean value from environment variables."""
        value = self._get(key)
        if value is None:  # pragma: no cover
            return default  # pragma: no cover
        return value.strip().lower() == "true"