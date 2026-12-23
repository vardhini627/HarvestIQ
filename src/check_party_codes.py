
from pathlib import Path
import pandas as pd

folder = (
    Path.home()
    / "Downloads"
    / "TVBG_banana_register_Dec25_Nov26"
)

procurement_types = {"kharedi", "pur", "purchase"}

frames = []

for file in sorted(folder.glob("*.csv")):
    df = pd.read_csv(file, dtype=str, encoding="utf-8-sig")

    df["TYPE_CLEAN"] = df["TYPE"].str.strip().str.lower()

    df = df[df["TYPE_CLEAN"].isin(procurement_types)]

    frames.append(df[["PARTY_CODE", "PARTY_NAME"]])

data = pd.concat(frames, ignore_index=True)

data["PARTY_CODE"] = data["PARTY_CODE"].str.strip()
data["PARTY_NAME"] = data["PARTY_NAME"].str.strip()

missing_code = (
    data["PARTY_CODE"].isna() | data["PARTY_CODE"].eq("")
)

missing_name = (
    data["PARTY_NAME"].isna() | data["PARTY_NAME"].eq("")
)

valid = data[~(missing_code | missing_name)]

names_per_code = valid.groupby("PARTY_CODE")["PARTY_NAME"].nunique()
codes_per_name = valid.groupby("PARTY_NAME")["PARTY_CODE"].nunique()

ambiguous_codes = names_per_code[names_per_code > 1]
ambiguous_names = codes_per_name[codes_per_name > 1]

safe_codes = names_per_code[names_per_code == 1].index
safe_names = codes_per_name[codes_per_name == 1].index

safe_pairs = valid[
    valid["PARTY_CODE"].isin(safe_codes)
    & valid["PARTY_NAME"].isin(safe_names)
][["PARTY_CODE", "PARTY_NAME"]].drop_duplicates()

print("Unambiguous one-to-one mappings:", len(safe_pairs))

print("\nFARMER IDENTIFIER CONSISTENCY CHECK")
print("=" * 45)

print("Procurement records:", len(data))
print("Records with missing party code:", int(missing_code.sum()))
print("Records with missing party name:", int(missing_name.sum()))
print("Codes linked to multiple names:", len(ambiguous_codes))
print("Names linked to multiple codes:", len(ambiguous_names))

print("Unique valid party codes:", valid["PARTY_CODE"].nunique())
print("Unique valid party names:", valid["PARTY_NAME"].nunique())

print("\nNo farmer names or codes displayed.")
print("Consistency check completed.")
