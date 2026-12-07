"""
Student Performance Analysis
A beginner-friendly data analysis project using Pandas, Matplotlib and Seaborn.

Note: The included dataset is synthetic sample data created for learning.
It does not represent real students or establish causal relationships.
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parent
DATA_FILE = ROOT / "data" / "student_performance.csv"
OUTPUT_DIR = ROOT / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

def load_and_clean_data(path: Path) -> pd.DataFrame:
    """Load the CSV, remove duplicate rows and fill missing numeric values."""
    df = pd.read_csv(path)
    df = df.drop_duplicates()
    numeric_columns = df.select_dtypes(include="number").columns
    df[numeric_columns] = df[numeric_columns].fillna(df[numeric_columns].median())
    return df

def create_performance_category(df: pd.DataFrame) -> pd.DataFrame:
    """Add a simple category based on exam score."""
    df = df.copy()
    df["performance"] = pd.cut(
        df["exam_score"],
        bins=[-1, 39, 59, 79, 100],
        labels=["Needs Improvement", "Average", "Good", "Excellent"]
    )
    return df

def make_visualizations(df: pd.DataFrame) -> None:
    sns.set_theme(style="whitegrid")

    plt.figure(figsize=(8, 5))
    sns.histplot(df["exam_score"], bins=12, kde=True)
    plt.title("Distribution of Exam Scores")
    plt.xlabel("Exam score")
    plt.ylabel("Number of students")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "exam_score_distribution.png", dpi=150)
    plt.close()

    plt.figure(figsize=(8, 5))
    sns.scatterplot(data=df, x="study_hours_per_day", y="exam_score",
                    hue="performance", palette="viridis")
    plt.title("Study Hours vs Exam Score")
    plt.xlabel("Study hours per day")
    plt.ylabel("Exam score")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "study_hours_vs_score.png", dpi=150)
    plt.close()

    plt.figure(figsize=(7, 5))
    correlation = df[[
        "study_hours_per_day", "attendance_percent",
        "assignment_score", "exam_score"
    ]].corr()
    sns.heatmap(correlation, annot=True, cmap="Blues", fmt=".2f")
    plt.title("Correlation Between Numeric Features")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "correlation_heatmap.png", dpi=150)
    plt.close()

def main() -> None:
    if not DATA_FILE.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_FILE}")

    df = load_and_clean_data(DATA_FILE)
    df = create_performance_category(df)

    print("\n=== STUDENT PERFORMANCE ANALYSIS ===")
    print(f"Number of records: {len(df)}")
    print(f"Average exam score: {df['exam_score'].mean():.2f}")
    print(f"Highest exam score: {df['exam_score'].max():.2f}")
    print(f"Average study hours/day: {df['study_hours_per_day'].mean():.2f}")
    print("\nPerformance category counts:")
    print(df["performance"].value_counts().to_string())

    summary = df.describe(include="all")
    summary.to_csv(OUTPUT_DIR / "summary_statistics.csv")
    df.to_csv(OUTPUT_DIR / "cleaned_student_performance.csv", index=False)
    make_visualizations(df)

    print(f"\nAnalysis complete! Results saved in: {OUTPUT_DIR}")
    print("Created 3 charts, a cleaned dataset and summary statistics.")

if __name__ == "__main__":
    main()
