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

    # Removing entries that are not in the observation date
    dates_match = scenario_sorted["observation_date"].isin(pd.to_datetime(observation_dates))
    scenario_sorted = scenario_sorted[dates_match]
    # Mean calculation
    scenario_table = (
        scenario_sorted.groupby("scenario")
        .agg(
            last_scheduled_close=("index_close", "last"),
            normalised_final_value=("index_close", "mean"),
        )
        .reset_index()
    )
    scenario_table["normalised_final_value"] = scenario_table["normalised_final_value"] / index_start
    index_mean = scenario_table["normalised_final_value"]

    # Building up masks
    below_protection = index_mean < protection_barrier_A
    in_between = (protection_barrier_A <= index_mean) & (index_mean < 1)
    above_A = index_mean >= 1
    above_B = index_mean >= protection_barrier_B

    # Index A
    clipped_index = index_mean.clip(upper=1.2)
    index_A_payment = (
        protection_value * below_protection +
        nominal * in_between * index_mean +
        nominal * above_A * (1 + payout_gain_A * clipped_index - payout_gain_A)
    )
    scenario_table["index_A_repayment"] = index_A_payment

    # Index B
    index_B_payment = (
        ~above_B * protection_value +
        above_B * (protection_value + nominal * (payout_gain_B * index_mean - payout_gain_B))
    )
    scenario_table["index_B_repayment"] = index_B_payment

    # Difference
    scenario_table["difference"] = scenario_table["index_A_repayment"] - scenario_table["index_B_repayment"]

    return scenario_table
