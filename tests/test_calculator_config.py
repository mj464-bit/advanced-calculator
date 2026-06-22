import pytest
from app.exceptions import ConfigurationError

def test_default_history_file(monkeypatch):
    monkeypatch.delenv("HISTORY_FILE", raising=False)
    from importlib import reload
    import app.calculator_config as config_module
    reload(config_module)
    config = config_module.CalculatorConfig()
    assert config.history_file == "data/history.csv"

def test_custom_history_file(monkeypatch):
    monkeypatch.setenv("HISTORY_FILE", "custom/path.csv")
    from importlib import reload
    import app.calculator_config as config_module
    reload(config_module)
    config = config_module.CalculatorConfig()
    assert config.history_file == "custom/path.csv"

def test_default_log_level(monkeypatch):
    monkeypatch.delenv("LOG_LEVEL", raising=False)
    from importlib import reload
    import app.calculator_config as config_module
    reload(config_module)
    config = config_module.CalculatorConfig()
    assert config.log_level == "INFO"

def test_custom_log_level(monkeypatch):
    monkeypatch.setenv("LOG_LEVEL", "DEBUG")
    from importlib import reload
    import app.calculator_config as config_module
    reload(config_module)
    config = config_module.CalculatorConfig()
    assert config.log_level == "DEBUG"

def test_auto_save_true(monkeypatch):
    monkeypatch.setenv("AUTO_SAVE", "true")
    from importlib import reload
    import app.calculator_config as config_module
    reload(config_module)
    config = config_module.CalculatorConfig()
    assert config.auto_save is True

def test_auto_save_false(monkeypatch):
    monkeypatch.setenv("AUTO_SAVE", "false")
    from importlib import reload
    import app.calculator_config as config_module
    reload(config_module)
    config = config_module.CalculatorConfig()
    assert config.auto_save is False

def test_missing_required_key_raises(monkeypatch):
    monkeypatch.delenv("HISTORY_FILE", raising=False)
    from importlib import reload
    import app.calculator_config as config_module
    reload(config_module)
    config = config_module.CalculatorConfig()
    with pytest.raises(ConfigurationError):
        config._get("NONEXISTENT_KEY", required=True)

def test_auto_save_default_false(monkeypatch):
    monkeypatch.delenv("AUTO_SAVE", raising=False)
    from importlib import reload
    import app.calculator_config as config_module
    reload(config_module)
    config = config_module.CalculatorConfig()
    assert config.auto_save is True