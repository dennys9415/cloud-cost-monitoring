"""Configuration loading utilities."""

import os
import yaml
from typing import Dict, Any

_config = None

def load_config(config_path: str = "config/production.yaml") -> Dict[str, Any]:
    """Load configuration from YAML file."""
    global _config
    
    if _config is not None:
        return _config
    
    try:
        with open(config_path, 'r') as f:
            _config = yaml.safe_load(f)
        
        # Replace environment variables
        _config = _replace_env_vars(_config)
        
        return _config
        
    except FileNotFoundError:
        raise Exception(f"Configuration file not found: {config_path}")
    except yaml.YAMLError as e:
        raise Exception(f"Error parsing configuration file: {e}")

def get_config() -> Dict[str, Any]:
    """Get the loaded configuration."""
    if _config is None:
        return load_config()
    return _config

def _replace_env_vars(config: Dict[str, Any]) -> Dict[str, Any]:
    """Replace environment variable placeholders in configuration."""
    if isinstance(config, dict):
        return {k: _replace_env_vars(v) for k, v in config.items()}
    elif isinstance(config, list):
        return [_replace_env_vars(item) for item in config]
    elif isinstance(config, str) and config.startswith('${') and config.endswith('}'):
        env_var = config[2:-1]
        return os.getenv(env_var, config)
    else:
        return config