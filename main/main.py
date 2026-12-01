
import tkinter as tk
from tkinter import ttk

import funcoes as fn
import transacao as tsc

aba = tk.Tk()
aba.title("Gerenciador Financeiro")
aba.geometry("600x500")
aba.minsize(360, 250)
aba.configure(bg = "#112645")


# CRIACAO DO GERENCIADOR

gerenciador = tsc.GerenciadorFinanceiro()


# ESTILO DA TABELA

estilo = ttk.Style()
estilo.theme_use("clam")

estilo.configure(
    "Treeview.Heading",
    font = ("Arial", 10, "bold"),
    background = "#112645",
    foreground = "white"
)

estilo.configure(
    "Treeview",
    font = ("Arial", 10),
    rowheight = 28
)


# TITULO

titulo = tk.Label(
    aba,
    text = "GERENCIADOR FINANCEIRO",
    font = ("Arial", 18, "bold"),
    bg = "#112645",
    fg = "#f0f2f5"
)

titulo.pack(pady = 5)


# CAMPOS

frame_campos = tk.Frame(
    aba,
    bg = "#435063",
    padx = 20,
    pady = 12
)

frame_campos.pack(
    fill = "x",
    padx = 20
)

tk.Label(
    frame_campos,
    text = "Descrição:",
    font = ("Arial", 10, "bold"),
    bg = "#435063",
    fg = "white"
).pack(anchor = "w")

entrada_descricao = tk.Entry(
    frame_campos,
    width = 40,
    font = ("Arial", 10)
)

entrada_descricao.pack(
    fill = "x",
    pady = 4
)

tk.Label(
    frame_campos,
    text = "Valor (R$):",
    font = ("Arial", 10, "bold"),
    bg = "#435063",
    fg = "white"
).pack(anchor = "w")

entrada_valor = tk.Entry(
    frame_campos,
    width = 40,
    font = ("Arial", 10)
)

entrada_valor.pack(
    fill = "x",
    pady = 4
)

tk.Label(
    frame_campos,
    text = "Tipo:",
    font = ("Arial", 10, "bold"),
    bg = "#435063",
    fg = "white"
).pack(anchor = "w")

combo_tipo = ttk.Combobox(
    frame_campos,
    values = ["Receita", "Despesa"],
    state = "readonly",
    width = 37
)

combo_tipo.pack(
    fill = "x",
    pady = 4
)


# BOTOES

frame_botoes = tk.Frame(
    aba,
    bg = "#112645",
)

frame_botoes.pack(
    fill = "x",
    padx = 20,
    pady = 12
)

frame_botoes.columnconfigure(0, weight = 1)
frame_botoes.columnconfigure(1, weight = 1)
frame_botoes.columnconfigure(2, weight = 1)


botao_adicionar = tk.Button(
    frame_botoes,
    text = "Adicionar",
    bg = "#198754",
    fg = "white",
    font = ("Arial", 9, "bold"),
    command = None
)

botao_adicionar.grid(
    row = 0, column = 0, sticky = "ew", padx = 5
)


botao_alterar = tk.Button(
    frame_botoes,
    text = "Alterar valor",
    bg = "#E0A800",
    fg = "black",
    font = ("Arial", 9, "bold"),
    command = None
)

botao_alterar.grid(
    row = 0, column = 1, sticky = "ew", padx = 5
)


botao_excluir = tk.Button(
    frame_botoes,
    text = "Excluir",
    bg = "#DC3545",
    fg = "white",
    font = ("Arial", 9, "bold"),
    command = None
)

botao_excluir.grid(
    row = 0, column = 2, sticky = "ew", padx = 5
)


# TABELA

frame_tabela = tk.Frame(aba)

frame_tabela.pack(
    fill = "x",
    padx = 20,
    pady = 10
)

tabela = ttk.Treeview(
    frame_tabela,
    columns = ("descricao", "valor", "tipo"),
    show = "headings",
    height = 1
)


# CONFIGURACAO DAS COLUNAS

tabela.heading("descricao", text = "Descrição")
tabela.heading("valor", text = "Valor")
tabela.heading("tipo", text = "Tipo")

