
from pathlib import Path
import pandas as pd

DATA_FOLDER = (
    Path.home()
    / "Downloads"
    / "TVBG_banana_register_Dec25_Nov26"
)


def parse_dates(values):
    raw = values.astype("string").str.strip()

    parsed = pd.Series(
        pd.NaT, index=raw.index, dtype="datetime64[ns]"
    )

    iso = raw.str.match(r"^\d{4}-\d{2}-\d{2}$", na=False)

    parsed.loc[iso] = pd.to_datetime(
        raw.loc[iso], format="%Y-%m-%d", errors="coerce"
    )

    other = raw.notna() & ~iso

    parsed.loc[other] = pd.to_datetime(
        raw.loc[other],
        format="mixed",
        dayfirst=True,
        errors="coerce"
    )

    return parsed


def main():
    exceptions = []

    for file in sorted(DATA_FOLDER.glob("*.csv")):
        df = pd.read_csv(file)

        txn_dates = parse_dates(df["TXN_DATE"])
        pay_dates = parse_dates(df["PAY_DATE"])

        mask = (
            txn_dates.notna()
            & pay_dates.notna()
            & (pay_dates < txn_dates)
        )

        for idx in df.index[mask]:
            exceptions.append({
                "FILE": file.name,
                "CSV_ROW": idx + 2,
                "TXN_NO": df.loc[idx, "TXN_NO"],
                "TYPE": df.loc[idx, "TYPE"],
                "TXN_DATE_RAW": df.loc[idx, "TXN_DATE"],
                "PAY_DATE_RAW": df.loc[idx, "PAY_DATE"],
                "TXN_DATE": txn_dates.loc[idx].date(),
                "PAY_DATE": pay_dates.loc[idx].date()
            })

    result = pd.DataFrame(exceptions)

    print("\nSOURCE VERIFICATION - PAYMENT DATE")
    print("=" * 65)
    print("Flagged rows:", len(result))
    print(
        "Distinct transaction numbers within files:",
        result.groupby(["FILE", "TXN_NO"]).ngroups
    )

    print("\nALL FLAGGED SOURCE RECORDS")
    print(result.to_string(index=False))


if __name__ == "__main__":
    main()
