"""Person 1: retrieve and flatten Nobel Prize API data."""
import json
from datetime import datetime, timezone
from pathlib import Path
import requests
from .common import ROOT, load_config, get_logger

def fetch_nobel_pages():
    cfg = load_config()
    settings = cfg["sources"]["nobel_api"]
    raw_dir = ROOT / "data/raw/nobel"
    raw_dir.mkdir(parents=True, exist_ok=True)
    logger = get_logger()

    url = settings["base_url"].rstrip("/") + settings["endpoint"]
    params = {"limit": settings["page_size"]}
    page = 1
    saved = []

    while url:
        response = requests.get(url, params=params, timeout=settings["timeout_seconds"])
        response.raise_for_status()
        payload = response.json()

        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        out = raw_dir / f"laureates_page_{page:04d}_{stamp}.json"
        out.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        saved.append(out)
        logger.info("Saved Nobel API page %s to %s", page, out)

        # API pagination metadata may vary; inspect the actual response before relying on this.
        next_url = payload.get("links", {}).get("next")
        if not next_url:
            break
        url, params = next_url, {}
        page += 1

    return saved

def flatten_nobel_pages(page_paths):
    """TODO: create one row per laureate-prize pair; retain raw source identifiers."""
    raise NotImplementedError("Implement Nobel API flattening after inspecting API response schema.")
