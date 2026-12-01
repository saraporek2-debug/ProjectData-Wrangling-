"""Person 2: load and reshape World Bank population data."""
import pandas as pd
from .common import ROOT, load_config

def load_population():
    cfg = load_config()
    source = ROOT / cfg["sources"]["world_bank"]["input_file"]
    skiprows = cfg["sources"]["world_bank"]["skiprows"]
    # World Bank bulk CSVs often have metadata before the header.
    wide = pd.read_csv(source, skiprows=skiprows)
    return wide

def reshape_population(wide):
    """TODO: identify country columns and year columns, then melt to country/year/population."""
    raise NotImplementedError("Implement and test the World Bank wide-to-long reshape.")
