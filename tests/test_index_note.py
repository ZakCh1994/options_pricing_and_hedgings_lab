import pandas as pd
import pytest

from options_lab.index_note import index_note_payoff_comparison


OBSERVATION_DATES = pd.to_datetime(["2027-06-15", "2028-06-15", "2029-06-15"])
INDEX_INPUTS = {
    "nominal": 1_000,
    "index_start": 100,
    "protection_barrier_A": 0.90,
    "protection_barrier_B": 0.90,
    "payout_gain_A": 1.5,
    "payout_gain_B": 0,
    "observation_dates": OBSERVATION_DATES,
}


def test_index_note_a_at_and_above_cap():
    scenario_z = pd.DataFrame({
        "scenario": ["Z", "Z", "Z"],
        "observation_date": OBSERVATION_DATES,
        "index_close": [105, 160, 95],
    })

    scenario_z_modified = scenario_z.copy()
    scenario_z_modified.loc[
        scenario_z_modified["observation_date"] == pd.Timestamp("2028-06-15"), "index_close"
    ] = 175

    result_at_cap = index_note_payoff_comparison(scenario_z, **INDEX_INPUTS)
    result_above_cap = index_note_payoff_comparison(scenario_z_modified, **INDEX_INPUTS)

    assert result_at_cap["index_A_repayment"].iloc[0] == pytest.approx(1300)
    assert result_above_cap["index_A_repayment"].iloc[0] == pytest.approx(1300)

    assert result_at_cap["index_A_repayment"].iloc[0] == pytest.approx(result_above_cap["index_A_repayment"].iloc[0])
