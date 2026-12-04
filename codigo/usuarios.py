import hashlib
import hmac
import secrets
import sqlite3

import validacao as v
from utils import pausa, limpar, ler_senha


# ---------- Senha com hash (PBKDF2 + salt aleatório) ----------
def gerar_hash(senha):
    sal = secrets.token_bytes(16)
    h = hashlib.pbkdf2_hmac("sha256", senha.encode(), sal, 200_000)
    return sal.hex() + "$" + h.hex()


def conferir_senha(senha, guardado):
    sal_hex, h_hex = guardado.split("$")
    h = hashlib.pbkdf2_hmac("sha256", senha.encode(), bytes.fromhex(sal_hex), 200_000)
    return hmac.compare_digest(h.hex(), h_hex)


# ---------- Campo com validação ----------
def pedir(texto, valido, erro):
    while True:
        valor = input(texto).strip()
        if valido(valor):
            return valor
        print(erro)


def cadastrar(con):
    limpar()
    print("--Cadastro--")
    nome = pedir("  nome completo: ", v.nome_valido, "  Informe nome e sobrenome.")
    email = pedir("  email: ", v.email_valido, "  Email inválido.").lower()
    if con.execute("SELECT 1 FROM usuarios WHERE email = ?", (email,)).fetchone():
        print("Esse email já está cadastrado")
        pausa()
        return
    telefone = pedir("  telefone (com DDD): ", v.telefone_valido, "  Telefone inválido.")
    endereco = pedir("  endereço (rua, número, bairro): ", v.endereco_valido,
                     "  Endereço incompleto (inclua o número).")

    print("  A senha precisa de 6+ caracteres (letras, números e símbolos).")
    while True:
        senha = ler_senha("  senha: ")
        if not v.senha_valida(senha):
            print("  Senha muito curta.")
            continue
        if ler_senha("  repita a senha: ") != senha:
            print("  As senhas não coincidem.")
            continue
        break

    try:
        with con:
            con.execute(
                "INSERT INTO usuarios (nome, email, telefone, endereco, senha_hash) VALUES (?,?,?,?,?)",
                (nome, email, v.so_digitos(telefone), endereco, gerar_hash(senha)))
    except sqlite3.IntegrityError:
        print("Esse email já está cadastrado")
        pausa()
        return
    print("Cadastro completo!")
    pausa()


def entrar(con):
    limpar()
    print("--Entrar--")
    email = input("  email: ").strip().lower()
    senha = ler_senha("  senha: ")
    linha = con.execute("SELECT * FROM usuarios WHERE email = ?", (email,)).fetchone()
    if linha and conferir_senha(senha, linha["senha_hash"]):
        print("Login realizado!")
        pausa()
        return linha["id"]
    print("Email ou senha incorretos")
    pausa()
    return None


def formatar_telefone(t):
    return f"({t[:2]}) {t[2:-4]}-{t[-4:]}"


def meus_dados(con, usuario_id):
    u = con.execute("SELECT * FROM usuarios WHERE id = ?", (usuario_id,)).fetchone()
    limpar()
    print("--Meus dados--")
    print(f"  Nome:     {u['nome']}")
    print(f"  Email:    {u['email']}")
    print(f"  Telefone: {formatar_telefone(u['telefone'])}")
    print(f"  Endereço: {u['endereco']}")
    pausa()
