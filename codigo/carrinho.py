from cardapio import buscar, subtotal
from utils import limpar, pausa, real

TAXA = 6
FRETE_GRATIS = 60
MINIMO = 20


def taxa(con, carrinho):
    return 0 if subtotal(con, carrinho) >= FRETE_GRATIS else TAXA


def mostrar_resumo(con, carrinho):
    for i, q in carrinho.items():
        p = buscar(con, i)
        print(f"  {i:>2} - {q}x {p['nome']:<22} {real(p['preco'] * q)}")
    t = taxa(con, carrinho)
    sub = subtotal(con, carrinho)
    print(f"\n  Subtotal: {real(sub)}")
    print(f"  Entrega:  {real(t) if t else 'Grátis'}")
    print(f"  Total:    {real(sub + t)}")


def ver_carrinho(con, carrinho):
    while True:
        limpar()
        print("--Seu carrinho--")
        if not carrinho:
            print("  Carrinho vazio")
            pausa()
            return
        mostrar_resumo(con, carrinho)
        print("\n  +número aumenta, -número diminui (ex: +3, -3). 0 para voltar.")
        cmd = input("  comando: ").strip()
        if cmd == "0":
            return
        if len(cmd) >= 2 and cmd[0] in "+-" and cmd[1:].isdigit():
            prato_id = int(cmd[1:])
            if prato_id in carrinho:
                carrinho[prato_id] += 1 if cmd[0] == "+" else -1
                if carrinho[prato_id] <= 0:
                    del carrinho[prato_id]
                elif carrinho[prato_id] > 50:
                    carrinho[prato_id] = 50
                continue
        print("Comando inválido")
        pausa()
