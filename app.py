# Sistema de Atendimento - Lanchonete Digital
# AV1 - Fundamentos de Computadores

# === CARDÁPIO (dados internos do sistema) ===
cardapio: dict = {
    "1": {"nome": "X-Burguer",     "preco": 18.50, "categoria": "lanche"},
    "2": {"nome": "X-Frango",      "preco": 16.00, "categoria": "lanche"},
    "3": {"nome": "Hot Dog",       "preco": 12.00, "categoria": "lanche"},
    "4": {"nome": "Batata Frita",  "preco":  9.00, "categoria": "acompanhamento"},
    "5": {"nome": "Refrigerante",  "preco":  6.50, "categoria": "bebida"},
    "6": {"nome": "Suco Natural",  "preco":  8.00, "categoria": "bebida"},
}

DESCONTO_FIDELIDADE: float = 0.10   # 10% de desconto para clientes fidelidade
TAXA_ENTREGA: float = 5.00
LIMITE_GRATIS: float = 50.00         # entrega grátis acima desse valor


def exibir_cabecalho() -> None:
    print("\n" + "=" * 45)
    print("       BEM-VINDO À LANCHONETE DIGITAL")
    print("=" * 45)


def exibir_cardapio() -> None:
    print("\n--- CARDÁPIO ---")
    for codigo, item in cardapio.items():
        print(f"  [{codigo}] {item['nome']:<20} R$ {item['preco']:.2f}")
    print()


def obter_nome_cliente() -> str:
    while True:
        nome: str = input("Seu nome: ").strip()
        if nome:
            return nome
        print("Por favor, informe seu nome.")


def obter_fidelidade() -> bool:
    resposta: str = input("Você é cliente fidelidade? (s/n): ").strip().lower()
    return resposta == "s"


def obter_tipo_pedido() -> str:
    print("\nTipo de pedido:")
    print("  [1] Retirada no balcão")
    print("  [2] Entrega")

    while True:
        opcao: str = input("Escolha: ").strip()
        match opcao:
            case "1":
                return "retirada"
            case "2":
                return "entrega"
            case _:
                print("Opção inválida. Digite 1 ou 2.")


def registrar_itens() -> list:
    pedido: list = []
    print("\n--- MONTANDO SEU PEDIDO ---")
    exibir_cardapio()

    while True:
        codigo: str = input("Código do item (ou 0 para finalizar): ").strip()

        if codigo == "0":
            if not pedido:
                print("Adicione ao menos 1 item antes de finalizar.")
                continue
            break

        if codigo not in cardapio:
            print("Código inválido. Tente novamente.")
            continue

        try:
            quantidade: int = int(input(f"Quantidade de '{cardapio[codigo]['nome']}': "))
            if quantidade <= 0:
                print("Quantidade deve ser maior que zero.")
                continue
        except ValueError:
            print("Digite um número inteiro válido.")
            continue

        item = cardapio[codigo]
        subtotal: float = item["preco"] * quantidade
        pedido.append({
            "nome": item["nome"],
            "preco_unit": item["preco"],
            "quantidade": quantidade,
            "subtotal": subtotal,
        })
        print(f"  ✔ {quantidade}x {item['nome']} adicionado(s).")

    return pedido


def calcular_total(pedido: list, fidelidade: bool, tipo: str) -> dict:
    subtotal: float = sum(item["subtotal"] for item in pedido)
    desconto: float = 0.0
    taxa: float = 0.0

    if fidelidade:
        desconto = subtotal * DESCONTO_FIDELIDADE

    if tipo == "entrega":
        if subtotal >= LIMITE_GRATIS:
            taxa = 0.0
        else:
            taxa = TAXA_ENTREGA

    total: float = subtotal - desconto + taxa
    return {"subtotal": subtotal, "desconto": desconto, "taxa": taxa, "total": total}


def exibir_resumo(nome: str, pedido: list, valores: dict,
                  fidelidade: bool, tipo: str) -> None:
    print("\n" + "=" * 45)
    print(f"  PEDIDO DE: {nome.upper()}")
    print("=" * 45)

    for item in pedido:
        print(f"  {item['quantidade']}x {item['nome']:<20} R$ {item['subtotal']:>6.2f}")

    print("-" * 45)
    print(f"  Subtotal:{'':>28} R$ {valores['subtotal']:>6.2f}")

    if fidelidade:
        print(f"  Desconto fidelidade (10%):{'':>13} R$ {valores['desconto']:>6.2f}")

    if tipo == "entrega":
        if valores["taxa"] == 0:
            print(f"  Taxa de entrega:{'':>22} GRÁTIS")
        else:
            print(f"  Taxa de entrega:{'':>22} R$ {valores['taxa']:>6.2f}")

    print("=" * 45)
    print(f"  TOTAL:{'':>32} R$ {valores['total']:>6.2f}")
    print("=" * 45)


def obter_pagamento(total: float) -> None:
    print("\nForma de pagamento:")
    print("  [1] Dinheiro")
    print("  [2] Cartão de crédito")
    print("  [3] Cartão de débito")
    print("  [4] Pix")

    while True:
        opcao: str = input("Escolha: ").strip()

        match opcao:
            case "1":
                while True:
                    try:
                        pago: float = float(input(f"Valor recebido: R$ "))
                        if pago < total:
                            print(f"Valor insuficiente. Total é R$ {total:.2f}.")
                        else:
                            troco: float = pago - total
                            print(f"\n  Troco: R$ {troco:.2f}")
                            break
                    except ValueError:
                        print("Digite um valor numérico válido.")
                break
            case "2":
                print("\n  Pagamento no crédito aprovado!")
                break
            case "3":
                print("\n  Pagamento no débito aprovado!")
                break
            case "4":
                print("\n  Chave Pix: lanchonete@digital.com")
                print("  Aguardando confirmação do Pix...")
                print("  Pix recebido!")
                break
            case _:
                print("Opção inválida.")


def encerrar(nome: str, tipo: str) -> None:
    if tipo == "retirada":
        print(f"\n  Obrigado, {nome}! Retire no balcão em instantes.")
    else:
        print(f"\n  Obrigado, {nome}! Seu pedido será entregue em breve.")
    print("=" * 45 + "\n")


# === FLUXO PRINCIPAL ===
def main() -> None:
    exibir_cabecalho()

    nome: str = obter_nome_cliente()
    fidelidade: bool = obter_fidelidade()
    tipo: str = obter_tipo_pedido()
    pedido: list = registrar_itens()
    valores: dict = calcular_total(pedido, fidelidade, tipo)

    exibir_resumo(nome, pedido, valores, fidelidade, tipo)
    obter_pagamento(valores["total"])
    encerrar(nome, tipo)


if __name__ == "__main__":
    main()
