"""Checks that the project skeleton is wired correctly. Real tests arrive with each component."""
from pathlib import Path

import yaml

import ledger_risk

ROOT = Path(__file__).resolve().parents[1]


def test_package_imports():
    assert ledger_risk.__version__ == "0.1.0"


def test_expected_columns_match_published_schema():
    assert len(ledger_risk.EXPECTED_COLUMNS) == 19
    assert len(set(ledger_risk.EXPECTED_COLUMNS)) == 19


def test_bundle_config_is_valid_yaml_with_both_targets():
    config = yaml.safe_load((ROOT / "databricks.yml").read_text())
    assert set(config["targets"]) == {"dev", "prod"}
    assert config["targets"]["dev"]["mode"] == "development"


def test_job_points_at_an_existing_notebook():
    job = yaml.safe_load((ROOT / "resources" / "smoke_test.job.yml").read_text())
    task = job["resources"]["jobs"]["smoke_test"]["tasks"][0]
    notebook = (ROOT / "resources" / task["notebook_task"]["notebook_path"]).resolve()
    assert notebook.with_suffix(".py").exists()
