"""
Assistente de Voz por Palmas — Whisper local (sem API, sem internet)
Fluxo: Palma → Janela ativa → Grava voz → Whisper transcreve → Executa → Renova janela

Instalação:
    pip install sounddevice numpy openai-whisper
    ffmpeg: https://ffmpeg.org/download.html  (adicione ao PATH do Windows)

Uso:
    python switch_agent/main.py        (a partir de VoiceAgent)
    python main.py                     (de dentro de switch_agent)
"""

import sys
import os

# Garante que os módulos do pacote sejam encontrados independente de onde o script é chamado
sys.path.insert(0, os.path.dirname(__file__))

import time
import threading

import numpy as np
import sounddevice as sd

import config
import session
import audio
import transcriber
import commander

_last_clap   = 0
_processando = False


def _pipeline():
    global _processando
    try:
        raw   = audio.gravar()
        texto = transcriber.transcrever(raw)

        if texto:
            acao     = commander.interpretar(texto)
            print(f"✅ Ação identificada: {acao}")
            executou = commander.executar(acao)

            if executou:
                print(f"🔄 Sessão renovada por {config.JANELA_ATIVA:.0f}s. Pode falar outro comando!")
                session.iniciar_ou_renovar()
    finally:
        _processando = False
        if session.is_ativa():
            print("👂 Aguardando comando...\n")


def _loop_sessao():
    global _processando
    print(f"✅ Sessão iniciada! ({config.JANELA_ATIVA:.0f}s de inatividade para encerrar)")
    print("👂 Aguardando comando...\n")

    while session.is_ativa():
        if not _processando:
            _processando = True
            t = threading.Thread(target=_pipeline, daemon=True)
            t.start()
            t.join()
        time.sleep(0.1)


def _audio_callback(indata, frames, time_info, status):
    global _last_clap

    if session.is_ativa():
        return

    volume = np.max(np.abs(indata))
    now    = time.time()

    if volume > config.THRESHOLD and (now - _last_clap) > config.COOLDOWN:
        _last_clap = now
        print("👏 Palma detectada!")
        session.iniciar_ou_renovar()
        threading.Thread(target=_loop_sessao, daemon=True).start()


def main():
    print("=" * 50)
    print("  Assistente de Voz por Palmas — Whisper")
    print("=" * 50)
    print(f"  Sensibilidade  : {config.THRESHOLD}")
    print(f"  Janela ativa   : {config.JANELA_ATIVA}s")
    print(f"  Modelo Whisper : {config.WHISPER_MODEL}")
    print(f"  Pasta          : {config.SCRIPT_DIR}")
    print("=" * 50)

    transcriber.carregar()

    print("\n  Comandos reconhecidos:")
    print(f"  🔊 Caixa  → {config.PALAVRAS_CAIXA[:3]} ...")
    print(f"  🎧 Fone   → {config.PALAVRAS_FONE[:3]} ...")
    print("=" * 50)
    print("\n👂 Aguardando palmas... (Ctrl+C para sair)\n")

    with sd.InputStream(
        samplerate=config.SAMPLE_RATE,
        blocksize=config.BLOCK_SIZE,
        channels=1,
        callback=_audio_callback,
    ):
        while True:
            time.sleep(0.1)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        session.cancelar()
        print("\n👋 Encerrado.")
