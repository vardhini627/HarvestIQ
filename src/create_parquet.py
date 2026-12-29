
from pathlib import Path
from datetime import datetime
import pandas as pd
import duckdb

DATA_FOLDER = (
    Path.home()
    / "Downloads"
    / "TVBG_banana_register_Dec25_Nov26"
)

OUTPUT_FOLDER = Path("processed_data")
OUTPUT_FILE = OUTPUT_FOLDER / "transactions_clean.parquet"

REQUIRED_COLUMNS = {
    "TXN_NO", "TXN_DATE", "TYPE", "VARIETY", "GRADE",
    "QTY", "UNIT", "RATE", "AMOUNT", "MARKET",
    "PAY_DATE", "REJECT_KG", "CONTAINER"
}

SAFE_COLUMNS = [
    "TXN_NO", "TXN_DATE", "TYPE", "VARIETY", "GRADE",
    "SOURCE_QTY", "SOURCE_UNIT", "QTY_QTL",
    "RATE", "AMOUNT", "MARKET", "PAY_DATE",
    "PAY_DATE_PARSED", "REJECT_KG", "CONTAINER",
    "SOURCE_FILE"
]


def parse_transaction_dates(series):
    values = series.astype("string").str.strip()

    iso_mask = values.str.match(
        r"^\d{4}-\d{2}-\d{2}$",
        na=False
    )

    result = pd.Series(
        pd.NaT,
        index=series.index,
        dtype="datetime64[ns]"
    )

    result.loc[iso_mask] = pd.to_datetime(
        values.loc[iso_mask],
        format="%Y-%m-%d",
        errors="coerce"
    )

    result.loc[~iso_mask] = pd.to_datetime(
        values.loc[~iso_mask],
        format="mixed",
        dayfirst=True,
        errors="coerce"
    )

    return result


def parse_payment_dates(series):
    formats = [
        "%Y-%m-%d",
        "%d-%m-%Y",
        "%d/%m/%Y",
        "%d/%m/%y",
        "%d-%m-%y",
        "%d-%b-%y",
        "%d-%b-%Y",
    ]

    def parse_one(value):
        if pd.isna(value):
            return pd.NaT

        value = str(value).strip()

        if not value:
            return pd.NaT

        for fmt in formats:
            try:
                return datetime.strptime(value, fmt)
            except ValueError:
                continue

        return pd.NaT

    return pd.to_datetime(
        series.map(parse_one),
        errors="coerce"
    )


def main():
    if not DATA_FOLDER.exists():
        raise FileNotFoundError(
            f"Source folder not found: {DATA_FOLDER}"
        )

    files = sorted(DATA_FOLDER.glob("*.csv"))

    if not files:
        raise FileNotFoundError("No source CSV files found.")

    frames = []
    total_rows = 0

    for file in files:
        df = pd.read_csv(
            file,
            dtype=str,
            encoding="utf-8-sig"
        )

        missing = REQUIRED_COLUMNS - set(df.columns)

        if missing:
            raise ValueError(
                f"{file.name}: Missing columns {sorted(missing)}"
            )

        qty = pd.to_numeric(df["QTY"], errors="coerce")
        unit = df["UNIT"].str.strip().str.lower()

        if qty.isna().any():
            raise ValueError(
                f"{file.name}: Invalid quantity found."
            )

        if unit.isna().any() or unit.eq("").any():
            raise ValueError(
                f"{file.name}: Missing quantity unit."
            )

        unknown = set(unit.unique()) - {
            "qtl", "kg", "cartons"
        }

        if unknown:
            raise ValueError(
                f"{file.name}: Unknown units {sorted(unknown)}"
            )

        dates = parse_transaction_dates(df["TXN_DATE"])

        if dates.isna().any():
            raise ValueError(
                f"{file.name}: Invalid transaction dates."
            )

        payment_dates = parse_payment_dates(df["PAY_DATE"])

        qty_qtl = qty.copy()
        qty_qtl.loc[unit == "kg"] /= 100
        qty_qtl.loc[unit == "cartons"] *= 13 / 100

        clean = pd.DataFrame({
            "TXN_NO": df["TXN_NO"].str.strip(),
            "TXN_DATE": dates,
            "TYPE": df["TYPE"].str.strip(),
            "VARIETY": df["VARIETY"].str.strip(),
            "GRADE": df["GRADE"].str.strip(),
            "SOURCE_QTY": qty,
            "SOURCE_UNIT": unit,
            "QTY_QTL": qty_qtl.round(6),
            "RATE": df["RATE"].str.strip(),
            "AMOUNT": df["AMOUNT"].str.strip(),
            "MARKET": df["MARKET"].str.strip(),
            "PAY_DATE": df["PAY_DATE"].str.strip(),
            "PAY_DATE_PARSED": payment_dates,
            "REJECT_KG": df["REJECT_KG"].str.strip(),
            "CONTAINER": df["CONTAINER"].str.strip(),
            "SOURCE_FILE": file.name
        })

        frames.append(clean)
        total_rows += len(clean)

    data = pd.concat(frames, ignore_index=True)

    if len(data) != total_rows:
        raise ValueError("Input and output row counts differ.")

    if data[SAFE_COLUMNS].isna().all(axis=1).any():
        raise ValueError("Unexpected completely empty records.")

    OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

    connection = duckdb.connect()

    try:
        connection.register("clean_data", data)

        connection.from_df(data).write_parquet(
            str(OUTPUT_FILE),
            compression="zstd"
        )

        parquet_rows = connection.execute(
            "SELECT COUNT(*) FROM read_parquet(?)",
            [str(OUTPUT_FILE)]
        ).fetchone()[0]

        parquet_columns = connection.execute(
            "DESCRIBE SELECT * FROM read_parquet(?)",
            [str(OUTPUT_FILE)]
        ).fetchall()

    finally:
        connection.close()

    if parquet_rows != total_rows:
        raise ValueError("Parquet row count verification failed.")

    source_missing = data["PAY_DATE"].isna().sum() + (
        data["PAY_DATE"].fillna("").str.strip().eq("").sum()
    )

    parse_failed = (
        data["PAY_DATE_PARSED"].isna().sum() - source_missing
    )

    print("\nHARVESTIQ PARQUET CREATION REPORT")
    print("=" * 48)
    print("Monthly files processed:", len(files))
    print("Source records:", total_rows)
    print("Parquet records:", parquet_rows)
    print("Row count verification: PASS")
    print("Parquet columns:", len(parquet_columns))
    print("Payment dates missing:", source_missing)
    print("Payment dates parse failed:", parse_failed)
    print("Original PAY_DATE retained: Yes")
    print("Parsed PAY_DATE column added: Yes")
    print("Personal identifier columns excluded.")
    print("Source files modified: No")
    print("Output file:", OUTPUT_FILE)
    print("\nParquet creation completed successfully.")


if __name__ == "__main__":
    main()
