"""Ledger Risk Agent: journal entry testing on Databricks."""

__version__ = "0.1.0"

# Expected shape of the DIB General Ledger Data (Gronewald et al., 2026).
EXPECTED_COLUMNS = (
    "posting_id", "document_date", "posting_date", "entered_date", "gl_account", "gl_account_name",
    "amount", "cd_flag", "user", "tax_rate", "ref_id", "text",
    "promptly", "weekend", "nwh", "label", "marking", "top_n", "high_cash",
)
