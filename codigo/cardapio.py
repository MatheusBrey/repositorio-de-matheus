import validacao as v
from utils import limpar, pausa, real, ler_numero


def buscar(con, prato_id):
    return con.execute("SELECT * FROM pratos WHERE id = ?", (prato_id,)).fetchone()


def categorias(con):
    return [r[0] for r in con.execute("SELECT categoria FROM pratos GROUP BY categoria ORDER BY MIN(id)")]


def subtotal(con, carrinho):
    return sum(buscar(con, i)["preco"] * q for i, q in carrinho.items())


def mostrar_prato(p):
    print(f"  {p['id']:>2} {p['imagem']}  {p['nome']:<22} {real(p['preco'])}")
    print(f"        {p['descricao']}")


def ver_cardapio(con, carrinho):
    cats = ["Todos"] + categorias(con)
    limpar()
    print("--Cardápio: Cantina do Zé--")
    for n, c in enumerate(cats, start=1):
        print(f"  {n}-{c}")
    escolha = ler_numero("  categoria: ")
    if escolha is None or not 1 <= escolha <= len(cats):
        print("Inválido")
        pausa()
        return
    cat = cats[escolha - 1]

    while True:
        limpar()
        print(f"--{cat}--")
        for p in con.execute("SELECT * FROM pratos ORDER BY id"):
            if cat == "Todos" or p["categoria"] == cat:
                mostrar_prato(p)
        print("\n  Digite o número do prato (0 para voltar)")
        prato_id = ler_numero("  prato: ")
        if prato_id == 0:
            return
        prato = buscar(con, prato_id) if prato_id else None
        if prato is None:
            print("Prato inválido")
            pausa()
            continue
        qtd = ler_numero("  quantidade: ")
        if not v.quantidade_valida(qtd):
            print("Quantidade inválida (1 a 50)")
            pausa()
            continue
        carrinho[prato["id"]] = min(50, carrinho.get(prato["id"], 0) + qtd)
        print(f"{qtd}x {prato['nome']} adicionado(s)!")
        pausa()
