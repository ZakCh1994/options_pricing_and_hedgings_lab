"""Cash-flow schedules for worst-of Trigger Notes."""

import numpy as np
import pandas as pd


def trigger_note_cash_flow(scenario_paths,
                           index_start_dictionary,
                           nominal, premium,
                           payment_dates,
                           premium_barrier,
                           autocall_barrier,
                           protection_barrier
):

    event = ["continue", "autocall", "maturity"]
    indexes = list(index_start_dictionary.keys())

    # Sorting and finding index percentage changes
    scenario_paths_sorted = scenario_paths.sort_values(["scenario", "observation_date"]).reset_index(drop=True)
    scenario_paths_copy = scenario_paths_sorted.copy()
    for index in scenario_paths_sorted[indexes]:
        scenario_paths_copy[index] = scenario_paths_sorted[index] / index_start_dictionary[index]

    scenario_paths_new = scenario_paths_copy

    # Main calculation of data
    rows = []
    for scenario, group in scenario_paths_new.groupby("scenario"):

        # Creation of empty lists & dictionaries used in calculation
        maturity_date = group["observation_date"].iloc[-1]
        missed_premiums = {"count": 0}
        redemption_dates = []

        # Populating redemption date list
        for i in range(len(group) - 1):
                date = group["observation_date"].iloc[i]
                redemption_dates.append(date)

        # Calculating premium and nominal values based on specified barrier levels
        for i in range(len(group)):

                worst_of_level = np.min(group[indexes].reset_index(drop=True).loc[i])

                if worst_of_level >= premium_barrier:
                    premium_calc = nominal * premium * (1 + missed_premiums["count"])
                else:
                    premium_calc = 0

                if worst_of_level < premium_barrier:
                    missed_premiums["count"] = missed_premiums.get("count", 0) + 1

                if (group["observation_date"].iloc[i] in redemption_dates
                    and worst_of_level >= autocall_barrier):
                    principal_calc = nominal
                elif (group["observation_date"].iloc[i] == maturity_date
                    and worst_of_level >= protection_barrier):
                    principal_calc = nominal
                elif (group["observation_date"].iloc[i] == maturity_date
                    and worst_of_level < protection_barrier):
                    principal_calc = nominal * worst_of_level
                else:
                    principal_calc = 0

                dictionary = {  "scenario": scenario,
                                "observation_date": group["observation_date"].iloc[i],
                                "payment_date": payment_dates[i],
                                "worst_of_level": worst_of_level,
                                "premium_in_euros": premium_calc,
                                "principal_in_euros": principal_calc,
                                "total_in_euros": principal_calc + premium_calc,
                                "event": (
                                            event[1]
                                            if (worst_of_level >= autocall_barrier
                                            and group["observation_date"].iloc[i] != maturity_date)
                                            else
                                            event[0]
                                            if (worst_of_level < autocall_barrier
                                            and group["observation_date"].iloc[i] != maturity_date)
                                            else
                                            event[2]
                                            )
                            }
                rows.append(dictionary)
                if worst_of_level >= premium_barrier:
                    missed_premiums["count"] = 0
                if worst_of_level >= autocall_barrier:
                    break

    return pd.DataFrame(rows)