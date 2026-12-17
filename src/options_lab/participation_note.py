"""Maturity repayment calculations for Participation Notes."""

import numpy as np
import pandas as pd


def participation_note_payoff(scenario_paths,
                              nominal,
                              protection_barrier,
                              starting_nominal,
                              payout_gain,
                              final_observation
):

    # Sorting and editing the dataframe input
    scenario_paths_sorted = scenario_paths.sort_values(["scenario", "observation_date"]).reset_index(drop=True)
    scenario_paths_sorted["index_close"] = scenario_paths_sorted["index_close"] / 100
    scenario_paths_sorted = scenario_paths_sorted.loc[(scenario_paths_sorted["observation_date"] <= final_observation)]


    rows = []
    for scenario, group in scenario_paths_sorted.groupby("scenario"):

        # European close
        if group["index_close"].iloc[-1] < protection_barrier:
            nominal_calc_eur = nominal * group["index_close"].iloc[-1]
        elif protection_barrier <= group["index_close"].iloc[-1] < starting_nominal:
            nominal_calc_eur = nominal
        elif group["index_close"].iloc[-1] >= starting_nominal:
            nominal_calc_eur = nominal + nominal * (payout_gain * group["index_close"].iloc[-1] - payout_gain)

        # American close
        if (group["index_close"].iloc[-1] < starting_nominal
            and any(group["index_close"] < protection_barrier)):
            nominal_calc_ame = nominal * group["index_close"].iloc[-1]
        elif (protection_barrier <= group["index_close"].iloc[-1] < starting_nominal
            and all(group["index_close"] >= protection_barrier)):
            nominal_calc_ame = nominal
        elif group["index_close"].iloc[-1] >= starting_nominal:
            nominal_calc_ame = nominal + nominal * (payout_gain * group["index_close"].iloc[-1] - payout_gain)

        breach_date = group.loc[(group["index_close"] < protection_barrier), "observation_date"]

        dictionary = {"scenario": scenario,
                    "final_close": group["index_close"].iloc[-1] * 10**2,
                    "first_american_breach": breach_date.min(),
                    "final_repayment_eur": nominal_calc_eur,
                    "final_repayment_ame": nominal_calc_ame,
                    "american_minus_european": nominal_calc_ame - nominal_calc_eur
                    }
        rows.append(dictionary)

    return pd.DataFrame(rows)