tabela.column("descricao", width = 200)
tabela.column("valor", width = 150)
tabela.column("tipo", width = 150)


# BARRA DE ROLAGEM

scroll = ttk.Scrollbar(
    frame_tabela,
    orient = "vertical",
    command = tabela.yview
)

tabela.configure(
    yscrollcommand = scroll.set
)


# POSICIONAMENTO

tabela.pack(
    side = "left",
    fill = "x",
    expand = True
)

scroll.pack(
    side = "right",
    fill = "y"
)


# ROLAGEM DA TABELA PELO MOUSE

def rolar_tabela(event):

    tabela.yview_scroll(
        int(-1 * (event.delta / 120)),
        "units"
    )

tabela.bind("<MouseWheel>", rolar_tabela)


# RESUMO FINANCEIRO

# FRAME DOS CARDS

frame_cards = tk.Frame(
    aba,
    bg = "#112645"
)

frame_cards.pack(
    fill = "x",
    padx = 20,
    pady = 10
)

for coluna in range(3):
    frame_cards.columnconfigure(coluna, weight = 1)


# CARD DE RECEITAS

card_receitas = tk.Frame(
    frame_cards,
    bg = "#9A9EA5",
    padx = 3,
    pady = 10,
    height = 65
)

card_receitas.grid(
    row = 0,
    column = 0,
    padx = 3,
    sticky = "nsew"
)

card_receitas.grid_propagate(False)


# CARD DE DESPESAS

card_despesas = tk.Frame(
    frame_cards,
    bg = "#9A9EA5",
    padx = 3,
    pady = 10,
    height = 65
)

card_despesas.grid(
    row = 0,
    column = 1,
    padx = 3,
    sticky = "nsew"
)

card_despesas.grid_propagate(False)


# CARD DE SALDO

card_saldo = tk.Frame(
    frame_cards,
    bg = "#9A9EA5",
    padx = 3,
    pady = 10,
    height = 65
)

card_saldo.grid(
    row = 0,
    column = 2,
    padx = 3,
    sticky = "nsew"
)

card_saldo.grid_propagate(False)


# LABEL DE RECEITAS

lbl_titulo_receitas = tk.Label(
    card_receitas,
    text = "RECEITAS",
    font = ("Arial", 9, "bold"),
    bg = "#9A9EA5",
    fg = "#198754"
)

lbl_titulo_receitas.pack()

lbl_receitas = tk.Label(
    card_receitas,
    text = "R$ 0.00",
    font = ("Arial", 11, "bold"),
    bg = "#9A9EA5",
    fg = "#263B5E"
)

lbl_receitas.pack()


# LABEL DE DESPESAS

lbl_titulo_despesas = tk.Label(
    card_despesas,
    text = "DESPESAS",
    font = ("Arial", 9, "bold"),
    bg = "#9A9EA5",
    fg = "#DC3545"
)

lbl_titulo_despesas.pack()

lbl_despesas = tk.Label(
    card_despesas,
    text = "R$ 0.00",
    font = ("Arial", 11, "bold"),
    bg = "#9A9EA5",
    fg = "#263B5E"
)

lbl_despesas.pack()


# LABEL DE SALDO

lbl_titulo_saldo = tk.Label(
    card_saldo,
    text = "SALDO",
    font = ("Arial", 9, "bold"),
    bg = "#9A9EA5",
    fg = "#263B5E"
)

lbl_titulo_saldo.pack()

lbl_saldo = tk.Label(
    card_saldo,
    text = "R$ 0.00",
    font = ("Arial", 11, "bold"),
    bg = "#9A9EA5",
    fg = "#263B5E"
)

lbl_saldo.pack()


# VINCULAR OPERACOES DA INTERFACE
controlador = fn.ControladorFinanceiro(
    gerenciador,
    entrada_descricao,
    entrada_valor,
    combo_tipo,
    tabela,
    lbl_receitas,
    lbl_despesas,
    lbl_saldo
)

botao_adicionar.configure(command=controlador.adicionar_transacao)
botao_alterar.configure(command=controlador.alterar_valor)
botao_excluir.configure(command=controlador.excluir_transacao)


