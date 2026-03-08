from utilitarios import (
    cadastrar_categoria,
    cadastrar_transacao,
    saldo_total
)

#categorias

categoria_receitas = cadastrar_categoria("Receitas")
categoria_contas = cadastrar_categoria("Contas fixas")
categoria_lazer = cadastrar_categoria("Lazer")
categoria_viagens = cadastrar_categoria("Viagens")

#transações

cadastrar_transacao(
    descricao="Salário janeiro",
    valor=1000,
    categoria=categoria_receitas
)

cadastrar_transacao(
    descricao="mesada",
    valor=50,
    categoria=categoria_receitas
)

cadastrar_transacao(
    descricao="ingresso show",
    valor=-150,
    categoria=categoria_lazer
)

cadastrar_transacao(
    descricao="conta de luz",
    valor=-100,
    categoria=categoria_contas
)

cadastrar_transacao(
    descricao="disney",
    valor=-400,
    categoria=categoria_viagens
)

total = saldo_total()
print(f"saldo total: {total}")