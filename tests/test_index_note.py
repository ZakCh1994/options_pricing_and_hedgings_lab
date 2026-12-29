from pathlib import Path

import pandas as pd
import pytest

from options_lab.index_note import index_note_payoff_comparison
from options_lab.index_note_v2 import index_note_payoff_comparison as index_note_payoff_comparison_v2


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


@pytest.mark.parametrize(
    "calculate",
    [index_note_payoff_comparison, index_note_payoff_comparison_v2],
    ids=["original", "vectorised"],
)
def test_index_note_a_at_and_above_cap(calculate):
    scenario_z = pd.DataFrame({
        "scenario": ["Z", "Z", "Z"],
        "observation_date": OBSERVATION_DATES,
        "index_close": [105, 160, 95],
    })

    scenario_z_modified = scenario_z.copy()
    scenario_z_modified.loc[
        scenario_z_modified["observation_date"] == pd.Timestamp("2028-06-15"), "index_close"
    ] = 175

    result_at_cap = calculate(scenario_z, **INDEX_INPUTS)
    result_above_cap = calculate(scenario_z_modified, **INDEX_INPUTS)

    assert result_at_cap["index_A_repayment"].iloc[0] == pytest.approx(1300)
    assert result_above_cap["index_A_repayment"].iloc[0] == pytest.approx(1300)

    assert result_at_cap["index_A_repayment"].iloc[0] == pytest.approx(result_above_cap["index_A_repayment"].iloc[0])


def test_vectorised_index_notes_match_case_and_original():
    data_dir = Path(__file__).resolve().parents[1] / "data" / "08_index_guarantee_note_repayment_reconciliation"
    paths = pd.read_csv(data_dir / "scenario_paths.csv", parse_dates=["observation_date"])
    inputs = {
        **INDEX_INPUTS,
        "index_start": 250,
        "protection_barrier_B": 1.0,
        "payout_gain_B": 1.2,
        "observation_dates": ["2027-03-09", "2027-03-16", "2027-03-23"],
    }

    original = index_note_payoff_comparison(paths, **inputs)
    vectorised = index_note_payoff_comparison_v2(paths, **inputs)

    # S2 excludes the unscheduled close. S5 exceeds Note A's cap but Note B continues to participate.
    expected = pd.DataFrame({
        "scenario": ["S1", "S2", "S3", "S4", "S5"],
        "last_scheduled_close": [225, 280, 280, 315, 330],
        "normalised_final_value": [0.84, 0.96, 1.04, 1.20, 1.36],
        "index_A_repayment": [900.0, 960.0, 1060.0, 1300.0, 1300.0],
        "index_B_repayment": [900.0, 900.0, 948.0, 1140.0, 1332.0],
        "difference": [0.0, 60.0, 112.0, 160.0, -32.0],
    })
    pd.testing.assert_frame_equal(vectorised, original, rtol=0, atol=1e-10)
    pd.testing.assert_frame_equal(vectorised, expected, rtol=0, atol=1e-10)


@pytest.mark.parametrize("level, expected_a", [(90, 900), (100, 1000)])
def test_vectorised_index_notes_at_payoff_boundaries(level, expected_a):
    paths = pd.DataFrame({
        "scenario": "boundary",
        "observation_date": OBSERVATION_DATES,
        "index_close": level,
    })
    inputs = {**INDEX_INPUTS, "protection_barrier_B": 1.0, "payout_gain_B": 1.2}
    result = index_note_payoff_comparison_v2(paths, **inputs)

    assert result.loc[0, "index_A_repayment"] == pytest.approx(expected_a)
    assert result.loc[0, "index_B_repayment"] == pytest.approx(900)
