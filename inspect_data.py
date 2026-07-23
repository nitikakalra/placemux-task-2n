import pandas as pd


def inspect_dataset(file_path, name):
    print("\n" + "=" * 70)
    print(name)
    print("=" * 70)

    try:
        df = pd.read_csv(file_path)

        print(f"Rows: {len(df)}")
        print(f"Columns: {len(df.columns)}")

        print("\nColumn Names:")
        for column in df.columns:
            print(f"- {column}")

        print("\nFirst 3 Rows:")
        print(df.head(3).to_string())

    except Exception as e:
        print(f"ERROR: Could not load {file_path}")
        print(f"Reason: {e}")


def main():
    inspect_dataset(
        "data/Resume.csv",
        "RESUME DATASET"
    )

    inspect_dataset(
        "data/jobs.csv",
        "JOB DATASET"
    )


if __name__ == "__main__":
    main()