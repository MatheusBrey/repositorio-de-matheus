import validacao as v
from utils import real, ler_numero


def pagar(total):
    """Devolve texto do pagamento (ex.: 'Crédito 2x') ou None se cancelar/falhar.
    O número do cartão NUNCA é guardado; só os 4 últimos dígitos."""
    print("\n--Pagamento--")
    print("  1-Pix\n  2-Cartão de crédito\n  3-Cartão de débito\n  4-Dinheiro\n  0-Cancelar")
    opcao = input("  digite: ").strip()

    match opcao:
        case "1":
            print("\n  Chave Pix: cantinadoze@pix.com")
            print(f"  Valor: {real(total)}")
            input("  Pague e aperte Enter para confirmar...")
            print("  Pagamento via Pix confirmado!")
            return "Pix"
        case "2" | "3":
            credito = opcao == "2"
            numero = input("  número do cartão: ")
            if not v.cartao_valido(numero):
                print("  Número de cartão inválido")
                return None
            nome = input("  nome impresso no cartão: ").strip()
            if len(nome) < 3:
                print("  Nome inválido")
                return None
            if not v.validade_valida(input("  validade (MM/AA): ")):
                print("  Cartão vencido ou validade inválida")
                return None
            if not v.cvv_valido(input("  CVV: ")):
                print("  CVV inválido")
                return None
            final = v.so_digitos(numero)[-4:]
            if credito:
                print(f"  Parcelas sem juros: 1x {real(total)} | 2x {real(total/2)} | 3x {real(total/3)}")
                n = ler_numero("  parcelas (1-3): ")
                if n is None or not 1 <= n <= 3:
                    print("  Parcelamento inválido")
                    return None
                print(f"  Cartão final {final} aprovado!")
                return f"Crédito {n}x (final {final})"
            print(f"  Cartão final {final} aprovado!")
            return f"Débito (final {final})"
        case "4":
            texto = input("  troco para quanto? (ex: 100): ").replace(",", ".")
            try:
                valor = float(texto)
            except ValueError:
                print("  Valor inválido")
                return None
            if valor < total:
                print("  O valor é menor que o total do pedido")
                return None
            troco = valor - total
            print(f"  Troco: {real(troco)}" if troco else "  Sem troco")
            return "Dinheiro"
        case _:
            return None
