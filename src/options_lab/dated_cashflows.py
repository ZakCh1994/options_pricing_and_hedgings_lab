"""Dated cash flows for a portfolio of Trigger, Participation and Index Notes."""

import pandas as pd

from .index_note import index_note_payoff_comparison
from .participation_note import participation_note_payoff
from .trigger_note import trigger_note_cash_flow


def dated_cashflows(
    scenario_paths,
    payment_schedule,
    positions,
    nominal,
    index_inputs,
    participation_inputs,
    trigger_inputs,
    *,
    index_note_type,
    participation_type,
):
    """Return one row per scenario and payment date, with signed amounts in euros.

    The schedule is ordered by observation date. The three input dictionaries
    contain the note-specific arguments for the respective payoff functions.
    """
    if index_note_type not in ("A", "B"):
        raise ValueError("index_note_type must be 'A' or 'B'")
    if participation_type not in ("american", "european"):
        raise ValueError("participation_type must be 'american' or 'european'")

    observation_dates = payment_schedule["observation_date"]
    payment_dates = payment_schedule["payment_date"].reset_index(drop=True)
    listed_positions = positions.groupby("note")["signed_quantity"].sum()
    discounts = payment_schedule[["payment_date", "discount_factor"]]

    # Check for exactly one scheduled fixing per scenario and observation date.
    checking_dates = scenario_paths["observation_date"].isin(pd.to_datetime(observation_dates))
    fixing_counts = scenario_paths.groupby(["scenario", "observation_date"]).size()
    assert (
        len(scenario_paths) == scenario_paths["scenario"].nunique() * len(observation_dates)
        and checking_dates.all()
        and (fixing_counts == 1).all()
    ), "There is a missing or duplicate scheduled fixing"

    index_note = index_note_payoff_comparison(scenario_paths, nominal, **index_inputs)
    participation_note = participation_note_payoff(scenario_paths, nominal, **participation_inputs)
    trigger_note = trigger_note_cash_flow(
        scenario_paths, nominal=nominal, payment_dates=payment_dates, **trigger_inputs
    )

    # Index and Participation Notes pay only at maturity.
    index_column = f"index_{index_note_type}_repayment"
    index_note_filtered = index_note[["scenario", index_column]].rename(
        columns={index_column: "index_note_repayment_per_note"}
    )
    index_note_filtered["payment_date"] = payment_dates.iloc[-1]
    index_note_filtered["signed_quantity_index"] = listed_positions.loc["G"]
    index_note_filtered["signed_cashflow_index"] = (
        index_note_filtered["signed_quantity_index"] * index_note_filtered["index_note_repayment_per_note"]
    )

    participation_column = (
        "final_repayment_ame" if participation_type == "american" else "final_repayment_eur"
    )
    participation_note_filtered = participation_note[["scenario", participation_column]].rename(
        columns={participation_column: "participation_note_repayment_per_note"}
    )
    participation_note_filtered["payment_date"] = payment_dates.iloc[-1]
    participation_note_filtered["signed_quantity_participation"] = listed_positions.loc["P"]
    participation_note_filtered["signed_cashflow_participation"] = (
        participation_note_filtered["signed_quantity_participation"]
        * participation_note_filtered["participation_note_repayment_per_note"]
    )

    # The Trigger Note can pay on multiple dates and redeem early.
    trigger_note_filtered = trigger_note.loc[
        trigger_note["total_in_euros"] > 0, ["scenario", "payment_date", "total_in_euros"]
    ].rename(columns={"total_in_euros": "trigger_note_repayment_per_note"})
    trigger_note_filtered["signed_quantity_trigger"] = listed_positions.loc["T"]
    trigger_note_filtered["signed_cashflow_trigger"] = (
        trigger_note_filtered["signed_quantity_trigger"]
        * trigger_note_filtered["trigger_note_repayment_per_note"]
    )

    merged_positions = (
        trigger_note_filtered.merge(index_note_filtered, how="outer", on=["payment_date", "scenario"])
        .merge(participation_note_filtered, how="left", on=["payment_date", "scenario"])
        .merge(discounts, how="left", on="payment_date")
    )

    merged_positions["discounted_signed_index_cash_flow"] = (
        merged_positions["discount_factor"] * merged_positions["signed_cashflow_index"]
    )
    merged_positions["discounted_signed_participation_cash_flow"] = (
        merged_positions["discount_factor"] * merged_positions["signed_cashflow_participation"]
    )
    merged_positions["discounted_signed_trigger_cash_flow"] = (
        merged_positions["discount_factor"] * merged_positions["signed_cashflow_trigger"]
    )
    return merged_positions
