from data_processing import build_quarterly_dataset, save_cleaned_dataset
from analysis import create_summary_outputs
from visualization import create_plots


def main():
    df = build_quarterly_dataset()
    save_cleaned_dataset(df)
    create_summary_outputs(df)
    create_plots(df)
    print("ACC102 FRED-based project outputs generated successfully.")


if __name__ == "__main__":
    main()
