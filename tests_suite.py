"""
Automated unit & integration test runner for Campus Transport Analysis.
Tests:
  1. data_loader: Schema validation, error handling, date conversions, missing values.
  2. data_loader: Missing/zero capacity audit & division-by-zero protection.
  3. analysis: Route summaries, weekday aggregation, time-slot distribution, busiest routes, KPIs.
  4. analysis: Edge-case handling with empty DataFrames.
"""

import sys
import pandas as pd
import numpy as np

from src.data_loader import (
    load_data,
    validate_schema,
    audit_and_clean_data,
    DataValidationError,
)
from src.analysis import (
    get_total_passengers,
    get_route_summary,
    get_weekday_usage,
    get_timeslot_usage,
    get_busiest_routes,
    get_average_occupancy,
    get_executive_kpis,
)


def test_schema_validation():
    print("[TEST 1/5] Schema validation...")
    valid_df = pd.DataFrame({
        "date": ["2026-10-05"],
        "weekday": ["Monday"],
        "route_id": ["R01"],
        "route_name": ["Express"],
        "starting_area": ["Chandigarh"],
        "bus_id": ["BUS-01"],
        "departure_time": ["08:00 AM"],
        "time_slot": ["Morning"],
        "passenger_count": [40],
        "bus_capacity": [50],
    })
    is_valid, missing = validate_schema(valid_df)
    assert is_valid, f"Expected valid schema, got missing: {missing}"

    invalid_df = pd.DataFrame({"random_col": [1, 2]})
    is_valid, missing = validate_schema(invalid_df)
    assert not is_valid, "Expected invalid schema for missing columns"
    assert "date" in missing
    print("  -> Passed.")


def test_capacity_and_zero_division():
    print("[TEST 2/5] Capacity review & zero-division prevention...")
    test_df = pd.DataFrame({
        "date": ["2026-10-05", "2026-10-05", "2026-10-05"],
        "weekday": ["Monday", "Monday", "Monday"],
        "route_id": ["R01", "R02", "R03"],
        "route_name": ["A", "B", "C"],
        "starting_area": ["Area1", "Area2", "Area3"],
        "bus_id": ["B1", "B2", "B3"],
        "departure_time": ["08:00 AM", "08:15 AM", "08:30 AM"],
        "time_slot": ["Morning", "Morning", "Morning"],
        "passenger_count": [40, 20, 10],
        "bus_capacity": [50, 0, None],  # Normal, Zero, Missing
    })
    cleaned, report = audit_and_clean_data(test_df)

    assert report["capacity_review_needed"] is True
    assert report["zero_or_negative_capacity_count"] == 2
    assert cleaned["capacity_needs_review"].tolist() == [False, True, True]
    assert cleaned["occupancy_rate"].iloc[0] == 80.0
    assert np.isnan(cleaned["occupancy_rate"].iloc[1])
    assert np.isnan(cleaned["occupancy_rate"].iloc[2])
    print("  -> Passed.")


def test_loader_with_sample_csv():
    print("[TEST 3/5] Loading sample dataset CSV...")
    df, meta = load_data("data/sample_transport_data.csv")
    assert len(df) >= 200, f"Expected >= 200 records, got {len(df)}"
    assert meta["total_routes"] == 6
    assert meta["total_buses"] == 12
    assert "parsed_date" in df.columns
    assert "occupancy_rate" in df.columns
    print(f"  -> Passed ({len(df)} records verified).")
    return df


def test_analysis_aggregations(df):
    print("[TEST 4/5] Analysis calculations...")
    total_p = get_total_passengers(df)
    assert total_p > 0, "Total passengers should be positive"

    route_sum = get_route_summary(df)
    assert len(route_sum) == 6, f"Expected 6 routes, got {len(route_sum)}"
    assert list(route_sum.columns) == [
        "route_id", "route_name", "starting_area",
        "total_trips", "total_passengers", "avg_passengers_per_trip", "avg_occupancy_rate"
    ]
    # Check descending sort
    assert route_sum["total_passengers"].is_monotonic_decreasing

    weekday_sum = get_weekday_usage(df)
    assert len(weekday_sum) == 7
    assert weekday_sum["weekday"].tolist()[0] == "Monday"

    slot_sum = get_timeslot_usage(df)
    assert set(slot_sum["time_slot"]) == {"Morning", "Afternoon", "Evening"}

    top2 = get_busiest_routes(df, top_n=2)
    assert len(top2) == 2

    avg_occ = get_average_occupancy(df)
    assert 0.0 < avg_occ <= 100.0

    kpis = get_executive_kpis(df)
    assert kpis["total_passengers"] == total_p
    assert kpis["total_trips"] == len(df)
    print("  -> Passed.")


def test_empty_dataframe_safety():
    print("[TEST 5/5] Empty DataFrame safety...")
    empty = pd.DataFrame()
    assert get_total_passengers(empty) == 0
    assert len(get_route_summary(empty)) == 0
    assert len(get_weekday_usage(empty)) == 0
    assert len(get_timeslot_usage(empty)) == 0
    assert len(get_busiest_routes(empty)) == 0
    assert get_average_occupancy(empty) == 0.0
    kpis = get_executive_kpis(empty)
    assert kpis["total_passengers"] == 0
    assert kpis["busiest_route_name"] == "N/A"
    print("  -> Passed.")


if __name__ == "__main__":
    print("=== RUNNING FULL SUITE ===")
    test_schema_validation()
    test_capacity_and_zero_division()
    df_sample = test_loader_with_sample_csv()
    test_analysis_aggregations(df_sample)
    test_empty_dataframe_safety()
    print("=== ALL TESTS PASSED SUCCESSFULLY! ===")
