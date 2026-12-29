from pathlib import Path

import pandas as pd
import pytest

from options_lab.participation_note import participation_note_payoff
from options_lab.participation_note_v2 import participation_note_payoff as participation_note_payoff_v2


SCENARIO_PATHS = pd.DataFrame({
    "scenario": ["T1", "T1", "T1"],
    "observation_date": pd.to_datetime(["2027-02-15", "2027-03-15", "2027-04-15"]),
    "index_close": [82.0, 70.0, 85.0],
})

NOMINAL = 1000
PROTECTION_BARRIER = 0.7
STARTING_NOMINAL = 1
PAYOUT_GAIN = 1.5
FINAL_OBSERVATION = "2027-04-15"
INPUTS = {
    "nominal": NOMINAL,
    "protection_barrier": PROTECTION_BARRIER,
    "starting_nominal": STARTING_NOMINAL,
    "payout_gain": PAYOUT_GAIN,
    "final_observation": FINAL_OBSERVATION,
}


@pytest.mark.parametrize(
    "calculate",
    [participation_note_payoff, participation_note_payoff_v2],
    ids=["original", "vectorised"],
)
def test_participation_note_payoff_no_american_breach(calculate):
    result = calculate(SCENARIO_PATHS, **INPUTS)

    assert all(result["first_american_breach"].isna())

    assert all(result["final_repayment_ame"] == NOMINAL)
    assert all(result["final_repayment_eur"] == NOMINAL)


def test_vectorised_participation_note_matches_case_and_original():
    data_dir = Path(__file__).resolve().parents[1] / "data" / "07_participation_note_barrier_reconciliation"
    paths = pd.read_csv(data_dir / "scenario_paths.csv", parse_dates=["observation_date"])
    original = participation_note_payoff(paths, **INPUTS)
    vectorised = participation_note_payoff_v2(paths, **INPUTS)

    # B's late close is outside the monitoring window. C touches 70% without breaching it.
    expected = pd.DataFrame({
        "scenario": ["A", "B", "C", "D", "E"],
        "final_close": [75.0, 75.0, 70.0, 69.99, 112.0],
        "first_american_breach": pd.to_datetime(
            ["2027-03-15", None, None, "2027-04-15", "2027-03-15"]
        ),
        "final_repayment_eur": [1000.0, 1000.0, 1000.0, 699.90, 1180.0],
        "final_repayment_ame": [750.0, 1000.0, 1000.0, 699.90, 1180.0],
        "american_minus_european": [-250.0, 0.0, 0.0, 0.0, 0.0],
    })
    pd.testing.assert_frame_equal(vectorised, original, rtol=0, atol=1e-10)
    pd.testing.assert_frame_equal(vectorised, expected, rtol=0, atol=1e-10)


@pytest.mark.parametrize(
    "final_close, european, american",
    [(70.0, 1000, 700), (100.0, 1000, 1000), (110.0, 1150, 1150)],
)
def test_first_of_multiple_breaches_and_recovery(final_close, european, american):
    paths = SCENARIO_PATHS.assign(index_close=[68.0, 62.0, final_close]).iloc[::-1]
    result = participation_note_payoff_v2(paths, **INPUTS)

    assert result.loc[0, "first_american_breach"] == pd.Timestamp("2027-02-15")
    assert result.loc[0, "final_repayment_eur"] == pytest.approx(european)
    assert result.loc[0, "final_repayment_ame"] == pytest.approx(american)
    assert result.loc[0, "american_minus_european"] == pytest.approx(american - european)
