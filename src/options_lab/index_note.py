import numpy as np
import pandas as pd


def index_note_payoff_comparison(scenario_paths,
                                 nominal,
                                 index_start,
                                 protection_barrier_A,
                                 protection_barrier_B,
                                 payout_gain_A,
                                 payout_gain_B,
                                 observation_dates
):
    scenario_sorted = scenario_paths.sort_values(["scenario", "observation_date"])

    protection_value = nominal * 0.9
    pd.to_datetime(observation_dates)

    # Removing entries that are not in the observation date
    mask = scenario_sorted["observation_date"].isin(pd.to_datetime(observation_dates))
    scenario_sorted = scenario_sorted[mask]

    # Calculating payouts for all the possible scenarios
    rows = []
    for scenario, group in scenario_sorted.groupby("scenario"):

        # Picking up the index of the last observation date
        index_last_close = group.set_index("observation_date").loc[group["observation_date"].max()].reset_index(drop=True).iloc[1]


        final_index_change = group["index_close"].mean() / index_start

        # Computing payout for index A
        if final_index_change < protection_barrier_A:
            nominal_A_calc = protection_value
        elif protection_barrier_A <= final_index_change <= 1:
            nominal_A_calc = nominal * final_index_change
        elif 1.2 > final_index_change >= 1:
            nominal_A_calc = nominal  + nominal * (payout_gain_A * final_index_change - payout_gain_A)
        elif final_index_change >= 1.2:
            nominal_A_calc = nominal  + nominal * (payout_gain_A * 1.2 - payout_gain_A)

        # Computing payout for index B
        if final_index_change < protection_barrier_B:
            nominal_B_calc = protection_value
        elif final_index_change >= protection_barrier_B:
            nominal_B_calc = protection_value  + nominal * (payout_gain_B * final_index_change - payout_gain_B)

        # Building up a dictionary with all the calculated values
        dictionary = {"scenario": scenario,
                    "last_scheduled_close": index_last_close,
                    "nomralised_final_value": final_index_change,
                    "index_A_repayment": nominal_A_calc,
                    "index_B_repayment": nominal_B_calc,
                    "difference": nominal_A_calc - nominal_B_calc}

        rows.append(dictionary)
    return pd.DataFrame(rows)
