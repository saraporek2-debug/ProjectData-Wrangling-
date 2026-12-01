"""Shared helpers for paths, config, and logging."""
from pathlib import Path
import logging
import yaml

ROOT = Path(__file__).resolve().parents[1]

def load_config():
    with (ROOT / "config.yaml").open(encoding="utf-8") as f:
        return yaml.safe_load(f)

def project_path(relative_path):
    return ROOT / relative_path

def get_logger():
    logger = logging.getLogger("nobel_pipeline")
    if not logger.handlers:
        logger.setLevel(logging.INFO)
        log_path = ROOT / "logs" / "pipeline.log"
        log_path.parent.mkdir(parents=True, exist_ok=True)
        handler = logging.FileHandler(log_path, encoding="utf-8")
        handler.setFormatter(logging.Formatter(
            "%(asctime)s UTC | %(levelname)s | %(message)s"
        ))
        logger.addHandler(handler)
    return logger
