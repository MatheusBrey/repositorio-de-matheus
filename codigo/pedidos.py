import random
import time

import carrinho as cart
import pagamento
import validacao as v
from cardapio import buscar, subtotal
from utils import limpar, pausa, real, ler_numero

# Para demonstração, 1 "minuto" do pedido dura 1 segundo. Use 60 em produção.
SEGUNDOS_POR_MINUTO = 1


# ---------- Tempo e status ----------
def estimar(qtd_itens):
    """Preparo cresce com a quantidade de itens; entrega varia um pouco."""
    prep = min(40, 15 + 2 * qtd_itens)
    entrega = random.randint(12, 20)
    return prep, entrega


def minutos_decorridos(p):
    return (time.time() - p["criado_em"]) / SEGUNDOS_POR_MINUTO


def status(p):
    """(etapa, texto). Etapas: 0 recebido, 1 preparo, 2 em entrega, 3 entregue, -1 cancelado."""
    if p["cancelado"]:
        return -1, "Cancelado"
    m = minutos_decorridos(p)
    if m < 2:
        return 0, "Pedido recebido pela Cantina do Zé"
    if m < p["prep_min"]:
        return 1, "Em preparo na cozinha"
    if m < p["prep_min"] + p["entrega_min"]:
        return 2, "Saiu para entrega"
    return 3, "Entregue. Bom apetite!"


def previsao(p):
    etapa, _ = status(p)
    if etapa in (-1, 3):
        return "-"
    restante = p["prep_min"] + p["entrega_min"] - minutos_decorridos(p)
    faixa = max(1, round(restante))
    return f"{faixa} a {faixa + 5} min"


def pode_cancelar(p):
    return status(p)[0] in (0, 1)


# ---------- Finalizar ----------
def finalizar(con, carrinho, usuario_id):
    limpar()
    if subtotal(con, carrinho) < cart.MINIMO:
        print(f"Pedido mínimo: {real(cart.MINIMO)}")
        pausa()
        return

    print("--Finalizar pedido--")
    cart.mostrar_resumo(con, carrinho)
    taxa = cart.taxa(con, carrinho)
    sub = subtotal(con, carrinho)
    total = sub + taxa

    u = con.execute("SELECT * FROM usuarios WHERE id = ?", (usuario_id,)).fetchone()
    print("\n--Entrega--")
    print(f"  Endereço cadastrado: {u['endereco']}")
    endereco = u["endereco"]
    if input("  Entregar nesse endereço? (s/n): ").strip().lower() != "s":
        endereco = input("  novo endereço (rua, número, bairro): ").strip()
        if not v.endereco_valido(endereco):
            print("Endereço incompleto (inclua o número)")
            pausa()
            return
    telefone = u["telefone"]

    forma = pagamento.pagar(total)
    if forma is None:
        print("\nPagamento não concluído. Pedido cancelado.")
        pausa()
        return

    qtd_itens = sum(carrinho.values())
    prep, ent = estimar(qtd_itens)
    with con:   # transação: ou grava tudo, ou nada
        cur = con.execute(
            """INSERT INTO pedidos (usuario_id, endereco, telefone, pagamento, subtotal, taxa,
                                    total, criado_em, prep_min, entrega_min, entregador)
               VALUES (?,?,?,?,?,?,?,?,?,?,?)""",
            (usuario_id, endereco, telefone, forma, sub, taxa, total, time.time(), prep, ent,
             random.choice(["Carlos", "Marina", "Rafael", "Júlia"])))
        num = cur.lastrowid
        for prato_id, q in carrinho.items():
            p = buscar(con, prato_id)     # preço sempre vindo do banco
            con.execute(
                "INSERT INTO itens_pedido (pedido_id, prato_id, nome_prato, preco_unitario, quantidade) "
                "VALUES (?,?,?,?,?)", (num, prato_id, p["nome"], p["preco"], q))
    carrinho.clear()
    print(f"\nPedido #{num} confirmado!")
    pausa()
    acompanhar(con, num)


# ---------- Acompanhar / cancelar ----------
def mostrar_pedido(con, p):
    etapa, texto = status(p)
    print(f"--Pedido #{p['id']}--")
    print(f"  Status:     {texto}")
    print(f"  Previsão:   {previsao(p)}")
    print(f"  Entregador: {p['entregador']}")
    print(f"  Destino:    {p['endereco']}")
    print(f"  Total:      {real(p['total'])} ({p['pagamento']})\n")
    for it in con.execute("SELECT * FROM itens_pedido WHERE pedido_id = ?", (p["id"],)):
        print(f"    - {it['quantidade']}x {it['nome_prato']}")
    print()
    if etapa == -1:
        print("  [ Pedido cancelado ]")
        return
    nomes = ["Pedido recebido", "Em preparo", "Saiu para entrega", "Entregue"]
    for j, n in enumerate(nomes):
        print(f"  {'[x]' if j <= etapa else '[ ]'} {n}")


def acompanhar(con, pedido_id):
    while True:
        p = con.execute("SELECT * FROM pedidos WHERE id = ?", (pedido_id,)).fetchone()
        limpar()
        mostrar_pedido(con, p)
        opcoes = "  Enter = atualizar | 0 = voltar"
        if pode_cancelar(p):
            opcoes += " | c = cancelar pedido"
        cmd = input(f"\n{opcoes}\n  ").strip().lower()
        if cmd == "0":
            return
        if cmd == "c":
            p = con.execute("SELECT * FROM pedidos WHERE id = ?", (pedido_id,)).fetchone()
            if not pode_cancelar(p):
                print("Esse pedido já saiu para entrega e não pode ser cancelado.")
                pausa()
            elif input("  Confirmar cancelamento? (s/n): ").strip().lower() == "s":
                with con:
                    con.execute("UPDATE pedidos SET cancelado = 1 WHERE id = ?", (pedido_id,))
                print("Pedido cancelado.")
                pausa()


def meus_pedidos(con, usuario_id):
    while True:
        limpar()
        print("--Meus pedidos--")
        lista = con.execute("SELECT * FROM pedidos WHERE usuario_id = ? ORDER BY id DESC",
                            (usuario_id,)).fetchall()
        if not lista:
            print("  Você ainda não fez pedidos")
            pausa()
            return
        for p in lista:
            print(f"  #{p['id']:<5} {real(p['total']):>10} | {status(p)[1]}")
        print("\n  Digite o número do pedido para ver detalhes/cancelar (0 para voltar)")
        n = ler_numero("  pedido: ")
        if n == 0:
            return
        if n in [p["id"] for p in lista]:
            acompanhar(con, n)
        else:
            print("Pedido inválido")
            pausa()
