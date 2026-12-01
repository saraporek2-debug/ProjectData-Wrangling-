"""Person 3: scrape Wikipedia laureates-by-country table."""
import requests
import pandas as pd
from bs4 import BeautifulSoup
from .common import load_config

def scrape_wikipedia():
    cfg = load_config()
    url = cfg["sources"]["wikipedia"]["url"]
    response = requests.get(url, timeout=cfg["sources"]["wikipedia"]["timeout_seconds"],
                            headers={"User-Agent": "NobelStudentProject/1.0"})
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "lxml")
    # TODO: inspect page tables and select the correct table(s); remove footnote markers.
    tables = pd.read_html(str(soup))
    return tables
