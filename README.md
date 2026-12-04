## Delivery De Comida 
anfritrião: Matheus
projeto: Delivery de comida
linguagens usadas: Python, html, css, JavaScript e PostgreSQL
Versão do Python: 3.15.2
Versão so html: HTML5
versão do css: css level 3 ou mais 
vesão do JavaScript: ECMAScript 2026
versão do Psql: PostgreSQL 19.0


## Em python
"""import os
import random
import time

 ---------- Configurações da loja ----------
TAXA = 6
FRETE_GRATIS = 60
MINIMO = 20

MENU = [
    {"id": 1,  "cat": "Lanches",    "nome": "X-Burger da Casa",     "preco": 28.90},
    {"id": 2,  "cat": "Lanches",    "nome": "Hot Dog Duplo",        "preco": 19.90},
    {"id": 3,  "cat": "Lanches",    "nome": "Sanduíche de Frango",  "preco": 22.50},
    {"id": 4,  "cat": "Pratos",     "nome": "Macarrão à Bolonhesa", "preco": 34.90},
    {"id": 5,  "cat": "Pratos",     "nome": "Prato Feito Completo", "preco": 32.00},
    {"id": 6,  "cat": "Pratos",     "nome": "Camarão ao Alho",      "preco": 49.90},
    {"id": 7,  "cat": "Pizzas",     "nome": "Pizza Margherita",     "preco": 44.00},
    {"id": 8,  "cat": "Pizzas",     "nome": "Pizza Calabresa",      "preco": 46.00},
    {"id": 9,  "cat": "Bebidas",    "nome": "Refrigerante Lata",    "preco": 6.00},
    {"id": 10, "cat": "Bebidas",    "nome": "Suco Natural",         "preco": 9.00},
    {"id": 11, "cat": "Sobremesas", "nome": "Pudim de Leite",       "preco": 12.00},
    {"id": 12, "cat": "Sobremesas", "nome": "Brownie com Sorvete",  "preco": 18.00},
]

ETAPAS = [
    "Pedido recebido pela Cantina do Zé",
    "Em preparo na cozinha",
    "Saiu para entrega",
    "Entregue. Bom apetite!",
]


 ---------- Funções de apoio ----------
def limpar():
    os.system("cls" if os.name == "nt" else "clear")


def pausa():
    input("\nEnter para continuar...")


def real(valor):
    return f"R$ {valor:.2f}".replace(".", ",")


def ler_numero(texto):
    valor = input(texto).strip()
    return int(valor) if valor.isdigit() else None


def buscar(id_prato):
    for prato in MENU:
        if prato["id"] == id_prato:
            return prato
    return None


def subtotal(carrinho):
    return sum(buscar(i)["preco"] * q for i, q in carrinho.items())


def taxa(carrinho):
    return 0 if subtotal(carrinho) >= FRETE_GRATIS else TAXA


 ---------- Login e cadastro ----------
def entrar(usuarios):
    email = input("Informe seu email ou user\n login: ")
    senha = input("Informe sua senha\n senha: ")
    if usuarios.get(email) == senha:
        print("Login realizado!")
        pausa()
        return email          # devolve quem entrou
    print("Email ou senha incorretos")
    pausa()
    return None


def cadastrar(usuarios):
    email = input("Informe seu email\n email: ")
    if email in usuarios:
        print("Esse email já está cadastrado")
        pausa()
        return

    print("A senha deve conter apenas letras")
    senha = input("Informe a senha\n senha: ")
    while not senha.isalpha():
        print("A senha deve conter apenas letras")
        senha = input("Informe a senha\n senha: ")

    confirmar = input("Informe novamente a senha\n senha: ")
    while confirmar != senha:
        print("As senhas não coincidem")
        confirmar = input("Informe novamente a senha\n senha: ")

    usuarios[email] = senha
    print("Cadastro completo")
    pausa()


 ---------- Cardápio ----------
def cardapio(carrinho):
    categorias = ["Todos"] + list(dict.fromkeys(p["cat"] for p in MENU))
    limpar()
    print("--Cardápio: Cantina do Zé--")
    for n, c in enumerate(categorias, start=1):
        print(f"  {n}-{c}")
    escolha = ler_numero("  categoria: ")
    if escolha is None or not 1 <= escolha <= len(categorias):
        print("Inválido")
        pausa()
        return
    cat = categorias[escolha - 1]

    while True:
        limpar()
        print(f"--{cat}--")
        for p in MENU:
            if cat == "Todos" or p["cat"] == cat:
                print(f"  {p['id']:>2} - {p['nome']:<24} {real(p['preco'])}")
        print("\n  Digite o número do prato (0 para voltar)")
        id_prato = ler_numero("  prato: ")
        if id_prato == 0:
            return
        prato = buscar(id_prato) if id_prato else None
        if prato is None:
            print("Prato inválido")
            pausa()
            continue
        qtd = ler_numero("  quantidade: ")
        if not qtd:
            print("Quantidade inválida")
            pausa()
            continue
        carrinho[prato["id"]] = carrinho.get(prato["id"], 0) + qtd
        print(f"{qtd}x {prato['nome']} adicionado(s)!")
        pausa()


 ---------- Carrinho ----------
def mostrar_resumo(carrinho):
    for i, q in carrinho.items():
        p = buscar(i)
        print(f"  {i:>2} - {q}x {p['nome']:<24} {real(p['preco'] * q)}")
    t = taxa(carrinho)
    print(f"\n  Subtotal: {real(subtotal(carrinho))}")
    print(f"  Entrega:  {real(t) if t else 'Grátis'}")
    print(f"  Total:    {real(subtotal(carrinho) + t)}")


def ver_carrinho(carrinho):
    while True:
        limpar()
        print("--Seu carrinho--")
        if not carrinho:
            print("  Carrinho vazio")
            pausa()
            return
        mostrar_resumo(carrinho)
        print("\n  Digite o número de um prato para remover 1 unidade (0 para voltar)")
        id_prato = ler_numero("  remover: ")
        if id_prato == 0:
            return
        if id_prato in carrinho:
            carrinho[id_prato] -= 1
            if carrinho[id_prato] <= 0:
                del carrinho[id_prato]


 ---------- Pagamento ----------
def pagar(total):
    """Devolve o nome da forma de pagamento, ou None se cancelar."""
    print("\n--Pagamento--")
    print("  1-Pix\n  2-Cartão\n  3-Dinheiro\n  0-Cancelar")
    opcao = input("  digite: ").strip()

    match opcao:
        case "1":
            print("\n  Chave Pix: cantinadoze@pix.com")
            print(f"  Valor: {real(total)}")
            input("  Pague e aperte Enter para confirmar...")
            print("  Pagamento via Pix confirmado!")
            return "Pix"
        case "2":
            numero = input("  número do cartão (16 dígitos): ").replace(" ", "")
            if not (numero.isdigit() and len(numero) == 16):
                print("  Cartão inválido")
                return None
            print(f"  Cartão final {numero[-4:]} aprovado!")
            return "Cartão"
        case "3":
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


 ---------- Finalizar pedido ----------
def finalizar(carrinho, email, historico):
    limpar()
    if subtotal(carrinho) < MINIMO:
        print(f"Pedido mínimo: {real(MINIMO)}")
        pausa()
        return

    print("--Finalizar pedido--")
    mostrar_resumo(carrinho)
    total = subtotal(carrinho) + taxa(carrinho)

    print("\n--Entrega--")
    endereco = input("  endereço (rua, número, bairro): ").strip()
    telefone = input("  telefone: ").strip()
    if not endereco or not telefone:
        print("Preencha todos os campos")
        pausa()
        return

    pagamento = pagar(total)
    if pagamento is None:
        print("\nPagamento não concluído. Pedido cancelado.")
        pausa()
        return

    pedido = {
        "num": random.randint(1000, 9999),
        "endereco": endereco,
        "pagamento": pagamento,
        "total": total,
        "itens": [f"{q}x {buscar(i)['nome']}" for i, q in carrinho.items()],
        "entregador": random.choice(["Carlos", "Marina", "Rafael", "Júlia"]),
    }
    historico.setdefault(email, []).append(pedido)
    carrinho.clear()
    pausa()
    acompanhar(pedido)


 ---------- Sistema de entrega ----------
def acompanhar(pedido):
    previsoes = ["40 min", "30 min", "10 min", "Entregue"]
    for etapa in range(len(ETAPAS)):
        limpar()
        print(f"--Pedido #{pedido['num']}--")
        print(f"  Previsão:   {previsoes[etapa]}")
        print(f"  Entregador: {pedido['entregador']}")
        print(f"  Destino:    {pedido['endereco']}")
        print(f"  Total:      {real(pedido['total'])} ({pedido['pagamento']})\n")
        for j, texto in enumerate(ETAPAS):
            marca = "[x]" if j <= etapa else "[ ]"
            print(f"  {marca} {texto}")

        if etapa == 2:
            print()
            for pos in range(21):
                print("\r  Loja " + "-" * pos + ">" + " " * (20 - pos) + " Casa",
                      end="", flush=True)
                time.sleep(0.2)
            print()
        elif etapa < len(ETAPAS) - 1:
            time.sleep(3)   # demonstração: muda a cada 3 segundos
    pausa()


 ---------- Histórico ----------
def meus_pedidos(email, historico):
    limpar()
    print("--Meus pedidos--")
    lista = historico.get(email, [])
    if not lista:
        print("  Você ainda não fez pedidos")
    for p in lista:
        print(f"\n  Pedido #{p['num']} | {real(p['total'])} | {p['pagamento']}")
        for item in p["itens"]:
            print(f"    - {item}")
    pausa()


 ---------- Loja (área logada) ----------
def loja(email, historico):
    carrinho = {}
    while True:
        limpar()
        print(f"--Cantina do Zé-- (logado como {email})")
        print(f"  Taxa {real(TAXA)} | Grátis acima de {real(FRETE_GRATIS)} | Mínimo {real(MINIMO)}\n")
        qtd = sum(carrinho.values())
        print(f"  1-Ver cardápio")
        print(f"  2-Carrinho ({qtd} itens | {real(subtotal(carrinho))})")
        print(f"  3-Finalizar pedido")
        print(f"  4-Meus pedidos")
        print(f"  5-Sair da conta")
        opcao = input("  digite: ").strip().lower()

        match opcao:
            case "1":
                cardapio(carrinho)
            case "2":
                ver_carrinho(carrinho)
            case "3":
                if carrinho:
                    finalizar(carrinho, email, historico)
                else:
                    print("Seu carrinho está vazio")
                    pausa()
            case "4":
                meus_pedidos(email, historico)
            case "5":
                return
            case _:
                print("Inválido")
                pausa()


 ---------- Programa principal ----------
usuarios = {}     # email: senha
historico = {}    # email: lista de pedidos

while True:
    limpar()
    print("--EuComida--")
    opcao = input("  1-entrar\n  2-cadastrar\n  3-sair\n  digite: ").lower()
    limpar()

    match opcao:
        case '1' | 'entrar':
            logado = entrar(usuarios)
            if logado:
                loja(logado, historico)
        case '2' | 'cadastrar':
            cadastrar(usuarios)
        case '3' | 'sair':
            break
        case _:
            print("Inválido")
            pausa()
"""


