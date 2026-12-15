"""Reproducible descriptive statistics for country-level CO₂ per capita."""
from pathlib import Path
import pandas as pd
import numpy as np

YEARS = tuple(range(1990, 2020))
UNIT = 'CO2 emissions (metric tons per capita)'
KEYS = ['Country Name', 'country_code', 'Region', 'Indicator Name']
RAW = Path(__file__).resolve().parents[1] / 'data/raw/CO2_emission.csv'

def load_data(path=RAW):
    """Validate the expected schema and preserve missing observations."""
    frame = pd.read_csv(path, encoding='utf-8-sig', dtype={column: 'string' for column in KEYS})
    cols = [str(y) for y in YEARS]
    required = KEYS + cols
    if set(frame.columns) - set(required + ['2019.1']) or not set(required).issubset(frame.columns):
        raise ValueError('Unexpected dataset schema')
    if '2019.1' in frame and not frame['2019'].equals(frame['2019.1']):
        raise ValueError('Conflicting duplicate year')
    metadata = frame[KEYS].apply(lambda column: column.str.strip())
    if metadata.isna().any().any() or metadata.eq('').any().any() or metadata.country_code.duplicated().any():
        raise ValueError('Missing metadata or duplicate country code')
    if not metadata['Indicator Name'].eq(UNIT).all():
        raise ValueError('Unexpected indicator or unit')
    frame = frame[required].copy()
    frame[KEYS] = metadata
    frame[cols] = frame[cols].apply(pd.to_numeric, errors='raise')
    if (frame[cols] < 0).any().any() or np.isinf(frame[cols]).any().any():
        raise ValueError('Invalid emissions value')
    long = frame.melt(id_vars=KEYS, value_vars=cols, var_name='year', value_name='co2_per_capita')
    long['year'] = long.year.astype(int)
    return long.sort_values(['country_code','year']).reset_index(drop=True)

def coverage(data):
    valid = int(data.co2_per_capita.notna().sum())
    return {'economies': int(data.country_code.nunique()), 'regions': int(data.Region.nunique()),
            'observations': len(data), 'valid': valid, 'missing': len(data)-valid,
            'no_data_economies': int(data.groupby('country_code').co2_per_capita.count().eq(0).sum())}

def trend(data, regional=False):
    """Unweighted mean among economies with observations, never world total."""
    keys = ['Region','year'] if regional else ['year']
    return data.groupby(keys, as_index=False).co2_per_capita.agg(mean='mean', median='median', observed='count', possible='size')

def rankings(data, year, region=None, limit=20):
    if year not in YEARS or limit < 1:
        raise ValueError('Invalid year or limit')
    rows = data.loc[data.year.eq(year)]
    if region is not None:
        rows = rows.loc[rows.Region.eq(region)]
    return rows.dropna(subset=['co2_per_capita']).sort_values(['co2_per_capita','country_code'],ascending=[False,True]).head(limit)

def heatmap(data):
    return data.pivot(index='country_code', columns='year', values='co2_per_capita')

def changes(data):
    out = data.sort_values(['country_code','year']).copy()
    prev = out.groupby('country_code').co2_per_capita.shift()
    prev_year = out.groupby('country_code').year.shift()
    out['absolute_change'] = (out.co2_per_capita - prev).where(out.year.eq(prev_year+1))
    out['percent_change'] = (100*out.absolute_change/prev).where(prev.gt(0))
    return out
