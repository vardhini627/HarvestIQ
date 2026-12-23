
from pathlib import Path

import numpy as np
import pandas as pd
import pandera.pandas as pa


DATA_FILE = Path("processed_data/transactions_qtl.csv")

VALID_TYPES = [
    "Dispatch",
    "Export",
    "Kharedi",
    "PUR",
    "Purchase",
    "Sale",
]

VALID_UNITS = ["kg", "qtl", "cartons"]


schema = pa.DataFrameSchema(
    {
        "TYPE": pa.Column(
            str,
            checks=pa.Check.isin(VALID_TYPES),
            nullable=False,
        ),
        "SOURCE_UNIT": pa.Column(
            str,
            checks=pa.Check.isin(VALID_UNITS),
            nullable=False,
        ),
        "QTY_QTL": pa.Column(
            float,
            checks=[
                pa.Check.gt(0),
                pa.Check(lambda s: np.isfinite(s).all()),
            ],
            nullable=False,
        ),
    },
    strict=True,
    coerce=True,
)


def main():
    if not DATA_FILE.exists():
        raise FileNotFoundError(f"Data file not found: {DATA_FILE}")

    df = pd.read_csv(DATA_FILE)

    print("\nTRANSACTION DATA VALIDATION")
    print("=" * 40)
    print("Input records:", len(df))

    validated_df = schema.validate(df)

    print("Schema validation: PASSED")
    print("Missing values:", int(validated_df.isna().sum().sum()))
    print("Invalid quantities:", int((validated_df["QTY_QTL"] <= 0).sum()))
    print("Unexpected transaction types:",
          int((~validated_df["TYPE"].isin(VALID_TYPES)).sum()))
    print("Unexpected source units:",
          int((~validated_df["SOURCE_UNIT"].isin(VALID_UNITS)).sum()))

    print("\nDATA VALIDATION COMPLETED SUCCESSFULLY")


if __name__ == "__main__":
    main()
