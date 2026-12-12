"""Online provider smoke test with SYNTHETIC speech, not a microphone evaluation.

Uses the configured Cartesia key and voice. Audio stays in memory. This makes
small billable TTS/STT requests and must not be reported as a human voice test.
"""

from __future__ import annotations

import asyncio
import io
import json
import wave
from urllib.parse import urlencode

import httpx
from websockets.asyncio.client import connect

from voice_agent.config import load_config
from voice_agent.knowledge import normalize


async def main() -> None:
    cfg = load_config()
    headers = {"X-API-Key": cfg.api_key("cartesia"), "Cartesia-Version": "2026-03-01"}
    text = "Xin chào, tôi muốn hỏi địa chỉ câu lạc bộ Xuân Diệu."
    async with httpx.AsyncClient(timeout=40) as client:
        audio = await client.post(
            "https://api.cartesia.ai/tts/bytes", headers=headers,
            json={
                "model_id": cfg.model_for("tts"), "transcript": text, "language": "vi",
                "voice": {"mode": "id", "id": cfg.tts_voice},
                "output_format": {
                    "container": "wav", "encoding": "pcm_s16le", "sample_rate": 16000,
                },
            },
        )
        print(f"Synthetic TTS: HTTP {audio.status_code}")
        audio.raise_for_status()
        batch = await client.post(
            "https://api.cartesia.ai/stt", headers=headers,
            data={"model": "ink-whisper", "language": "vi"},
            files={"file": ("synthetic-smoke.wav", audio.content, "audio/wav")},
        )
        print(f"Batch STT: HTTP {batch.status_code}")
        batch.raise_for_status()
        print("Batch transcript:", batch.json().get("text"))

    with wave.open(io.BytesIO(audio.content), "rb") as wav:
        if wav.getframerate() != 16000 or wav.getsampwidth() != 2 or wav.getnchannels() != 1:
            raise RuntimeError("Synthetic sample is not 16 kHz mono PCM16")
        pcm = wav.readframes(wav.getnframes())
    query = urlencode({
        "model": "ink-whisper", "language": "vi", "encoding": "pcm_s16le",
        "sample_rate": "16000",
    })
    async with connect(
        "wss://api.cartesia.ai/stt/websocket?" + query,
        additional_headers=headers, open_timeout=15,
    ) as socket:
        print("Streaming STT: connected")
        # Match microphone pacing so finalize cannot overtake buffered ASR audio.
        for offset in range(0, len(pcm), 3200):
            await socket.send(pcm[offset:offset + 3200])
            await asyncio.sleep(0.1)
        await socket.send(bytes(32000))  # One second of trailing silence.
        await asyncio.sleep(1.0)
        await socket.send("finalize")
        final_segments = []
        async with asyncio.timeout(20):
            async for raw in socket:
                message = json.loads(raw)
                if message.get("type") == "error":
                    raise RuntimeError("Cartesia streaming STT returned an error")
                if message.get("type") == "transcript":
                    print("Streaming transcript:", message.get("text"))
                    if message.get("is_final"):
                        if not message.get("text", "").strip():
                            raise RuntimeError("Empty final transcript")
                        final_segments.append(message["text"].strip())
                        if normalize(text) in normalize(" ".join(final_segments)):
                            await socket.send("done")
                            break
        if normalize(text) not in normalize(" ".join(final_segments)):
            raise RuntimeError("Streaming STT did not return the full synthetic sentence")
        print("Synthetic streaming smoke test completed; no microphone used.")


if __name__ == "__main__":
    asyncio.run(main())
