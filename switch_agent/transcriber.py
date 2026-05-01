import os
import tempfile
import wave

import numpy as np
import whisper

import config

_model = None


def carregar():
    global _model
    print(f"  Carregando Whisper '{config.WHISPER_MODEL}'", end="", flush=True)
    _model = whisper.load_model(config.WHISPER_MODEL)
    print(" ✅")


def transcrever(audio: np.ndarray) -> str | None:
    audio = audio.astype(np.float32)

    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp:
        tmp_path = tmp.name

    with wave.open(tmp_path, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(config.SAMPLE_RATE)
        wf.writeframes((audio * 32767).astype(np.int16).tobytes())

    try:
        result = _model.transcribe(tmp_path, language=config.LANGUAGE, fp16=False)
        texto  = result["text"].strip()
        if texto:
            print(f"📝 Você disse: \"{texto}\"")
            return texto
        print("❓ Não entendi. Tente novamente.")
        return None
    except Exception as e:
        print(f"❌ Erro na transcrição: {e}")
        return None
    finally:
        os.unlink(tmp_path)
