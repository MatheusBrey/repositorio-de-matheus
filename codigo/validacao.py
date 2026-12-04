import re
from datetime import date


def so_digitos(texto):
    return re.sub(r"\D", "", texto)


def nome_valido(nome):
    return len(nome.split()) >= 2 and all(len(p) >= 2 for p in nome.split())


def email_valido(email):
    return re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]{2,}", email) is not None


def telefone_valido(telefone):
    return len(so_digitos(telefone)) in (10, 11)      # DDD + número


def endereco_valido(endereco):
    return len(endereco.strip()) >= 10 and any(c.isdigit() for c in endereco)


def senha_valida(senha):
    """Mínimo 6 caracteres; aceita letras, números e símbolos."""
    return len(senha) >= 6


def quantidade_valida(qtd):
    return qtd is not None and 1 <= qtd <= 50


def luhn(numero):
    soma = 0
    for i, d in enumerate(reversed(numero)):
        n = int(d)
        if i % 2 == 1:
            n = n * 2 - 9 if n > 4 else n * 2
        soma += n
    return soma % 10 == 0


def cartao_valido(numero):
    numero = so_digitos(numero)
    return 13 <= len(numero) <= 19 and luhn(numero)


def validade_valida(texto):
    m = re.fullmatch(r"(0[1-9]|1[0-2])/(\d{2})", texto.strip())
    if not m:
        return False
    mes, ano = int(m.group(1)), 2000 + int(m.group(2))
    hoje = date.today()
    return (ano, mes) >= (hoje.year, hoje.month)


def cvv_valido(cvv):
    return re.fullmatch(r"\d{3,4}", cvv) is not None
