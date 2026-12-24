
from pathlib import Path
import pandas as pd

DATA_FOLDER = (
    Path.home()
    / "Downloads"
    / "TVBG_banana_register_Dec25_Nov26"
)

START_DATE = pd.Timestamp("2025-12-01")
END_DATE = pd.Timestamp("2026-11-30")


def main():
    files = sorted(DATA_FOLDER.glob("*.csv"))

    print("\nOUTSIDE PERIOD DATE INVESTIGATION")
    print("=" * 55)

    total_outside = 0

    for file in files:
        df = pd.read_csv(file)

        if "TXN_DATE" not in df.columns:
            continue

        raw_dates = df["TXN_DATE"].astype("string").str.strip()

        parsed_dates = pd.to_datetime(
            raw_dates,
            format="mixed",
            dayfirst=True,
            errors="coerce"
        )

        mask = (
            parsed_dates.notna()
            & (
                (parsed_dates < START_DATE)
                | (parsed_dates > END_DATE)
            )
        )

        if mask.any():
            print(f"\nFILE: {file.name}")
            print("-" * 55)

            for raw, parsed in zip(
                raw_dates[mask],
                parsed_dates[mask]
            ):
                print(
                    "Original:", raw,
                    "| Parsed:", parsed.date()
                )

            total_outside += int(mask.sum())

    print("\nTotal outside-period records:", total_outside)


if __name__ == "__main__":
    main()
