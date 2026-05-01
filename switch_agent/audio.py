import numpy as np
import sounddevice as sd
import config


def gravar() -> np.ndarray:
    print("🎙️  Ouvindo comando... (fale agora)")
    frames = int(config.SAMPLE_RATE * config.RECORD_SECONDS)
    audio  = sd.rec(frames, samplerate=config.SAMPLE_RATE, channels=1, dtype="float32")
    sd.wait()
    return audio.flatten()
