"""Reproducible tuning parameters and non-secret session metadata."""

from __future__ import annotations

from .config import AgentConfig

PROFILES = {
    "baseline": {"VAD_STOP_SECS": "0.2", "LLM_MAX_TOKENS": "300", "LLM_TEMPERATURE": "0.3"},
    "balanced": {"VAD_STOP_SECS": "0.6", "LLM_MAX_TOKENS": "200", "LLM_TEMPERATURE": "0.2"},
    "fast": {"VAD_STOP_SECS": "0.3", "LLM_MAX_TOKENS": "150", "LLM_TEMPERATURE": "0.2"},
}


def experiment_overrides(name: str) -> dict[str, str]:
    try:
        return dict(PROFILES[name])
    except KeyError:
        raise ValueError(f"Unknown experiment profile: {name}") from None


def session_metadata(cfg: AgentConfig, profile: str = "custom") -> dict[str, object]:
    # Explicit allowlist: never serialize config.api_keys, summary, or endpoint credentials.
    return {
        "behavior_version": "vi-aliases-v1",
        "profile": profile,
        "agent": cfg.agent_name,
        "stt_provider": cfg.stt_provider,
        "stt_model": cfg.model_for("stt"),
        "llm_provider": cfg.llm_provider,
        "llm_model": cfg.model_for("llm"),
        "llm_temperature": cfg.llm_temperature,
        "llm_max_tokens": cfg.llm_max_tokens,
        "tts_provider": cfg.tts_provider,
        "tts_model": cfg.model_for("tts"),
        "tts_voice": cfg.tts_voice,
        "tts_speed": cfg.tts_speed,
        "vad_stop_secs": cfg.vad_stop_secs,
        "vad_confidence": cfg.vad_confidence,
        "allow_interruptions": cfg.allow_interruptions,
        "user_idle_timeout": cfg.user_idle_timeout,
        "kb_top_k": cfg.kb_top_k,
        "kb_min_score": cfg.kb_min_score,
    }
