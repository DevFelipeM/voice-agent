import os
import subprocess
import config


def interpretar(texto: str) -> str:
    t = texto.lower()

    for palavra in config.PALAVRAS_CAIXA:
        if palavra in t:
            return "trocar_para_caixa"

    for palavra in config.PALAVRAS_FONE:
        if palavra in t:
            return "trocar_para_fone"

    return "nenhuma"


def executar(acao: str) -> bool:
    bat = config.ACOES.get(acao)

    if bat is None:
        print("🤷 Comando não reconhecido. Tente: 'caixa' ou 'fone'")
        return False

    bat_path = os.path.join(config.SCRIPT_DIR, bat)

    if not os.path.exists(bat_path):
        print(f"⚠️  Arquivo não encontrado: {bat_path}")
        return False

    print(f"⚙️  Executando: {bat}")
    subprocess.Popen(bat_path, shell=True)
    return True
