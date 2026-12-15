"""Simple PCA and K-means rerun using the data inside the Power BI workbook."""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pbixray import PBIXRay
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

FEATURES = [
    "BALANCE", "CREDIT_LIMIT", "ONE_OFF_PURCHASES",
    "PAYMENTS", "PURCHASES", "PURCHASES_TRX",
]


def compare_segments(report, output):
    data = PBIXRay(str(report)).get_table("Customer_Data")[FEATURES]
    # Same idea as the Power BI Python visuals. Counts are feature rows, not people.
    clean = data.dropna().drop_duplicates()
    if len(clean) < 6:
        raise ValueError("Not enough complete rows for this comparison.")

    scaled = StandardScaler().fit_transform(clean)
    pca = PCA(n_components=0.90)
    components = pca.fit_transform(scaled)
    labels = KMeans(n_clusters=3, n_init=10, random_state=42).fit_predict(components)
    summary = clean.assign(cluster=labels).groupby("cluster").agg(
        rows=("BALANCE", "size"),
        average_balance=("BALANCE", "mean"),
        average_purchases=("PURCHASES", "mean"),
        average_payments=("PAYMENTS", "mean"),
        average_credit_limit=("CREDIT_LIMIT", "mean"),
    )
    assert summary["rows"].sum() == len(clean)
    output.mkdir(exist_ok=True, parents=True)
    summary.round(2).to_csv(output / "cluster_summary.csv")
    print(f"Workbook rows: {len(data):,}; complete distinct feature rows: {len(clean):,}")
    print(f"Components: {pca.n_components_}; variance retained: {pca.explained_variance_ratio_.sum():.1%}")
    print(summary.round(2).to_string())

    fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.8))
    counts = summary["rows"]
    names = [f"Cluster {i}" for i in counts.index]
    bars = axes[0].bar(names, counts, color="#277772")
    axes[0].bar_label(bars, padding=3)
    axes[0].set(ylabel="Rows", title="Rows per cluster", ylim=(0, counts.max() * 1.15))
    positions = list(range(len(names)))
    axes[1].bar([i - 0.18 for i in positions], summary["average_balance"], width=0.36, label="Balance", color="#277772")
    axes[1].bar([i + 0.18 for i in positions], summary["average_purchases"], width=0.36, label="Purchases", color="#dc7d35")
    axes[1].set(xticks=positions, xticklabels=names, ylabel="Average value", title="How the groups differ")
    axes[1].legend(frameon=False)
    fig.suptitle("Customer credit card analysis · Workbook rerun", fontsize=13)
    fig.tight_layout()
    fig.savefig(output / "cluster_overview.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path, help="Path to the original PBIX workbook")
    parser.add_argument("--out", type=Path, default=Path("outputs"))
    args = parser.parse_args()
    compare_segments(args.report, args.out)