## HTML JavaScript css
'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>projeto</title>
  <style>
    body { margin: 0; min-height: 100vh; background: linear-gradient(to right, darkblue, darkgreen); font-family: Arial, sans-serif; color: #fff8e7; }
    h1 { font-size: 96px; text-align: center; margin: 20px 0; }

    .botoes { display: flex; flex-direction: column; align-items: center; gap: 23px; }
    button { background-color: transparent; width: 200px; padding: 12px 32px; font-size: 22px; cursor: pointer; color: #fff8e7; }

    /* Botão Cadastrar empresa */
    .btn-empresa { position: fixed; top: 16px; right: 16px; z-index: 10; width: auto; padding: 10px 18px; font-size: 16px; border: 2px solid #fff8e7; border-radius: 8px; }
    .btn-empresa:hover { background-color: rgba(255,255,255,0.2); }

    /* Modal */
    .modal { display: none; position: fixed; inset: 0; z-index: 20; background: rgba(0,0,0,0.6); align-items: center; justify-content: center; padding: 20px; overflow-y: auto; }
    .modal.visivel { display: flex; }
    .modal form { display: flex; flex-direction: column; gap: 12px; width: 340px; max-width: 100%; padding: 30px; background: #14304a; border-radius: 12px; }
    .modal h2 { text-align: center; margin: 0 0 6px; }
    .modal input { padding: 12px; font-size: 16px; border: none; border-radius: 8px; }
    .modal button { width: 100%; padding: 12px; font-size: 18px; border: 2px solid #fff8e7; border-radius: 8px; }
    .modal button:hover { background-color: rgba(255,255,255,0.2); }
    #msgEmpresa { text-align: center; margin: 0; min-height: 20px; }
    #msgEmpresa.erro { color: #fca5a5; }

    /* Formulários */
    .formulario { display: none; flex-direction: column; gap: 15px; width: 320px; margin: 40px auto; padding: 30px; background-color: rgba(255,255,255,0.1); border-radius: 12px; }
    .formulario.visivel { display: flex; }
    .formulario h2 { text-align: center; margin: 0 0 10px; }
    .formulario input { padding: 12px; font-size: 16px; border: none; border-radius: 8px; }
    .formulario button { width: 100%; padding: 12px; font-size: 18px; border: 2px solid #fff8e7; border-radius: 8px; }

    #mensagem { text-align: center; font-size: 22px; margin-top: 20px; }
    #mensagem.erro { color: #fca5a5; }

    /* Restaurante */
    #restaurante { display: none; max-width: 1000px; margin: 0 auto; padding: 0 20px 40px; }
    #restaurante.visivel { display: block; }
    #restaurante h2 { margin-top: 0; }
    .layout { display: flex; flex-wrap: wrap; gap: 24px; }
    .coluna { flex: 1 1 380px; background: rgba(255,255,255,0.1); border-radius: 12px; padding: 20px; }

    .categoria { margin: 20px 0 4px; font-size: 20px; color: #fde68a; border-bottom: 2px solid #fde68a; padding-bottom: 4px; }
    .categoria:first-child { margin-top: 0; }
    .prato { display: flex; justify-content: space-between; align-items: center; padding: 12px 0; border-bottom: 1px solid rgba(255,255,255,0.2); }
    .prato small { opacity: 0.8; }
    .qtd { display: flex; align-items: center; gap: 10px; }
    .qtd button { width: 36px; padding: 4px; font-size: 20px; border: 2px solid #fff8e7; border-radius: 8px; }

    .linha { display: flex; justify-content: space-between; margin: 8px 0; }
    .total { font-size: 24px; font-weight: bold; border-top: 2px solid #fff8e7; padding-top: 10px; }
    .opcao { display: block; margin: 8px 0; cursor: pointer; }
    #restaurante input[type="text"], #restaurante input[type="number"], #restaurante input[type="password"], #restaurante select {
      width: 100%; box-sizing: border-box; padding: 10px; font-size: 16px; border: none; border-radius: 8px; margin-top: 6px;
    }
    #enderecoBox { display: none; margin: 10px 0; }
    #boxPix p { margin: 8px 0 0; }
    #restaurante .grande { width: 100%; margin-top: 15px; padding: 12px; font-size: 18px; border: 2px solid #fff8e7; border-radius: 8px; }
    #msgPedido { margin-top: 12px; font-size: 18px; }
    #msgPedido.erro { color: #fca5a5; }
  </style>
</head>
<body>
  <button class="btn-empresa" id="btnEmpresa">Cadastrar empresa</button>

  <h1>EuComida</h1>

  <div class="botoes" id="menuInicial">
    <button id="btnCadastrar">Cadastrar</button>
    <button id="btnEntrar">Entrar</button>
    <button id="btnSair">Sair</button>
  </div>

  <form id="formCadastro" class="formulario">
    <h2>Cadastro</h2>
    <input type="text" id="nome" placeholder="Nome" required>
    <input type="email" id="email" placeholder="E-mail" required>
    <input type="password" id="senha" placeholder="Senha" minlength="6" required>
    <input type="password" id="confirmarSenha" placeholder="Confirmar senha" required>
    <button type="submit">Criar conta</button>
  </form>

  <form id="formLogin" class="formulario">
    <h2>Entrar</h2>
    <input type="email" id="emailLogin" placeholder="E-mail" required>
    <input type="password" id="senhaLogin" placeholder="Senha" required>
    <button type="submit">Entrar</button>
  </form>

  <p id="mensagem"></p>

  <div class="modal" id="modalEmpresa">
    <form id="formEmpresa">
      <h2>Cadastrar empresa</h2>
      <input type="text" id="empNome" placeholder="Nome da empresa" required>
      <input type="text" id="empCnpj" placeholder="CNPJ (só números)" inputmode="numeric" maxlength="18" required>
      <input type="email" id="empEmail" placeholder="E-mail da empresa" required>
      <input type="tel" id="empTelefone" placeholder="Telefone" required>
      <input type="text" id="empEndereco" placeholder="Endereço" required>
      <p id="msgEmpresa"></p>
      <button type="submit">Cadastrar</button>
      <button type="button" id="btnFecharEmpresa">Fechar</button>
    </form>
  </div>

  <section id="restaurante">
    <h2 id="boasVindas"></h2>
    <div class="layout">

      <div class="coluna">
        <h2>Cardápio</h2>
        <div id="listaPratos"></div>
      </div>

      <div class="coluna">
        <h2>Seu pedido</h2>
        <div id="itensPedido"></div>

        <p><strong>Como quer receber?</strong></p>
        <label class="opcao"><input type="radio" name="tipo" value="entrega" checked> Entrega (+ R$ 6,00)</label>
        <label class="opcao"><input type="radio" name="tipo" value="retirada"> Retirar no local (grátis)</label>

        <div id="enderecoBox">
          <input type="text" id="endereco" placeholder="Endereço de entrega (rua, número, bairro)">
        </div>

        <div class="linha"><span>Subtotal</span><span id="subtotal">R$ 0,00</span></div>
        <div class="linha"><span>Entrega</span><span id="taxa">R$ 0,00</span></div>
        <div class="linha total"><span>Total</span><span id="total">R$ 0,00</span></div>

        <p><strong>Forma de pagamento</strong></p>
        <label class="opcao"><input type="radio" name="pagamento" value="dinheiro" checked> Dinheiro</label>
        <label class="opcao"><input type="radio" name="pagamento" value="pix"> Pix</label>
        <label class="opcao"><input type="radio" name="pagamento" value="credito"> Cartão de crédito</label>
        <label class="opcao"><input type="radio" name="pagamento" value="debito"> Cartão de débito</label>

        <div id="boxDinheiro">
          <input type="number" id="valorPago" placeholder="Quanto vai pagar? (R$)" min="0" step="0.01">
          <div class="linha"><span>Troco</span><span id="troco">R$ 0,00</span></div>
        </div>

        <div id="boxPix" style="display:none">
          <p>Copie o código e pague no app do seu banco:</p>
          <input type="text" id="codigoPix" readonly>
          <button type="button" class="grande" id="btnCopiarPix">Copiar código Pix</button>
        </div>

        <div id="boxCartao" style="display:none">
          <input type="text" id="cartaoNumero" placeholder="Número do cartão" inputmode="numeric" maxlength="19">
          <input type="text" id="cartaoNome" placeholder="Nome impresso no cartão">
          <input type="text" id="cartaoValidade" placeholder="Validade (MM/AA)" maxlength="5" inputmode="numeric">
          <input type="password" id="cartaoCvv" placeholder="CVV" maxlength="4" inputmode="numeric">
          <div id="boxParcelas" style="display:none"><select id="parcelas"></select></div>
        </div>

        <button class="grande" id="btnFinalizar">Finalizar pedido</button>
        <p id="msgPedido"></p>
      </div>

    </div>
  </section>

  <script>
    // ---------- Elementos ----------
    const menuInicial = document.getElementById("menuInicial");
    const formCadastro = document.getElementById("formCadastro");
    const formLogin = document.getElementById("formLogin");
    const mensagem = document.getElementById("mensagem");
    const restaurante = document.getElementById("restaurante");
    const modalEmpresa = document.getElementById("modalEmpresa");
    const formEmpresa = document.getElementById("formEmpresa");
    const msgEmpresa = document.getElementById("msgEmpresa");

    let usuarioLogado = null;

    // ---------- Auxiliares ----------
    function mostrarMensagem(texto, erro = false) {
      mensagem.textContent = texto;
      mensagem.classList.toggle("erro", erro);
    }
    function lerLista(chave) {
      try { return JSON.parse(localStorage.getItem(chave)) || []; }
      catch (e) { return []; }
    }
    function salvarLista(chave, lista) { localStorage.setItem(chave, JSON.stringify(lista)); }
    function dinheiro(valor) {
      return valor.toLocaleString("pt-BR", { style: "currency", currency: "BRL" });
    }

    // ---------- Botões principais ----------
    document.getElementById("btnCadastrar").addEventListener("click", () => {
      formLogin.classList.remove("visivel");
      formCadastro.classList.toggle("visivel");
      mostrarMensagem("");
    });
    document.getElementById("btnEntrar").addEventListener("click", () => {
      formCadastro.classList.remove("visivel");
      formLogin.classList.toggle("visivel");
      mostrarMensagem("");
    });
    document.getElementById("btnSair").addEventListener("click", () => {
      sair();
      window.close(); // só funciona se a aba foi aberta por JavaScript
    });

    // ---------- Cadastro de empresa ----------
    function fecharEmpresa() {
      modalEmpresa.classList.remove("visivel");
      formEmpresa.reset();
      msgEmpresa.textContent = "";
    }
    document.getElementById("btnEmpresa").addEventListener("click", () => {
      msgEmpresa.textContent = "";
      modalEmpresa.classList.add("visivel");
    });
    document.getElementById("btnFecharEmpresa").addEventListener("click", fecharEmpresa);
    modalEmpresa.addEventListener("click", (e) => { if (e.target === modalEmpresa) fecharEmpresa(); });

    formEmpresa.addEventListener("submit", (e) => {
      e.preventDefault();
      const nome = document.getElementById("empNome").value.trim();
      const cnpj = document.getElementById("empCnpj").value.replace(/\D/g, "");
      const email = document.getElementById("empEmail").value.trim().toLowerCase();
      const telefone = document.getElementById("empTelefone").value.trim();
      const endereco = document.getElementById("empEndereco").value.trim();

      msgEmpresa.classList.add("erro");
      if (cnpj.length !== 14) { msgEmpresa.textContent = "O CNPJ deve ter 14 números."; return; }

      const empresas = lerLista("empresas");
      if (empresas.some((emp) => emp.cnpj === cnpj)) { msgEmpresa.textContent = "Este CNPJ já está cadastrado."; return; }

      empresas.push({ nome, cnpj, email, telefone, endereco });
      salvarLista("empresas", empresas);

      msgEmpresa.classList.remove("erro");
      msgEmpresa.textContent = `Empresa "${nome}" cadastrada com sucesso!`;
      formEmpresa.reset();
    });

    // ---------- Cadastro de usuário ----------
    formCadastro.addEventListener("submit", (e) => {
      e.preventDefault();
      const nome = document.getElementById("nome").value.trim();
      const email = document.getElementById("email").value.trim().toLowerCase();
      const senha = document.getElementById("senha").value;
      const confirmar = document.getElementById("confirmarSenha").value;

      if (nome === "") return mostrarMensagem("Digite seu nome.", true);
      if (senha.length < 6) return mostrarMensagem("A senha deve ter pelo menos 6 caracteres.", true);
      if (senha !== confirmar) return mostrarMensagem("As senhas não coincidem.", true);

      const usuarios = lerLista("usuarios");
      if (usuarios.some((u) => u.email === email)) return mostrarMensagem("Este e-mail já está cadastrado.", true);

      usuarios.push({ nome, email, senha });
      salvarLista("usuarios", usuarios);

      mostrarMensagem(`Cadastro realizado! Agora é só entrar, ${nome}.`);
      formCadastro.reset();
      formCadastro.classList.remove("visivel");
    });

    // ---------- Login ----------
    formLogin.addEventListener("submit", (e) => {
      e.preventDefault();
      const email = document.getElementById("emailLogin").value.trim().toLowerCase();
      const senha = document.getElementById("senhaLogin").value;
      const encontrado = lerLista("usuarios").find((u) => u.email === email && u.senha === senha);

      if (encontrado) {
        usuarioLogado = encontrado;
        formLogin.reset();
        abrirRestaurante();
      } else {
        mostrarMensagem("Não encontrado, tente novamente.", true);
      }
    });

    // ---------- Telas ----------
    function abrirRestaurante() {
      menuInicial.style.display = "none";
      formCadastro.classList.remove("visivel");
      formLogin.classList.remove("visivel");
      mostrarMensagem("");
      document.getElementById("boasVindas").textContent = `Olá, ${usuarioLogado.nome}! O que vai pedir hoje?`;
      carrinho = {};
      desenharPratos();
      atualizarPedido();
      restaurante.classList.add("visivel");
    }

    function sair() {
      usuarioLogado = null;
      carrinho = {};
      restaurante.classList.remove("visivel");
      formCadastro.classList.remove("visivel");
      formLogin.classList.remove("visivel");
      formCadastro.reset();
      formLogin.reset();
      fecharEmpresa();
      limparPagamento();
      document.getElementById("endereco").value = "";
      msgPedido.textContent = "";
      mostrarMensagem("");
      menuInicial.style.display = "flex";
    }

    // ---------- Restaurante ----------
    const categorias = ["Pratos", "Bebidas", "Sobremesas"];
    const pratos = [
      { id: 1, categoria: "Pratos", nome: "Hambúrguer artesanal", desc: "Pão brioche, carne 180g e queijo", preco: 28.9 },
      { id: 2, categoria: "Pratos", nome: "Pizza de calabresa", desc: "Média, 6 fatias", preco: 42.0 },
      { id: 3, categoria: "Pratos", nome: "Macarrão à bolonhesa", desc: "Molho caseiro e parmesão", preco: 31.5 },
      { id: 4, categoria: "Pratos", nome: "Salada Caesar", desc: "Frango grelhado e croutons", preco: 24.0 },
      { id: 5, categoria: "Bebidas", nome: "Suco natural", desc: "Laranja ou limão, 500ml", preco: 8.5 },
      { id: 6, categoria: "Bebidas", nome: "Refrigerante lata", desc: "350ml, gelado", preco: 6.0 },
      { id: 7, categoria: "Bebidas", nome: "Água mineral", desc: "500ml, com ou sem gás", preco: 4.0 },
      { id: 8, categoria: "Bebidas", nome: "Chá gelado", desc: "Limão ou pêssego, 500ml", preco: 7.0 },
      { id: 9, categoria: "Bebidas", nome: "Cerveja long neck", desc: "355ml (venda para maiores de 18)", preco: 11.0 },
      { id: 10, categoria: "Sobremesas", nome: "Pudim de leite", desc: "Fatia generosa", preco: 12.0 }
    ];
    const TAXA_ENTREGA = 6;
    let carrinho = {};

    const listaPratos = document.getElementById("listaPratos");
    const itensPedido = document.getElementById("itensPedido");
    const enderecoBox = document.getElementById("enderecoBox");
    const valorPago = document.getElementById("valorPago");
    const msgPedido = document.getElementById("msgPedido");
    const boxDinheiro = document.getElementById("boxDinheiro");
    const boxPix = document.getElementById("boxPix");
    const boxCartao = document.getElementById("boxCartao");
    const boxParcelas = document.getElementById("boxParcelas");
    const selectParcelas = document.getElementById("parcelas");

    function desenharPratos() {
      listaPratos.innerHTML = "";
      categorias.forEach((cat) => {
        const titulo = document.createElement("h3");
        titulo.className = "categoria";
        titulo.textContent = cat;
        listaPratos.appendChild(titulo);

        pratos.filter((p) => p.categoria === cat).forEach((p) => {
          const div = document.createElement("div");
          div.className = "prato";
          div.innerHTML = `
            <div><strong>${p.nome}</strong><br><small>${p.desc}</small><br>${dinheiro(p.preco)}</div>
            <div class="qtd">
              <button data-id="${p.id}" data-acao="menos">−</button>
              <span id="qtd-${p.id}">0</span>
              <button data-id="${p.id}" data-acao="mais">+</button>
            </div>`;
          listaPratos.appendChild(div);
        });
      });
    }

    listaPratos.addEventListener("click", (e) => {
      const botao = e.target.closest("button");
      if (!botao) return;
      const id = botao.dataset.id;
      const atual = carrinho[id] || 0;
      carrinho[id] = botao.dataset.acao === "mais" ? atual + 1 : Math.max(0, atual - 1);
      if (carrinho[id] === 0) delete carrinho[id];
      atualizarPedido();
    });

    function tipoEntrega() { return document.querySelector('input[name="tipo"]:checked').value; }
    function formaPagamento() { return document.querySelector('input[name="pagamento"]:checked').value; }
    function calcularSubtotal() { return pratos.reduce((soma, p) => soma + p.preco * (carrinho[p.id] || 0), 0); }
    function calcularTaxa(subtotal) { return subtotal > 0 && tipoEntrega() === "entrega" ? TAXA_ENTREGA : 0; }

    // ---------- Pagamento ----------
    function atualizarParcelas(total) {
      const escolhida = selectParcelas.value || "1";
      selectParcelas.innerHTML = "";
      for (let n = 1; n <= 3; n++) {
        const op = document.createElement("option");
        op.value = n;
        op.textContent = `${n}x de ${dinheiro(total / n)} sem juros`;
        selectParcelas.appendChild(op);
      }
      selectParcelas.value = escolhida;
    }

    function atualizarFormaPagamento(total) {
      const forma = formaPagamento();
      boxDinheiro.style.display = forma === "dinheiro" ? "block" : "none";
      boxPix.style.display = forma === "pix" ? "block" : "none";
      boxCartao.style.display = forma === "credito" || forma === "debito" ? "block" : "none";
      boxParcelas.style.display = forma === "credito" ? "block" : "none";

      // Código Pix fictício, só para demonstração
      document.getElementById("codigoPix").value = `00020126EUCOMIDA5204000053039865406${total.toFixed(2)}5802BR6304ABCD`;
      atualizarParcelas(total);
    }

    function limparPagamento() {
      valorPago.value = "";
      ["cartaoNumero", "cartaoNome", "cartaoValidade", "cartaoCvv"].forEach((id) => (document.getElementById(id).value = ""));
    }

    function atualizarPedido() {
      pratos.forEach((p) => {
        const el = document.getElementById(`qtd-${p.id}`);
        if (el) el.textContent = carrinho[p.id] || 0;
      });

      const escolhidos = pratos.filter((p) => carrinho[p.id]);
      itensPedido.innerHTML = escolhidos.length
        ? escolhidos.map((p) => `<div class="linha"><span>${carrinho[p.id]}x ${p.nome}</span><span>${dinheiro(p.preco * carrinho[p.id])}</span></div>`).join("")
        : "<p>Nenhum item escolhido ainda.</p>";

      const subtotal = calcularSubtotal();
      const taxa = calcularTaxa(subtotal);
      const total = subtotal + taxa;

      document.getElementById("subtotal").textContent = dinheiro(subtotal);
      document.getElementById("taxa").textContent = dinheiro(taxa);
      document.getElementById("total").textContent = dinheiro(total);
      enderecoBox.style.display = tipoEntrega() === "entrega" ? "block" : "none";

      const pago = parseFloat(valorPago.value) || 0;
      document.getElementById("troco").textContent = pago > 0 && pago >= total ? dinheiro(pago - total) : "R$ 0,00";

      atualizarFormaPagamento(total);
    }

    document.querySelectorAll('input[name="tipo"]').forEach((r) => r.addEventListener("change", atualizarPedido));
    document.querySelectorAll('input[name="pagamento"]').forEach((r) => r.addEventListener("change", atualizarPedido));
    valorPago.addEventListener("input", atualizarPedido);

    document.getElementById("btnCopiarPix").addEventListener("click", () => {
      const campo = document.getElementById("codigoPix");
      campo.select();
      if (navigator.clipboard) navigator.clipboard.writeText(campo.value);
      msgPedido.classList.remove("erro");
      msgPedido.textContent = "Código Pix copiado!";
    });

    // Coloca a barra automaticamente na validade
    document.getElementById("cartaoValidade").addEventListener("input", (e) => {
      let v = e.target.value.replace(/\D/g, "").slice(0, 4);
      if (v.length > 2) v = v.slice(0, 2) + "/" + v.slice(2);
      e.target.value = v;
    });

    function erroPedido(texto) {
      msgPedido.textContent = texto;
      msgPedido.classList.add("erro");
    }

    // ---------- Finalizar pedido ----------
    document.getElementById("btnFinalizar").addEventListener("click", () => {
      const subtotal = calcularSubtotal();
      const total = subtotal + calcularTaxa(subtotal);
      const forma = formaPagamento();
      const endereco = document.getElementById("endereco").value.trim();

      if (subtotal === 0) return erroPedido("Escolha pelo menos um item.");
      if (tipoEntrega() === "entrega" && endereco === "") return erroPedido("Digite o endereço de entrega.");

      let textoPagamento = "";

      if (forma === "dinheiro") {
        const pago = parseFloat(valorPago.value) || 0;
        if (pago < total) return erroPedido(`Valor insuficiente. O total é ${dinheiro(total)}.`);
        textoPagamento = `Pagamento em dinheiro. Troco: ${dinheiro(pago - total)}.`;

      } else if (forma === "pix") {
        textoPagamento = "Pagamento via Pix: aguardando confirmação.";

      } else {
        const numero = document.getElementById("cartaoNumero").value.replace(/\D/g, "");
        const nomeCartao = document.getElementById("cartaoNome").value.trim();
        const validade = document.getElementById("cartaoValidade").value;
        const cvv = document.getElementById("cartaoCvv").value;

        if (numero.length < 13 || numero.length > 19) return erroPedido("Número do cartão inválido.");
        if (nomeCartao === "") return erroPedido("Digite o nome impresso no cartão.");
        if (!/^(0[1-9]|1[0-2])\/\d{2}$/.test(validade)) return erroPedido("Validade inválida. Use MM/AA.");
        if (!/^\d{3,4}$/.test(cvv)) return erroPedido("CVV inválido.");

        if (forma === "credito") {
          const n = parseInt(selectParcelas.value);
          textoPagamento = `Cartão de crédito em ${n}x de ${dinheiro(total / n)}.`;
        } else {
          textoPagamento = "Cartão de débito aprovado.";
        }
      }

      msgPedido.classList.remove("erro");
      msgPedido.textContent =
        (tipoEntrega() === "entrega" ? "Pedido confirmado! Chega em ~40 min. " : "Pedido confirmado! Retire em ~20 min. ")
        + textoPagamento;

      carrinho = {};
      limparPagamento();
      atualizarPedido();
    });
  </script>
</body>
</html>
'''


## PostgreSQL
'''-- =====================================================
-- CRUD do EuComida (PostgreSQL)
-- Use junto com eucomida.sql (as tabelas já têm PK).
-- $1, $2... são parâmetros: no back-end, passe os valores
-- separados da query (evita SQL Injection).
-- Cada tabela tem: CADASTRO (INSERT), LEITURA (SELECT),
-- EDIÇÃO (UPDATE) e EXCLUSÃO (DELETE), sempre pela PK (id).
-- =====================================================


-- =====================================================
-- 1) USUARIOS  (PK: id)
-- =====================================================

-- Cadastro
INSERT INTO usuarios (nome, email, senha_hash)
VALUES ($1, lower($2), $3)
RETURNING id, nome, email, criado_em;

-- Listar todos
SELECT id, nome, email, criado_em FROM usuarios ORDER BY nome;

-- Buscar um pela PK
SELECT id, nome, email, criado_em FROM usuarios WHERE id = $1;

-- Login (compare o hash no back-end)
SELECT id, nome, senha_hash FROM usuarios WHERE lower(email) = lower($1);

-- Edição (nome e e-mail)
UPDATE usuarios
   SET nome = $2, email = lower($3)
 WHERE id = $1
RETURNING id, nome, email;

-- Edição (trocar senha)
UPDATE usuarios SET senha_hash = $2 WHERE id = $1;

-- Exclusão
-- Só funciona se o usuário NÃO tiver pedidos (FK protege o histórico).
DELETE FROM usuarios WHERE id = $1;

-- Exclusão de quem já tem pedidos: anonimiza em vez de apagar
-- (mantém o histórico de vendas). Exige trocar a coluna email para aceitar isso,
-- ou use o e-mail fictício abaixo, que continua único.
UPDATE usuarios
   SET nome = 'Usuário removido',
       email = 'removido_' || id || '@invalido.local',
       senha_hash = ''
 WHERE id = $1;


-- =====================================================
-- 2) EMPRESAS  (PK: id)
-- =====================================================

-- Cadastro (CNPJ só com 14 números)
INSERT INTO empresas (nome, cnpj, email, telefone, endereco)
VALUES ($1, regexp_replace($2, '\D', '', 'g'), lower($3), $4, $5)
RETURNING *;

-- Listar
SELECT * FROM empresas ORDER BY nome;

-- Buscar pela PK
SELECT * FROM empresas WHERE id = $1;

-- Edição
UPDATE empresas
   SET nome = $2,
       cnpj = regexp_replace($3, '\D', '', 'g'),
       email = lower($4),
       telefone = $5,
       endereco = $6
 WHERE id = $1
RETURNING *;

-- Exclusão (os pratos dela ficam sem empresa: ON DELETE SET NULL)
DELETE FROM empresas WHERE id = $1;


-- =====================================================
-- 3) CATEGORIAS  (PK: id)
-- =====================================================

-- Cadastro
INSERT INTO categorias (nome, ordem) VALUES ($1, $2) RETURNING *;

-- Listar
SELECT * FROM categorias ORDER BY ordem, nome;

-- Edição
UPDATE categorias SET nome = $2, ordem = $3 WHERE id = $1 RETURNING *;

-- Exclusão (só se nenhum prato usar a categoria)
DELETE FROM categorias WHERE id = $1;


-- =====================================================
-- 4) PRATOS  (PK: id)
-- =====================================================

-- Cadastro
INSERT INTO pratos (empresa_id, categoria_id, nome, descricao, preco)
VALUES ($1, $2, $3, $4, $5)
RETURNING *;

-- Listar cardápio (só ativos), agrupado por categoria
SELECT p.id, c.nome AS categoria, p.nome, p.descricao, p.preco
  FROM pratos p
  JOIN categorias c ON c.id = p.categoria_id
 WHERE p.ativo
 ORDER BY c.ordem, p.nome;

-- Buscar pela PK
SELECT * FROM pratos WHERE id = $1;

-- Edição
UPDATE pratos
   SET empresa_id = $2,
       categoria_id = $3,
       nome = $4,
       descricao = $5,
       preco = $6,
       ativo = $7
 WHERE id = $1
RETURNING *;

-- Exclusão definitiva (só funciona se o prato nunca foi pedido)
DELETE FROM pratos WHERE id = $1;

-- Exclusão recomendada: desativar (some do cardápio, mas o histórico fica)
UPDATE pratos SET ativo = FALSE WHERE id = $1;


-- =====================================================
-- 5) PEDIDOS + ITENS + PAGAMENTO  (PK: id em cada tabela)
-- O pedido inteiro deve ser gravado numa TRANSAÇÃO.
-- =====================================================

-- Cadastro do pedido completo (exemplo: pedido de entrega, pagamento em dinheiro)
BEGIN;

  INSERT INTO pedidos (usuario_id, tipo_entrega, endereco_entrega, subtotal, taxa_entrega, total)
  VALUES ($1, 'entrega', $2, $3, 6.00, $3 + 6.00)
  RETURNING id;                      -- use este id nas próximas linhas (:pedido_id)

  -- um INSERT por item; o preço vem do cardápio, não do navegador
  INSERT INTO itens_pedido (pedido_id, prato_id, nome_prato, preco_unitario, quantidade)
  SELECT :pedido_id, p.id, p.nome, p.preco, $4
    FROM pratos p
   WHERE p.id = $5 AND p.ativo;

  INSERT INTO pagamentos (pedido_id, forma, valor, valor_pago, troco)
  VALUES (:pedido_id, 'dinheiro', $3 + 6.00, $6, $6 - ($3 + 6.00));

COMMIT;

-- Listar pedidos de um usuário
SELECT p.id, p.criado_em, p.tipo_entrega, p.total, p.status, pg.forma
  FROM pedidos p
  JOIN pagamentos pg ON pg.pedido_id = p.id
 WHERE p.usuario_id = $1
 ORDER BY p.criado_em DESC;

-- Detalhe de um pedido (itens)
SELECT nome_prato, quantidade, preco_unitario, quantidade * preco_unitario AS total_item
  FROM itens_pedido
 WHERE pedido_id = $1;

-- Edição: mudar o status do pedido
UPDATE pedidos SET status = $2 WHERE id = $1 RETURNING id, status;

-- Edição: confirmar pagamento (Pix/cartão)
UPDATE pagamentos SET status = 'aprovado' WHERE pedido_id = $1;

-- Edição de itens: troque a quantidade de um item
UPDATE itens_pedido SET quantidade = $3 WHERE pedido_id = $1 AND prato_id = $2;
-- (depois recalcule subtotal/total do pedido, senão a regra total = subtotal + taxa quebra)
UPDATE pedidos p
   SET subtotal = s.soma,
       total    = s.soma + p.taxa_entrega
  FROM (SELECT SUM(quantidade * preco_unitario) AS soma FROM itens_pedido WHERE pedido_id = $1) s
 WHERE p.id = $1;

-- Exclusão: o ideal é CANCELAR (mantém o registro financeiro)
UPDATE pedidos SET status = 'cancelado' WHERE id = $1;

-- Exclusão definitiva (itens e pagamento saem juntos: ON DELETE CASCADE)
DELETE FROM pedidos WHERE id = $1;
'''