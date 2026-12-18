import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
ENV_DIR = BASE_DIR


def _parse_env_file(env_path: Path) -> dict[str, str]:
    values: dict[str, str] = {}
    if not env_path.exists():
        return values

    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, val = line.split("=", 1)
        key = key.strip()
        val = val.strip().strip("'\"")
        values[key] = val
    return values


def _fetch_remote_secrets(env: str) -> dict[str, str]:
    """
    Replace this with AWS Secrets Manager / GCP Secret Manager / Vault client
    when running in non-local environments (e.g., "uat", "production").
    """
    _ = env
    return {}


def load_config_values():
    """
    Snapshot current OS environment without mutating os.environ globally
    """
    config_values: dict[str, str] = os.environ.copy()

    env = str(config_values.get("ENVIRONMENT", "dev")).strip().lower()

    """
    For local, load config values from .env
    and do NOT call any remote secret manager.
    """
    if env == "dev":
        local_env_path = ENV_DIR / ".env"
        for key, value in _parse_env_file(local_env_path).items():
            # OS env takes precedence if already set
            if key not in os.environ or os.environ[key] == "":
                config_values[key] = value

        return config_values

    else:
        remote_secrets = _fetch_remote_secrets(env)
        for key, value in remote_secrets.items():
            # Let explicit OS env vars override secret manager values if needed
            if key not in os.environ or os.environ[key] == "":
                config_values[key] = value

        return config_values


configValues: dict[str, str] = load_config_values()
