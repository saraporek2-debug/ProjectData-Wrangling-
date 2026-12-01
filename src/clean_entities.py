"""Person 4: distinguish people/organizations and normalize country names."""
import pandas as pd
from .common import ROOT

def separate_people_and_organizations(df):
    """TODO: use API entity fields/types; do not classify by name heuristics alone."""
    raise NotImplementedError

def apply_country_mapping(df, mapping_path=None):
    mapping_path = mapping_path or ROOT / "data/interim/country_mapping.csv"
    mapping = pd.read_csv(mapping_path)
    # TODO: validate reviewed mappings and apply historical_country -> current_country.
    raise NotImplementedError