# RESPONSIVIDADE

def tamanho_tela(largura):

    if largura < 400:
        return "pequena"

    elif largura < 500:
        return "media"

    else:
        return "grande"


def responsividade(event):

    if event.widget != aba:
        return

    tamanho = tamanho_tela(event.width)


    # AJUSTAR TITULO

    if tamanho == "pequena":
        titulo.configure(font = ("Arial", 10, "bold"))

    elif tamanho == "media":
        titulo.configure(font = ("Arial", 14, "bold"))

    else:
        titulo.configure(font = ("Arial", 18, "bold"))


    # AJUSTAR CAMPOS

    if tamanho == "pequena":
        frame_campos.configure(padx = 8)

    else:
        frame_campos.configure(padx = 20)


    # AJUSTAR RESUMO

    if tamanho == "pequena":
        frame_cards.configure(padx = 5)

    else:
        frame_cards.configure(padx = 15)


    # AJUSTAR TABELA

    if tamanho == "pequena":

        tabela.column("descricao", width = 100)
        tabela.column("valor", width = 70)
        tabela.column("tipo", width = 70)

    else:

        tabela.column("descricao", width = 200)
        tabela.column("valor", width = 150)
        tabela.column("tipo", width = 150)


    # AJUSTAR FONTE DA TABELA

    if tamanho == "pequena":
        estilo.configure("Treeview", font = ("Arial", 8))

    else:
        estilo.configure("Treeview", font = ("Arial", 10))


    # AJUSTAR FONTE DOS CABECALHOS

    if tamanho == "pequena":

        estilo.configure(
            "Treeview.Heading",
            font = ("Arial", 8, "bold")
        )

    else:

        estilo.configure(
            "Treeview.Heading",
            font = ("Arial", 10, "bold")
        )


    # AJUSTAR FONTES DOS CARDS

    if tamanho == "pequena":

        lbl_titulo_receitas.configure(font = ("Arial", 7, "bold"))
        lbl_titulo_despesas.configure(font = ("Arial", 7, "bold"))
        lbl_titulo_saldo.configure(font = ("Arial", 7, "bold"))

        lbl_receitas.configure(font = ("Arial", 7, "bold"))
        lbl_despesas.configure(font = ("Arial", 7, "bold"))
        lbl_saldo.configure(font = ("Arial", 7, "bold"))

    else:

        lbl_titulo_receitas.configure(font = ("Arial", 9, "bold"))
        lbl_titulo_despesas.configure(font = ("Arial", 9, "bold"))
        lbl_titulo_saldo.configure(font = ("Arial", 9, "bold"))

        lbl_receitas.configure(font = ("Arial", 11, "bold"))
        lbl_despesas.configure(font = ("Arial", 11, "bold"))
        lbl_saldo.configure(font = ("Arial", 11, "bold"))


    # AJUSTAR BOTOES

    if tamanho == "pequena":

        botao_adicionar.grid(
            row = 0, column = 0, sticky = "", pady = 3
        )

        botao_alterar.grid(
            row = 1, column = 0, sticky = "", pady = 3
        )

        botao_excluir.grid(
            row = 2, column = 0, sticky = "", pady = 3
        )

        frame_botoes.columnconfigure(0, weight = 1)
        frame_botoes.columnconfigure(1, weight = 0)
        frame_botoes.columnconfigure(2, weight = 0)

    else:

        for coluna in range(3):
            frame_botoes.columnconfigure(coluna, weight = 1)

        botao_adicionar.grid(
            row = 0, column = 0, sticky = "ew", padx = 5
        )

        botao_alterar.grid(
            row = 0, column = 1, sticky = "ew", padx = 5
        )

        botao_excluir.grid(
            row = 0, column = 2, sticky = "ew", padx = 5
        )


# VINCULAR RESPONSIVIDADE
aba.bind("<Configure>", responsividade)


# CARREGAR TRANSACOES SALVAS
gerenciador.carregar_transacoes()


# ATUALIZAR INTERFACE
controlador.atualizar_tela()
controlador.atualizar_resumo()


# EXECUTAR PROGRAMA
aba.mainloop()
