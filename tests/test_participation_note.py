import pandas as pd

from options_lab.participation_note import participation_note_payoff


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

def test_participation_note_payoff_no_american_breach():

    result = participation_note_payoff(SCENARIO_PATHS,
                                       NOMINAL,
                                       PROTECTION_BARRIER,
                                       STARTING_NOMINAL,
                                       PAYOUT_GAIN,
                                       FINAL_OBSERVATION)

    assert all(result["first_american_breach"].isna())

    assert all(result["final_repayment_ame"] == NOMINAL)
    assert all(result["final_repayment_eur"] == NOMINAL)
