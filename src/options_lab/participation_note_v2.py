"""Maturity repayment calculations for Participation Notes."""

import pandas as pd


def participation_note_payoff(scenario_paths,
                              nominal,
                              protection_barrier,
                              starting_nominal,
                              payout_gain,
                              final_observation
):
    # Sorting and filtering dataframe
    scenario_paths_sorted = scenario_paths.sort_values(["scenario", "observation_date"]).reset_index(drop=True)
    scenario_paths_sorted["index_close"] = scenario_paths_sorted["index_close"] / 100
    scenario_paths_sorted = scenario_paths_sorted.loc[(scenario_paths_sorted["observation_date"] <= final_observation)]
    scenario_paths_sorted["american_check"] = (scenario_paths_sorted["index_close"] < protection_barrier)

    # Boolean masks
    index_last = scenario_paths_sorted.groupby("scenario")["index_close"].agg("last")
    above = (index_last >= starting_nominal)
    below = (index_last < starting_nominal)
    european_protection = (index_last >= protection_barrier)
    american_protection = (~scenario_paths_sorted.groupby("scenario")["american_check"].any())

    # European repayment
    final_repayment_eur = (
        nominal * european_protection * below +
        nominal * index_last * ~european_protection * below +
        nominal * above * (1 + payout_gain * index_last - payout_gain)
    )

    # American repayment
    final_repayment_ame = (
        nominal * american_protection * below +
        nominal * index_last * ~american_protection * below +
        nominal * above * (1 + payout_gain * index_last - payout_gain)
    )
    date_american_breach = scenario_paths_sorted.loc[scenario_paths_sorted["american_check"], "observation_date"]
    scenario_paths_sorted["first_american_breach"] = date_american_breach
    earliest_date_breach = scenario_paths_sorted.groupby("scenario")["first_american_breach"].agg("min")

    scenario_paths_final = pd.DataFrame({
        "final_close": index_last * 100,
        "first_american_breach": earliest_date_breach,
        "final_repayment_eur": final_repayment_eur,
        "final_repayment_ame": final_repayment_ame,
        "american_minus_european": final_repayment_ame - final_repayment_eur
    }).reset_index()

    return scenario_paths_final
