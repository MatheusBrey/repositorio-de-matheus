import os
from getpass import getpass


def limpar():
    os.system("cls" if os.name == "nt" else "clear")


def pausa():
    input("\nEnter para continuar...")


def real(valor):
    return f"R$ {valor:.2f}".replace(".", ",")


def ler_numero(texto):
    valor = input(texto).strip()
    return int(valor) if valor.isdigit() else None


def ler_senha(texto):
    """Esconde a digitação; se o terminal não permitir, usa input normal."""
    try:
        return getpass(texto)
    except Exception:
        return input(texto)
