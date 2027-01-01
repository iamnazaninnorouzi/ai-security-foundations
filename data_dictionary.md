# Data Dictionary

- `id`: Unique narrative identifier. No duplicates.
- `year`: Complaint year. Allowed values: 2023, 2024, 2025.
- `narrative`: Full complaint narrative text.
- `urgency`: 1 if urgency is present, otherwise 0.
- `secrecy`: 1 if secrecy is present, otherwise 0.
- `authority`: 1 if authority impersonation or authority pressure is present, otherwise 0.
- `guaranteed_return`: 1 if a guaranteed or unrealistic return is promised, otherwise 0.
- `trust_building`: 1 if trust-building is present, otherwise 0.
- `credential_theft`: 1 if credentials or sensitive identifiers are requested, otherwise 0.
- `payment_channel`: Allowed values are `bank_transfer`, `wire`, `crypto`, `gift_card`, `cash_app`, `zelle`, `other`, and `unknown`.
- `impersonated_actor`: The actor the scammer claimed to be, or `unknown` when the narrative does not say.
- `coder_note`: Short coding note, uncertainty, or practice marker.

`unknown` means the narrative does not provide the information. It does not mean the coder guessed or failed.