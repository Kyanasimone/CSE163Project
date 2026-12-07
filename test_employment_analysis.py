import pandas as pd
from employment_analysis_clean import clean_statistical_data
from employment_analysis_clean import calculate_confidence_intervals
from employment_analysis_clean import compare_employment
from employment_analysis_clean import run_statistical_tests
from employment_analysis_clean import calculate_hours_changes

from employment_analysis_clean import (
    clean_employment,
    calculate_hours_distribution
)


def test_clean_employment():
    data = pd.read_csv("tabn503.40.csv", header=None)
    cleaned = clean_employment(data)

    assert cleaned.shape == (3, 10)
    assert list(cleaned.index) == [2005, 2010, 2017]
    assert cleaned.loc[2005, "ft_employed"] == 49.8
    assert cleaned.loc[2010, "pt_employed"] == 74.5
    assert cleaned.loc[2017, "ft_employed"] == 43.1
    assert cleaned.isna().sum().sum() == 0


def test_calculate_hours_distribution():
    data = pd.DataFrame({
        "under20": [20, 10],
        "20to34": [30, 20],
        "35plus": [50, 70]
    })

    result = calculate_hours_distribution(data)

    assert result.loc[0, "under20"] == 20
    assert result.loc[0, "20to34"] == 30
    assert result.loc[1, "35plus"] == 70
    assert all(abs(result.sum(axis=1) - 100) < 0.0001)


def test_clean_statistical_data():
    data = pd.read_csv("tabn503.40.csv", header=None)
    stats = clean_statistical_data(data)

    assert stats.shape == (3, 4)
    assert stats.isna().sum().sum() == 0
    assert stats.loc[2005, "ft_employed"] == 49.8
    assert stats.loc[2005, "ft_se"] == 0.71
    assert stats.loc[2017, "pt_se"] == 1.29


def test_confidence_intervals():
    data = pd.read_csv("tabn503.40.csv", header=None)
    stats = clean_statistical_data(data)
    confidence = calculate_confidence_intervals(stats)

    assert round(confidence.loc[2005, "ft_lower"], 2) == 48.41
    assert round(confidence.loc[2005, "ft_upper"], 2) == 51.19
    assert round(confidence.loc[2017, "pt_lower"], 2) == 78.07
    assert round(confidence.loc[2017, "pt_upper"], 2) == 83.13


def test_compare_employment():
    difference, z_score, p_value = compare_employment(
        49.8, 41.1, 0.71, 0.90
    )

    assert round(difference, 1) == -8.7
    assert round(z_score, 2) == -7.59
    assert p_value < 0.00833


def test_run_statistical_tests():
    data = pd.read_csv("tabn503.40.csv", header=None)
    stats = clean_statistical_data(data)
    results = run_statistical_tests(stats)

    assert len(results) == 6
    assert results["significant"].sum() == 5

    assert results["significant"].tolist() == [
        True, False, True, True, True, True
    ]


def test_calculate_hours_changes():
    data = pd.read_csv("tabn503.40.csv", header=None)
    cleaned = clean_employment(data)
    changes = calculate_hours_changes(cleaned)

    assert changes.shape == (3, 2)
    assert round(changes.loc["Under 20", "Full-time"], 2) == 0.44
    assert round(changes.loc["35+", "Part-time"], 2) == -7.61
    assert abs(changes["Full-time"].sum()) < 0.001
    assert abs(changes["Part-time"].sum()) < 0.001


def main():
    test_clean_employment()
    test_calculate_hours_distribution()
    test_clean_statistical_data()
    test_confidence_intervals()
    test_compare_employment()
    test_run_statistical_tests()
    test_calculate_hours_changes()
    print("All tests passed!")


if __name__ == "__main__":
    main()
