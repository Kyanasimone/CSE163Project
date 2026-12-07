import math

import pandas as pd
import matplotlib.pyplot as plt


def clean_employment(data):
    """Clean undergraduate employment data for selected years."""
    rows = [8, 50, 92]
    years = [2005, 2010, 2017]
    columns = [4, 7, 10, 13, 16, 22, 25, 28, 31, 34]

    cleaned = data.loc[rows, columns].copy()

    cleaned.columns = [
        "ft_employed", "ft_under10", "ft_10to19",
        "ft_20to34", "ft_35plus",
        "pt_employed", "pt_under10", "pt_10to19",
        "pt_20to34", "pt_35plus"
    ]

    cleaned["year"] = years
    cleaned = cleaned.astype(float)
    cleaned = cleaned.set_index("year")

    return cleaned


def clean_statistical_data(data):
    """
    Extract employment rates and standard errors for
    full-time and part-time undergraduate students.
    """
    rows = [8, 50, 92]
    columns = [4, 6, 22, 24]

    stats = data.loc[rows, columns].copy()

    stats.columns = [
        "ft_employed",
        "ft_se",
        "pt_employed",
        "pt_se"
    ]

    stats["year"] = [2005, 2010, 2017]
    stats = stats.set_index("year")

    stats["ft_se"] = stats["ft_se"].str.strip("()").astype(float)
    stats["pt_se"] = stats["pt_se"].str.strip("()").astype(float)

    return stats.astype(float)


def calculate_confidence_intervals(stats):
    """
    Calculate approximate 95% confidence intervals
    using published employment standard errors.
    """
    stats = stats.copy()

    for group in ["ft", "pt"]:
        rate = stats[group + "_employed"]
        se = stats[group + "_se"]

        stats[group + "_lower"] = rate - 1.96 * se
        stats[group + "_upper"] = rate + 1.96 * se

    return stats


def compare_employment(rate1, rate2, se1, se2):
    """
    Perform an approximate two-sided z-test comparing
    employment rates using published standard errors.
    Assumes independent estimates across survey years.
    """
    difference = rate2 - rate1
    combined_se = math.sqrt(se1 ** 2 + se2 ** 2)
    z_score = difference / combined_se
    p_value = math.erfc(abs(z_score) / math.sqrt(2))

    return difference, z_score, p_value


def run_statistical_tests(stats):
    """
    Compare employment rates across years for both
    enrollment groups using a Bonferroni correction.
    """
    comparisons = [(2005, 2010), (2010, 2017), (2005, 2017)]
    results = []

    for group in ["ft", "pt"]:
        for year1, year2 in comparisons:
            difference, z_score, p_value = compare_employment(
                stats.loc[year1, group + "_employed"],
                stats.loc[year2, group + "_employed"],
                stats.loc[year1, group + "_se"],
                stats.loc[year2, group + "_se"]
            )

            results.append({
                "group": group,
                "period": str(year1) + "-" + str(year2),
                "difference": difference,
                "z_score": z_score,
                "p_value": p_value
            })

    results_df = pd.DataFrame(results)
    alpha = 0.05 / len(results_df)
    results_df["significant"] = results_df["p_value"] < alpha

    return results_df


def calculate_hours_distribution(data):
    """Calculate the percentage in each working-hours category."""
    totals = data.sum(axis=1)
    return data.div(totals, axis=0) * 100


def calculate_hours_changes(data):
    """
    Calculate percentage-point changes in weekly
    working-hour distributions between 2005 and 2017.
    """
    data = data.copy()

    data["ft_under20"] = data["ft_under10"] + data["ft_10to19"]
    data["pt_under20"] = data["pt_under10"] + data["pt_10to19"]

    ft_hours = data[
        ["ft_under20", "ft_20to34", "ft_35plus"]
    ]

    pt_hours = data[
        ["pt_under20", "pt_20to34", "pt_35plus"]
    ]

    ft_hours = calculate_hours_distribution(ft_hours)
    pt_hours = calculate_hours_distribution(pt_hours)

    changes = pd.DataFrame({
        "Full-time": (
            ft_hours.loc[2017] - ft_hours.loc[2005]
        ).values,
        "Part-time": (
            pt_hours.loc[2017] - pt_hours.loc[2005]
        ).values
    }, index=["Under 20", "20-34", "35+"])

    return changes


