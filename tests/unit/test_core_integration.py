from pathlib import Path
import sysconfig

from harness import drop_review, ldf_compare, triangle_markdown
from reserving_studio_core import AgentReserving, AgentTriangle
import reserving_studio_core
from source.config_manager import ConfigManager


def test_harness_uses_installed_core_agent_policy():
    package_file = reserving_studio_core.__file__
    assert package_file is not None
    assert Path(package_file).resolve().is_relative_to(
        Path(sysconfig.get_path("purelib")).resolve()
    )
    assert drop_review.Reserving is AgentReserving
    assert ldf_compare.Reserving is AgentReserving
    assert triangle_markdown.Triangle is AgentTriangle


def test_agent_config_preserves_segment_memory(tmp_path):
    config = ConfigManager({
        "paths": {key: f"{tmp_path / key}/" for key in ("results", "plots", "data", "sessions")},
        "last date": "December 2006",
        "segment": "test",
    })
    config.save_ai_segment_memory({"review": "pending"})
    assert config.load_ai_segment_memory()["review"] == "pending"
