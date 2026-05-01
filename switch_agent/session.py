import threading
import config

_ativa = False
_timer = None
_lock  = threading.Lock()


def is_ativa() -> bool:
    return _ativa


def _encerrar():
    global _ativa, _timer
    with _lock:
        _ativa = False
        _timer = None
    print("\n⏹️  Sessão encerrada (timeout). Bata palmas para ativar.\n")


def iniciar_ou_renovar():
    global _ativa, _timer
    with _lock:
        _ativa = True
        if _timer is not None:
            _timer.cancel()
        _timer = threading.Timer(config.JANELA_ATIVA, _encerrar)
        _timer.daemon = True
        _timer.start()


def cancelar():
    global _timer
    if _timer:
        _timer.cancel()
