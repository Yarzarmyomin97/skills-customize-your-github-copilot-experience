import pandas as pd
import matplotlib.pyplot as plt

INPUT_FILE = "sales-data.csv"


def load_data(path: str) -> pd.DataFrame:
    return pd.read_csv(path)


def plot_sales_over_time(data: pd.DataFrame) -> None:
    plt.figure(figsize=(8, 5))
    plt.plot(data["Month"], data["Sales"], marker="o")
    plt.title("Monthly Sales")
    plt.xlabel("Month")
    plt.ylabel("Sales")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("sales-over-time.png")
    plt.close()


def plot_sales_by_region(data: pd.DataFrame) -> None:
    plt.figure(figsize=(8, 5))
    plt.bar(data["Region"], data["Sales"], color="skyblue")
    plt.title("Sales by Region")
    plt.xlabel("Region")
    plt.ylabel("Sales")
    plt.tight_layout()
    plt.savefig("sales-by-region.png")
    plt.close()


def main() -> None:
    data = load_data(INPUT_FILE)
    plot_sales_over_time(data)
    plot_sales_by_region(data)
    print("Visualizations created: sales-over-time.png, sales-by-region.png")


if __name__ == "__main__":
    main()
