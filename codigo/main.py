import cardapio
import carrinho as cart
import pedidos
import usuarios
from db import conectar
from utils import limpar, pausa, real


def loja(con, usuario_id):
    nome = con.execute("SELECT nome FROM usuarios WHERE id = ?", (usuario_id,)).fetchone()["nome"]
    carrinho = {}
    while True:
        limpar()
        print(f"--Cantina do Zé-- (olá, {nome.split()[0]})")
        print(f"  Taxa {real(cart.TAXA)} | Grátis acima de {real(cart.FRETE_GRATIS)} | Mínimo {real(cart.MINIMO)}\n")
        qtd = sum(carrinho.values())
        print("  1-Ver cardápio")
        print(f"  2-Carrinho ({qtd} itens | {real(cardapio.subtotal(con, carrinho))})")
        print("  3-Finalizar pedido")
        print("  4-Meus pedidos")
        print("  5-Meus dados")
        print("  6-Sair da conta")
        opcao = input("  digite: ").strip()

        match opcao:
            case "1":
                cardapio.ver_cardapio(con, carrinho)
            case "2":
                cart.ver_carrinho(con, carrinho)
            case "3":
                if carrinho:
                    pedidos.finalizar(con, carrinho, usuario_id)
                else:
                    print("Seu carrinho está vazio")
                    pausa()
            case "4":
                pedidos.meus_pedidos(con, usuario_id)
            case "5":
                usuarios.meus_dados(con, usuario_id)
            case "6":
                return
            case _:
                print("Inválido")
                pausa()


def main():
    con = conectar()
    while True:
        limpar()
        print("--EuComida--")
        opcao = input("  1-entrar\n  2-cadastrar\n  3-sair\n  digite: ").strip().lower()
        match opcao:
            case "1" | "entrar":
                uid = usuarios.entrar(con)
                if uid:
                    loja(con, uid)
            case "2" | "cadastrar":
                usuarios.cadastrar(con)
            case "3" | "sair":
                break
            case _:
                print("Inválido")
                pausa()
    con.close()


if __name__ == "__main__":
    main()
