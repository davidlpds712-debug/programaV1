# Sistema de Atendimento — Lanchonete Digital

Trabalho avaliativo — Fundamentos de Computadores (AV1)

---

## Descrição do Programa

Simulação de um sistema de atendimento de lanchonete que permite ao cliente montar seu pedido, escolher entre retirada ou entrega, aplicar desconto de fidelidade e realizar o pagamento.

---

## Lógica de Funcionamento (passo a passo)

```
1. Exibe boas-vindas
2. Solicita nome do cliente (entrada externa)
3. Pergunta se é cliente fidelidade (entrada externa → bool)
4. Pergunta tipo de pedido: retirada ou entrega (switch/match)
5. Exibe cardápio (dados internos do sistema)
6. Loop de adição de itens:
   └─ Lê código do item (str) e quantidade (int)
   └─ Calcula subtotal do item (float)
   └─ Adiciona à lista de pedidos
   └─ Repete até o cliente digitar 0
7. Calcula totais:
   ├─ if fidelidade → aplica 10% de desconto
   └─ if entrega:
       ├─ if subtotal >= R$50 → frete grátis
       └─ else → soma R$5,00 de taxa
8. Exibe resumo com subtotal, desconto, taxa e total
9. Solicita forma de pagamento (switch/match):
   ├─ Dinheiro → calcula troco
   ├─ Crédito / Débito → confirma
   └─ Pix → exibe chave e confirma
10. Exibe mensagem de encerramento
```

---

## Como Executar

**Pré-requisito:** Python 3.10 ou superior (necessário para `match/case`)

```bash
python app.py
```

---

## Exemplo de Uso

```
=============================================
       BEM-VINDO À LANCHONETE DIGITAL
=============================================
Seu nome: Maria
Você é cliente fidelidade? (s/n): s

Tipo de pedido:
  [1] Retirada no balcão
  [2] Entrega
Escolha: 2

--- MONTANDO SEU PEDIDO ---
  [1] X-Burguer             R$ 18.50
  [2] X-Frango              R$ 16.00
  ...

Código do item (ou 0 para finalizar): 1
Quantidade de 'X-Burguer': 2
  ✔ 2x X-Burguer adicionado(s).

Código do item (ou 0 para finalizar): 5
Quantidade de 'Refrigerante': 2
  ✔ 2x Refrigerante adicionado(s).

Código do item (ou 0 para finalizar): 0

=============================================
  PEDIDO DE: MARIA
=============================================
  2x X-Burguer             R$  37.00
  2x Refrigerante          R$  13.00
---------------------------------------------
  Subtotal:                R$  50.00
  Desconto fidelidade (10%):R$   5.00
  Taxa de entrega:              GRÁTIS
=============================================
  TOTAL:                   R$  45.00
=============================================
```

---

## Variáveis Utilizadas

| Variável | Tipo | Descrição |
|---|---|---|
| `nome` | `str` | Nome do cliente |
| `fidelidade` | `bool` | Se possui desconto de fidelidade |
| `tipo` | `str` | Tipo do pedido (retirada/entrega) |
| `quantidade` | `int` | Quantidade de cada item |
| `subtotal` | `float` | Soma dos itens antes de descontos |
| `desconto` | `float` | Valor do desconto fidelidade |
| `taxa` | `float` | Taxa de entrega |
| `total` | `float` | Valor final a pagar |
| `pedido` | `list` | Lista com todos os itens do pedido |
| `cardapio` | `dict` | Dados internos com itens e preços |

---

## Estruturas Condicionais Utilizadas

- **if / elif / else** — validações de entrada, cálculo de desconto e taxa de entrega
- **match / case (switch)** — seleção de tipo de pedido e forma de pagamento

---

## Referências

- Documentação oficial Python: https://docs.python.org/3/
- PEP 634 — Structural Pattern Matching (match/case): https://peps.python.org/pep-0634/
