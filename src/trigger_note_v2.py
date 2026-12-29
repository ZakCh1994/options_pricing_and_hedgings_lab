"""Cash-flow schedules for worst-of Trigger Notes Version 2."""


import numpy as np
import pandas as pd


def trigger_note_cash_flow_v2(scenario_paths,
                           index_start_dictionary,
                           nominal, premium,
                           payment_dates,
                           premium_barrier,
                           autocall_barrier,
                           protection_barrier
):
    # Improvement 1
    # Sorting and finding index percentage changes
    scenario_paths_sorted = scenario_paths.sort_values(["scenario", "observation_date"]).reset_index(drop=True)
    scenario_paths_copy = scenario_paths_sorted.copy()

    indexes = list(index_start_dictionary.keys())
    initial_prices = pd.Series(index_start_dictionary)

    scenario_paths_copy[indexes] = scenario_paths_sorted[indexes] / initial_prices

    # Improvement 2
    # Computing worst-of-level
    scenario_paths_copy["worst_of_level"] = scenario_paths_copy[indexes].min(axis=1)

    # Improvement 3
    # Constructing maturity date for each scenario
    scenario_paths_copy["maturity_date"] = scenario_paths_copy.groupby("scenario")["observation_date"].transform("max")

    # Improvement 4
    # Constructing boolean masks
    is_maturity = (scenario_paths_copy["observation_date"] == scenario_paths_copy["maturity_date"])
    premium_eligible = (scenario_paths_copy["worst_of_level"] >= premium_barrier)
    autocall_triggered = (scenario_paths_copy["worst_of_level"] >= autocall_barrier) & (~is_maturity)
    below_protection = (scenario_paths_copy["worst_of_level"] < protection_barrier)

    # Improvement 5
    # Active observations
    scenario_paths_copy["autocall_triggered"] = autocall_triggered
    autocall_cummax = scenario_paths_copy.groupby("scenario")["autocall_triggered"].cummax()
    scenario_paths_copy["autocall_cummax"] = autocall_cummax
    note_active = ~scenario_paths_copy.groupby("scenario")["autocall_cummax"].shift(1, fill_value=False)

    # Improvement 6
    # Coupon memory
    scenario_paths_copy["missed_premiums"] = ~premium_eligible
    scenario_paths_copy["premium_eligible"] = premium_eligible
    cumulative_eligible = scenario_paths_copy.groupby("scenario")["premium_eligible"].cumsum()
    scenario_paths_copy["cum_elig"] = cumulative_eligible

    scenario_paths_copy["missed_premiums"] = scenario_paths_copy.groupby(["scenario", "cum_elig"])["missed_premiums"].cumsum()

    # Improvement 7
    # Calculating premium payments
    previous_missed = scenario_paths_copy.groupby("scenario")["missed_premiums"].shift(1, fill_value=0)
    scenario_paths_copy["premium_in_euros"] = premium_eligible * nominal * premium * (1 + previous_missed)

    #print(scenario_paths_copy[["scenario", "premium_eligible", "missed_premiums", "premium_payment"]])

    # Improvment 8
    # Principal repayments
    scenario_paths_copy["below_protection_barrier"] = below_protection
    scenario_paths_copy["principal_in_euros"] = (
        nominal * note_active *
        (autocall_triggered +
        scenario_paths_copy["worst_of_level"] * is_maturity * below_protection +
        is_maturity * ~below_protection)
    )

    #print(scenario_paths_copy[["scenario", "observation_date", "worst_of_level", "below_protection_barrier" , "principal_repayment"]])

    # Improvement 9
    # Event classification
    scenario_paths_copy["event"] = np.select(condlist=[is_maturity, autocall_triggered], choicelist=["maturity", "autocall"], default="continue")

    # Filtering final table
    scenario_paths_copy["total_in_euros"] = scenario_paths_copy["principal_in_euros"] + scenario_paths_copy["premium_in_euros"]

    scenario_paths_copy["cum_count"] = scenario_paths_copy.groupby("scenario")["observation_date"].cumcount()
    payment_dates_series = pd.Series(payment_dates, name="cum_count")
    scenario_paths_copy["payment_date"] = scenario_paths_copy["cum_count"].map(payment_dates_series)

    final_table = scenario_paths_copy[note_active][["scenario", "observation_date", "payment_date", "worst_of_level", "premium_in_euros", "principal_in_euros", "total_in_euros", "event"]].reset_index(drop=True)

    return final_table
