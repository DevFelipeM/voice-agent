import json
import os

_path = os.path.join(os.path.dirname(__file__), "config.json")

with open(_path, "r", encoding="utf-8") as _f:
    _cfg = json.load(_f)

THRESHOLD      = _cfg["threshold"]
SAMPLE_RATE    = _cfg["sample_rate"]
BLOCK_SIZE     = _cfg["block_size"]
COOLDOWN       = _cfg["cooldown"]
RECORD_SECONDS = _cfg["record_seconds"]
JANELA_ATIVA   = _cfg["janela_ativa"]
WHISPER_MODEL  = _cfg["whisper_model"]
LANGUAGE       = _cfg["language"]
PALAVRAS_CAIXA = _cfg["palavras_caixa"]
PALAVRAS_FONE  = _cfg["palavras_fone"]
ACOES          = _cfg["acoes"]
SCRIPT_DIR     = os.path.dirname(__file__)
