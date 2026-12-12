"""Smoke test phần Pipecat: dựng service và context mà không cần mạng hay mic.

Fail ở đây thường do (1) đổi provider mà chưa cập nhật services.py, hoặc
(2) nâng version Pipecat làm đổi API.
"""

from __future__ import annotations

import pytest

from voice_agent.config import load_config
from voice_agent.prompts import build_system_prompt
from voice_agent.services import build_llm, build_stt, build_tts, build_vad
from voice_agent.tools import (
    GET_CLUB_INFO,
    SEARCH_KNOWLEDGE,
    club_tool_schema,
    knowledge_tool_schema,
    make_club_handler,
    make_knowledge_handler,
)


def test_bot_module_imports():
    import voice_agent.bot as bot

    assert callable(bot.bot)


@pytest.mark.parametrize(
    ("overrides", "stt_cls", "llm_cls", "tts_cls"),
    [
        ({}, "OpenAISTTService", "OpenAILLMService", "OpenAIRealtimeTTSService"),
        (
            {
                "LLM_PROVIDER": "anthropic",
                "ANTHROPIC_API_KEY": "sk-ant-test",
                "STT_PROVIDER": "deepgram",
                "DEEPGRAM_API_KEY": "dg-test",
                "STT_MODEL": "",
                "TTS_PROVIDER": "cartesia",
                "CARTESIA_API_KEY": "ck-test",
                "TTS_MODEL": "",
                "TTS_VOICE": "71a7ad14-091c-4e8e-a314-022ece01c121",
            },
            "DeepgramSTTService",
            "AnthropicLLMService",
            "CartesiaTTSService",
        ),
    ],
)
def test_service_factory(base_env, overrides, stt_cls, llm_cls, tts_cls):
    cfg = load_config({**base_env, **overrides})
    cfg.validate()
    assert type(build_stt(cfg)).__name__ == stt_cls
    assert type(build_llm(cfg, build_system_prompt(cfg))).__name__ == llm_cls
    assert type(build_tts(cfg)).__name__ == tts_cls
    assert build_vad(cfg) is not None


def test_openai_compatible_base_url(base_env):
    cfg = load_config({**base_env, "LLM_BASE_URL": "http://localhost:11434/v1"})
    llm = build_llm(cfg, "x")
    assert "localhost:11434" in str(llm._client.base_url)


def test_cartesia_stt_uses_vietnamese_and_configured_model(base_env):
    from pipecat.transcriptions.language import Language

    cfg = load_config({
        **base_env, "STT_PROVIDER": "cartesia", "CARTESIA_API_KEY": "ck-test",
        "STT_MODEL": "ink-whisper",
    })
    cfg.validate()
    stt = build_stt(cfg)
    assert type(stt).__name__ == "CartesiaSTTService"
    assert stt._settings.model == "ink-whisper"
    assert stt._settings.language == Language.VI


def test_cartesia_receives_configured_speech_speed(base_env):
    cfg = load_config({
        **base_env, "TTS_PROVIDER": "cartesia", "CARTESIA_API_KEY": "ck-test",
        "TTS_MODEL": "sonic-3.6", "TTS_VOICE": "097283b8-f785-42e2-bbf0-83738e0be65a",
        "TTS_SPEED": "1.2",
    })
    cfg.validate()
    tts = build_tts(cfg)
    assert tts._settings.generation_config.speed == 1.2


def test_cartesia_speed_outside_provider_range_rejected(base_env):
    from voice_agent.config import ConfigError

    cfg = load_config({
        **base_env, "TTS_PROVIDER": "cartesia", "CARTESIA_API_KEY": "ck-test",
        "TTS_VOICE": "097283b8-f785-42e2-bbf0-83738e0be65a", "TTS_SPEED": "0.3",
    })
    with pytest.raises(ConfigError, match="TTS_SPEED.*cartesia"):
        cfg.validate()


def test_tool_registers_on_llm(base_env):
    from voice_agent.knowledge import KnowledgeBase

    cfg = load_config(base_env)
    llm = build_llm(cfg, "x")
    kb = KnowledgeBase.from_file(cfg.knowledge_path)
    llm.register_function(SEARCH_KNOWLEDGE, make_knowledge_handler(kb, cfg))
    llm.register_function(GET_CLUB_INFO, make_club_handler())
    assert llm.has_function(SEARCH_KNOWLEDGE)
    assert llm.has_function(GET_CLUB_INFO)
    assert knowledge_tool_schema().name == SEARCH_KNOWLEDGE
    assert club_tool_schema().name == GET_CLUB_INFO


async def test_tool_handler_returns_result(base_env):
    from voice_agent.knowledge import KnowledgeBase

    cfg = load_config(base_env)
    kb = KnowledgeBase.from_file(cfg.knowledge_path)
    captured = {}

    class Params:
        arguments = {"query": "câu hỏi"}

        @staticmethod
        async def result_callback(result):
            captured.update(result)

    await make_knowledge_handler(kb, cfg)(Params())
    assert captured["found"] is True


def test_system_prompt_enforces_voice_and_grounding(base_env):
    prompt = build_system_prompt(load_config({**base_env, "AGENT_NAME": "Mai"}))
    assert "Mai" in prompt
    assert SEARCH_KNOWLEDGE in prompt
    assert GET_CLUB_INFO in prompt
    assert "markdown" in prompt
