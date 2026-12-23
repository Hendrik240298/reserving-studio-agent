"""Agent-specific options layered over Core input configuration."""

from datetime import datetime, timezone
import logging
import os
from pathlib import Path
import re

import yaml

from reserving_studio_core import ConfigManager as CoreConfigManager


class ConfigManager(CoreConfigManager):
    def is_ai_chat_logging_enabled(self) -> bool:
        ai_config = self._config.get("ai", {})
        if not isinstance(ai_config, dict):
            return False
        chat_logging = ai_config.get("chat_logging", {})
        if not isinstance(chat_logging, dict):
            return False
        return bool(chat_logging.get("enabled", False))

    def get_ai_chat_logging_path(self) -> Path:
        ai_config = self._config.get("ai", {})
        if not isinstance(ai_config, dict):
            return Path("chats")
        chat_logging = ai_config.get("chat_logging", {})
        if not isinstance(chat_logging, dict):
            return Path("chats")
        raw_path = str(chat_logging.get("path", "chats")).strip() or "chats"
        return Path(raw_path)

    def get_ai_final_report_path(self) -> Path:
        ai_config = self._config.get("ai", {})
        if not isinstance(ai_config, dict):
            return Path("harness/artifacts/final_reports")
        final_reports = ai_config.get("final_reports")
        if not isinstance(final_reports, dict):
            final_reports = ai_config.get("conversation_packets", {})
        if not isinstance(final_reports, dict):
            return Path("harness/artifacts/final_reports")
        raw_path = str(
            final_reports.get("path", "harness/artifacts/final_reports")
        ).strip() or "harness/artifacts/final_reports"
        return Path(raw_path)

    def _ai_segment_memory_path(self, segment: str | None = None) -> Path:
        target_segment = str(segment or self._segment).strip() or self._segment
        safe_segment = re.sub(r"[^A-Za-z0-9_\-]", "_", target_segment)
        return Path(self._SESSIONS) / "ai_memory" / f"{safe_segment}.yml"

    def load_ai_segment_memory(self, segment: str | None = None) -> dict:
        with self._SESSION_LOCK:
            memory_path = self._ai_segment_memory_path(segment)
            if not memory_path.exists():
                return {}
            try:
                with memory_path.open("r") as f:
                    payload = yaml.safe_load(f) or {}
            except yaml.YAMLError as exc:
                logging.error(
                    "Failed to parse AI segment memory YAML at %s: %s",
                    memory_path,
                    exc,
                )
                return {}
            if not isinstance(payload, dict):
                return {}
            return payload

    def save_ai_segment_memory(
        self,
        data: dict,
        *,
        segment: str | None = None,
    ) -> None:
        with self._SESSION_LOCK:
            memory_path = self._ai_segment_memory_path(segment)
            memory_path.parent.mkdir(parents=True, exist_ok=True)
            payload = data.copy()
            payload.setdefault("segment_id", str(segment or self._segment))
            payload["updated_at"] = (
                datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
            )
            tmp_path = memory_path.with_suffix(memory_path.suffix + ".tmp")
            with tmp_path.open("w") as f:
                yaml.safe_dump(payload, f, sort_keys=False)
                f.flush()
                os.fsync(f.fileno())
            tmp_path.replace(memory_path)
