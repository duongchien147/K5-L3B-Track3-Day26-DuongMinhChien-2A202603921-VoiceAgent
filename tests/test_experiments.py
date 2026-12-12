from __future__ import annotations

import argparse

import pytest

from voice_agent.cli import build_parser, cmd_run


def test_run_parser_supports_three_profiles():
    parser = build_parser()
    for name in ("baseline", "balanced", "fast"):
        assert parser.parse_args(["run", "--profile", name]).profile == name
    assert parser.parse_args(["run"]).profile is None


def test_experiment_profiles_are_distinct_and_do_not_override_credentials():
    from voice_agent.experiments import experiment_overrides

    profiles = [experiment_overrides(name) for name in ("baseline", "balanced", "fast")]
    assert len({tuple(sorted(p.items())) for p in profiles}) == 3
    assert [p["VAD_STOP_SECS"] for p in profiles] == ["0.2", "0.6", "0.3"]
    assert all(not any("KEY" in key or "PROVIDER" in key for key in p) for p in profiles)
    with pytest.raises(ValueError):
        experiment_overrides("typo")


def test_run_profile_overrides_child_env_without_modifying_parent(base_env, monkeypatch):
    from voice_agent import cli
    from voice_agent.config import load_config

    monkeypatch.setenv("VAD_STOP_SECS", "1.1")
    monkeypatch.setattr(cli, "load_config", lambda: load_config(base_env))
    captured = {}

    def child(cmd, env):
        captured.update(env)
        return 0

    monkeypatch.setattr(cli.subprocess, "call", child)
    args = argparse.Namespace(host="localhost", port=7860, profile="balanced")
    assert cmd_run(args) == 0
    assert captured["VAD_STOP_SECS"] == "0.6"
    assert captured["VOICE_AGENT_PROFILE"] == "balanced"
    import os

    assert os.environ["VAD_STOP_SECS"] == "1.1"


def test_session_metadata_excludes_secrets(base_env):
    from voice_agent.config import load_config
    from voice_agent.experiments import session_metadata

    cfg = load_config(base_env)
    metadata = session_metadata(cfg, profile="baseline")
    assert metadata["profile"] == "baseline"
    assert metadata["vad_stop_secs"] == cfg.vad_stop_secs
    assert metadata["llm_model"] == cfg.model_for("llm")
    assert cfg.api_key("openai") not in str(metadata)
    assert not any("key" in key.lower() for key in metadata)
