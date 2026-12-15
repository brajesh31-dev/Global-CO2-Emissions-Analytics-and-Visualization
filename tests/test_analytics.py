import pandas as pd
import pytest
from src.analytics import YEARS, UNIT, load_data, coverage, trend, rankings, heatmap, changes

@pytest.fixture
def csv(tmp_path):
    rows = []
    for code, region, value in [('AAA', 'Region A', 2.0), ('BBB', 'Region B', 4.0)]:
        row = {'Country Name': code, 'country_code': code, 'Region': region, 'Indicator Name': UNIT}
        row.update({str(y): value for y in YEARS})
        rows.append(row)
    rows[0]['1990'] = None
    rows[1]['1991'] = 0
    path = tmp_path / 'fictional.csv'
    pd.DataFrame(rows).to_csv(path, index=False)
    return path

def test_coverage(csv):
    assert coverage(load_data(csv)) == dict(economies=2, regions=2, observations=60, valid=59, missing=1, no_data_economies=0)

def test_mean(csv):
    assert trend(load_data(csv)).iloc[0]['mean'] == 4

def test_rank(csv):
    assert rankings(load_data(csv), 2019).country_code.tolist() == ['BBB', 'AAA']

def test_region(csv):
    assert rankings(load_data(csv), 2019, 'Region A').country_code.tolist() == ['AAA']

def test_missing_and_zero(csv):
    h = heatmap(load_data(csv))
    assert pd.isna(h.loc['AAA', 1990])
    assert h.loc['BBB', 1991] == 0

def test_changes(csv):
    d = changes(load_data(csv))
    assert pd.isna(d.loc[d.country_code.eq('BBB') & d.year.eq(1992), 'percent_change'].iloc[0])

def test_invalid_year(csv):
    with pytest.raises(ValueError):
        rankings(load_data(csv), 2020)

def test_conflicting_duplicate(csv):
    raw = pd.read_csv(csv)
    raw['2019.1'] = 999
    raw.to_csv(csv, index=False)
    with pytest.raises(ValueError, match='Conflicting'):
        load_data(csv)

def test_negative(csv):
    raw = pd.read_csv(csv)
    raw.loc[1, '1990'] = -1
    raw.to_csv(csv, index=False)
    with pytest.raises(ValueError, match='Invalid emissions'):
        load_data(csv)


def test_preserve_text_identifiers(csv):
    raw = pd.read_csv(csv)
    raw["country_code"] = ["001", "002"]
    raw.to_csv(csv, index=False)
    assert load_data(csv).country_code.drop_duplicates().tolist() == ["001", "002"]


@pytest.mark.parametrize("codes", [["AAA", " AAA "], ["AAA", "   "]])
def test_reject_empty_or_duplicate_normalized_codes(csv, codes):
    raw = pd.read_csv(csv)
    raw["country_code"] = codes
    raw.to_csv(csv, index=False)
    with pytest.raises(ValueError, match="Missing metadata or duplicate country code"):
        load_data(csv)
