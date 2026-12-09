from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd


def main() -> None:
    # Resolve paths relative to the HW1 directory regardless of where the command is run
    hw1_dir = Path(__file__).resolve().parent.parent
    raw_data_path = hw1_dir / "data" / "raw" / "coffee_sales.csv"
    outputs_dir = hw1_dir / "outputs"
    outputs_dir.mkdir(parents=True, exist_ok=True)

    # 1. Load data
    df = pd.read_csv(raw_data_path)

    # 2. Calculate line-item revenue
    df["revenue"] = df["quantity"] * df["unit_price"]

    # 3. Compute daily revenue BEFORE printing average daily revenue
    daily = df.groupby("date")["revenue"].sum()
    avg_daily = daily.mean()

    # 4. Deterministic 50/50 random split using a fixed random_state seed
    shuffled = df.sample(frac=1, random_state=42).reset_index(drop=True)
    half = len(shuffled) // 2
    group_a = shuffled.iloc[:half]
    group_b = shuffled.iloc[half:]

    group_a_mean = group_a["revenue"].mean()
    group_b_mean = group_b["revenue"].mean()

    # 5. Revenue by product plot (non-interactive backend for headless execution)
    by_product = df.groupby("product")["revenue"].sum()
    fig, ax = plt.subplots(figsize=(8, 5))
    by_product.plot(kind="bar", ax=ax)
    ax.set_ylabel("Total revenue ($)")
    ax.set_title("Revenue by product")
    fig.tight_layout()
    chart_path = outputs_dir / "revenue_by_product.png"
    fig.savefig(chart_path)
    plt.close(fig)

    # 6. Save reproducible text summary alongside the chart
    summary_lines = [
        f"Average daily revenue: ${avg_daily:.2f}",
        f"Group A mean revenue: {group_a_mean:.2f}",
        f"Group B mean revenue: {group_b_mean:.2f}",
        f"Top product by revenue: {by_product.idxmax()} (${by_product.max():.2f})",
    ]
    summary_text = "\n".join(summary_lines)
    print(summary_text)

    summary_path = outputs_dir / "summary.txt"
    summary_path.write_text(summary_text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
