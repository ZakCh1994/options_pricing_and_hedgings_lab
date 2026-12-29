import pandas as pd

from options_lab.trigger_note import trigger_note_cash_flow
from trigger_note_v2 import trigger_note_cash_flow_v2


SCENARIO_PATHS = pd.DataFrame({
    "scenario": ["T1", "T1", "T1", "T1"],
    "observation_date": ["2027-06-15", "2028-06-15", "2029-06-15", "2030-06-17"],
    "index_a_close": [160, 216, 190, 120],
    "index_b_close": [1050, 1100, 1040, 900],
})

INITIAL_INDEX_VALUE = {"index_a_close": 200, "index_b_close": 1000}
PAYMENT_DATES = ["2027-06-17", "2028-06-19", "2029-06-19", "2030-06-19"]
NOMINAL = 2000
PREMIUM_RATE = 0.07
PREMIUM_BARRIER = 0.80
AUTOCALL_BARRIER = 1.05
PROTECTION_BARRIER = 0.65


def test_premium_paid_at_barrier():
    result =    (trigger_note_cash_flow(SCENARIO_PATHS,
                                        INITIAL_INDEX_VALUE,
                                        NOMINAL, PREMIUM_RATE,
                                        PAYMENT_DATES,
                                        PREMIUM_BARRIER,
                                        AUTOCALL_BARRIER,
                                        PROTECTION_BARRIER
))

    assert result.loc[0, "premium_in_euros"] == NOMINAL * PREMIUM_RATE


def test_close_after_autocall_does_not_change_cash_flows():
    result_1 =    (trigger_note_cash_flow(SCENARIO_PATHS,
                                        INITIAL_INDEX_VALUE,
                                        NOMINAL, PREMIUM_RATE,
                                        PAYMENT_DATES,
                                        PREMIUM_BARRIER,
                                        AUTOCALL_BARRIER,
                                        PROTECTION_BARRIER
))

    SCENARIO_PATHS_copy = pd.DataFrame({
    "scenario": ["T1", "T1", "T1", "T1"],
    "observation_date": ["2027-06-15", "2028-06-15", "2029-06-15", "2030-06-17"],
    "index_a_close": [160, 216, 190, 999],
    "index_b_close": [1050, 1100, 1040, 900],
})

    result_2 =    (trigger_note_cash_flow(SCENARIO_PATHS_copy,
                                        INITIAL_INDEX_VALUE,
                                        NOMINAL, PREMIUM_RATE,
                                        PAYMENT_DATES,
                                        PREMIUM_BARRIER,
                                        AUTOCALL_BARRIER,
                                        PROTECTION_BARRIER
))

    pd.testing.assert_frame_equal(result_1, result_2)
    assert result_1["event"].iloc[-1] == "autocall"


def test_vectorised_cash_flows_match_original_across_scenarios():
    # T1 autocalls. T2 misses two premiums, recovers at 80% and matures at 60%.
    maturity_path = SCENARIO_PATHS.assign(
        scenario="T2",
        index_a_close=[150, 210, 160, 120],
        index_b_close=[1000, 750, 1000, 1000],
    )
    paths = pd.concat([SCENARIO_PATHS, maturity_path], ignore_index=True)
    paths = paths.sample(frac=1, random_state=42)
    inputs = dict(
        scenario_paths=paths,
        index_start_dictionary=INITIAL_INDEX_VALUE,
        nominal=NOMINAL,
        premium=PREMIUM_RATE,
        payment_dates=PAYMENT_DATES,
        premium_barrier=PREMIUM_BARRIER,
        autocall_barrier=AUTOCALL_BARRIER,
        protection_barrier=PROTECTION_BARRIER,
    )

    original = trigger_note_cash_flow(**inputs)
    vectorised = trigger_note_cash_flow_v2(**inputs)

    pd.testing.assert_frame_equal(vectorised, original, check_exact=True)
    assert vectorised["total_in_euros"].tolist() == [140, 2140, 0, 0, 420, 1200]