def plot_employment_rates(data):
    """Create a line graph of undergraduate employment rates."""
    fig, ax = plt.subplots(figsize=(8, 5))

    ax.plot(data.index, data["ft_employed"],
            marker="o", label="Full-time")

    ax.plot(data.index, data["pt_employed"],
            marker="o", label="Part-time")

    ax.set_title("Undergraduate Employment Rates (2005-2017)")
    ax.set_xlabel("Year")
    ax.set_ylabel("Employment Rate (%)")
    ax.set_xticks([2005, 2010, 2017])
    ax.set_ylim(0, 100)
    ax.legend()

    plt.savefig("employment_rates.png")
    plt.show()


def plot_working_hours(data):
    """Create stacked bar charts of weekly working hours."""
    data = data.copy()

    # Combine categories representing fewer than 20 hours
    data["ft_under20"] = data["ft_under10"] + data["ft_10to19"]
    data["pt_under20"] = data["pt_under10"] + data["pt_10to19"]

    # Select working-hours categories
    ft_hours = data[
        ["ft_under20", "ft_20to34", "ft_35plus"]
    ].copy()

    pt_hours = data[
        ["pt_under20", "pt_20to34", "pt_35plus"]
    ].copy()

    # Normalize categories to percentages totaling 100
    ft_hours = calculate_hours_distribution(ft_hours)
    pt_hours = calculate_hours_distribution(pt_hours)

    # Display years as whole numbers
    ft_hours.index = ft_hours.index.astype(int)
    pt_hours.index = pt_hours.index.astype(int)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

    # Full-time students
    ft_hours.plot(kind="bar", stacked=True, ax=ax1)

    ax1.set_title("Full-Time Students")
    ax1.set_xlabel("Year")
    ax1.set_ylabel("Percentage (%)")
    ax1.set_ylim(0, 100)
    ax1.legend(["Under 20", "20-34", "35+"],
               title="Hours Worked")

    # Part-time students
    pt_hours.plot(kind="bar", stacked=True, ax=ax2)

    ax2.set_title("Part-Time Students")
    ax2.set_xlabel("Year")
    ax2.set_ylabel("Percentage (%)")
    ax2.set_ylim(0, 100)
    ax2.legend(["Under 20", "20-34", "35+"],
               title="Hours Worked")

    plt.suptitle("Weekly Working Hours (2005-2017)")
    plt.tight_layout()
    plt.savefig("working_hours.png")
    plt.show()


def main():
    """
    Clean and analyze undergraduate employment data,
    conduct statistical tests, and generate visualizations.
    """
    employment = pd.read_csv("tabn503.40.csv", header=None)
    cleaned = clean_employment(employment)

    print("Dataset overview:")
    print(cleaned.shape)

    print("\nMissing values:")
    print(cleaned.isna().sum())

    print("\nDescriptive statistics:")
    print(cleaned.describe())

    print("\nYears included:")
    print(cleaned.index.value_counts())

    stats = clean_statistical_data(employment)

    print("\nEmployment rates and standard errors:")
    print(stats)

    confidence = calculate_confidence_intervals(stats)

    print("\n95% confidence intervals:")
    print(confidence.round(2))

    results = run_statistical_tests(stats)

    print("\nStatistical test results:")
    print(results)

    hours_changes = calculate_hours_changes(cleaned)

    print("\nWorking-hour changes from 2005 to 2017:")
    print(hours_changes.round(2))

    plot_employment_rates(cleaned)
    plot_working_hours(cleaned)


if __name__ == "__main__":
    main()
