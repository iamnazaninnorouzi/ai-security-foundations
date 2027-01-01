import pandas as pd

TACTICS = [
    "urgency",
    "secrecy",
    "authority",
    "guaranteed_return",
    "trust_building",
    "credential_theft",
]

ALLOWED_CHANNELS = {
    "bank_transfer",
    "wire",
    "crypto",
    "gift_card",
    "cash_app",
    "zelle",
    "other",
    "unknoun",
}

sheet = pd.read_csv("coding_sheet_template.csv")
problems = []

if sheet["id"].duplicated().any():
    problems.append("duplicate id found")

for tactic in TACTICS:
    bad = sheet[~sheet[tactic].isin([0, 1])]
    if len(bad) > 0:
        problems.append(
            f"{tactic}: values outside 0/1 in rows {bad['id'].tolist()}"

        )

bad_channel = sheet[~sheet["payment_channel"].isin(ALLOWED_CHANNELS)]
if len(bad_channel) > 0:
    problems.append(
        f"payment_channel not allowed: {bad_channel['payment_channel'].tolist()}"
    )
print("problems:", problems if problems else "none")