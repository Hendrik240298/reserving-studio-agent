"""Pin Agent's pre-extraction policy against its actual quarterly input and workflow."""

import json
from pathlib import Path

import numpy as np
import pytest

from harness.drop_review import analyze_drop_effects
from source.claims_collection import ClaimsCollection
from source.config_manager import ConfigManager
from source.input_loader import load_inputs_from_config
from source.premium_repository import PremiumRepository
from source.reserving import Reserving
from source.triangle import Triangle

ROOT = Path(__file__).resolve().parents[2]
FIXTURE = ROOT / "tests/fixtures/core"


@pytest.fixture(scope="module")
def triangle():
    config = ConfigManager.from_yaml(ROOT / "examples/config_quarterly.yml")
    claims, premium = load_inputs_from_config(config, repo_root=ROOT)
    return Triangle.from_claims(
        ClaimsCollection(claims, values_are_cumulative=claims.attrs["values_are_cumulative"]),
        PremiumRepository.from_dataframe(config, premium),
    )


def assert_frozen_frame(actual, frozen):
    assert list(map(str, actual.index)) == frozen["index"]
    assert list(map(str, actual.columns)) == frozen["columns"]
    for column, values in zip(actual.columns, zip(*frozen["values"]), strict=True):
        if column == "selected_method":
            assert tuple(actual[column]) == values
        else:
            np.testing.assert_allclose(
                actual[column], np.asarray(values, dtype=float),
                rtol=1e-10, atol=1e-8, equal_nan=True,
            )


def test_drop_review_preserves_candidates_and_ultimates(triangle):
    expected = json.loads((FIXTURE / "agent_quarterly_policy.json").read_text())
    drops = json.loads((FIXTURE / "quarterly_drops.json").read_text())
    actual = analyze_drop_effects(triangle, candidate_limit=5)
    assert actual["drops"] == list(map(tuple, drops))
    assert_frozen_frame(actual["baseline_results"], expected["baseline"]["results"])
    assert_frozen_frame(actual["drop_results"], expected["excluded"]["results"])


@pytest.mark.parametrize("scenario", ["baseline", "excluded"])
def test_agent_tail_factors(triangle, scenario):
    drops = json.loads((FIXTURE / "quarterly_drops.json").read_text())
    model = Reserving(triangle)
    model.set_development(drop=list(map(tuple, drops)) if scenario == "excluded" else None)
    model.set_tail()
    model.set_bornhuetter_ferguson()
    model.reserve()
    expected = json.loads((FIXTURE / "agent_quarterly_policy.json").read_text())[scenario]
    tail = model.result.named_steps.tail
    assert_frozen_frame(tail.ldf_["incurred"].to_frame(), expected["ldf"])
    assert_frozen_frame(tail.cdf_["incurred"].to_frame(), expected["cdf"])
