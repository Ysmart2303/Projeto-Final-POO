import tkinter as tk
from tkinter import ttk

import funcoes as fn
import transacao as tsc

aba = tk.Tk()
aba.title("Gerenciador Financeiro")
aba.geometry("600x500")
aba.minsize(360, 250)
aba.configure(bg="#112645")


# CRIACAO DO GERENCIADOR

gerenciador = tsc.GerenciadorFinanceiro()


# ESTILO DA TABELA

estilo = ttk.Style()
estilo.theme_use("clam")

estilo.configure(
    "Treeview.Heading",
    font=("Arial", 10, "bold"),
    background="#112645",
    foreground="white"
)

estilo.configure(
    "Treeview",
    font=("Arial", 10),
    rowheight=28
)


# CONTAINER CENTRAL FIXO (NAO ESTICA)

frame_container = tk.Frame(
    aba,
    bg="#112645"
)
frame_container.pack(expand=True)


# TITULO

titulo = tk.Label(
    frame_container,
    text="GERENCIADOR FINANCEIRO",
    font=("Arial", 18, "bold"),
    bg="#112645",
    fg="#f0f2f5"
)
titulo.pack(pady=5)


# CAMPOS

frame_campos = tk.Frame(
    frame_container,
    bg="#435063",
    padx=20,
    pady=12
)
frame_campos.pack(pady=5)

tk.Label(
    frame_campos,
    text="Descrição:",
    font=("Arial", 10, "bold"),
    bg="#435063",
    fg="white"
).pack(anchor="w")

entrada_descricao = tk.Entry(
    frame_campos,
    width=40,
    font=("Arial", 10)
)
entrada_descricao.pack(pady=4)

tk.Label(
    frame_campos,
    text="Valor (R$):",
    font=("Arial", 10, "bold"),
    bg="#435063",
    fg="white"
).pack(anchor="w")

entrada_valor = tk.Entry(
    frame_campos,
    width=40,
    font=("Arial", 10)
)
entrada_valor.pack(pady=4)

tk.Label(
    frame_campos,
    text="Tipo:",
    font=("Arial", 10, "bold"),
    bg="#435063",
    fg="white"
).pack(anchor="w")

combo_tipo = ttk.Combobox(
    frame_campos,
    values=["Receita", "Despesa"],
    state="readonly",
    width=37
)
combo_tipo.pack(pady=4)


# BOTOES

frame_botoes = tk.Frame(
    frame_container,
    bg="#112645",
)
frame_botoes.pack(pady=12)

botao_adicionar = tk.Button(
    frame_botoes,
    text="Adicionar",
    bg="#198754",
    fg="white",
    font=("Arial", 9, "bold"),
    width=12,
    command=None
)
botao_adicionar.grid(row=0, column=0, padx=5)

botao_alterar = tk.Button(
    frame_botoes,
    text="Alterar valor",
    bg="#E0A800",
    fg="white",
    font=("Arial", 9, "bold"),
    width=12,
    command=None
)
botao_alterar.grid(row=0, column=1, padx=5)

botao_excluir = tk.Button(
    frame_botoes,
    text="Excluir",
    bg="#DC3545",
    fg="white",
    font=("Arial", 9, "bold"),
    width=12,
    command=None
)
botao_excluir.grid(row=0, column=2, padx=5)


# TABELA

frame_tabela = tk.Frame(
    frame_container,
    bg="#112645"
)
frame_tabela.pack(pady=10)

tabela = ttk.Treeview(
    frame_tabela,
    columns=("descricao", "valor", "tipo"),
    show="headings",
    height=1
)


# CONFIGURACAO DAS COLUNAS

tabela.heading("descricao", text="Descrição")
tabela.heading("valor", text="Valor")
tabela.heading("tipo", text="Tipo")

tabela.column("descricao", width=200, stretch=False)
tabela.column("valor", width=150, stretch=False)
tabela.column("tipo", width=150, stretch=False)


# BARRA DE ROLAGEM

scroll = ttk.Scrollbar(
    frame_tabela,
    orient="vertical",
    command=tabela.yview
)

tabela.configure(yscrollcommand=scroll.set)


# POSICIONAMENTO

tabela.pack(side="left")
scroll.pack(side="right", fill="y")


# ROLAGEM DA TABELA PELO MOUSE

def rolar_tabela(event):
    tabela.yview_scroll(
        int(-1 * (event.delta / 120)),
        "units"
    )

tabela.bind("<MouseWheel>", rolar_tabela)


# RESUMO FINANCEIRO

frame_cards = tk.Frame(
    frame_container,
    bg="#112645"
)
frame_cards.pack(pady=10)


# CARD DE RECEITAS

card_receitas = tk.Frame(
    frame_cards,
    bg="#9A9EA5",
    padx=3,
    pady=10,
    width=150,
    height=65
)
card_receitas.grid(row=0, column=0, padx=4)
card_receitas.grid_propagate(False)
card_receitas.pack_propagate(False)


# CARD DE DESPESAS

card_despesas = tk.Frame(
    frame_cards,
    bg="#9A9EA5",
    padx=3,
    pady=10,
    width=150,
    height=65
)
card_despesas.grid(row=0, column=1, padx=4)
card_despesas.grid_propagate(False)
card_despesas.pack_propagate(False)


# CARD DE SALDO

card_saldo = tk.Frame(
    frame_cards,
    bg="#9A9EA5",
    padx=3,
    pady=10,
    width=150,
    height=65
)
card_saldo.grid(row=0, column=2, padx=4)
card_saldo.grid_propagate(False)
card_saldo.pack_propagate(False)


# LABEL DE RECEITAS

lbl_titulo_receitas = tk.Label(
    card_receitas,
    text="RECEITAS",
    font=("Arial", 9, "bold"),
    bg="#9A9EA5",
    fg="#198754"
)
lbl_titulo_receitas.pack()

lbl_receitas = tk.Label(
    card_receitas,
    text="R$ 0.00",
    font=("Arial", 11, "bold"),
    bg="#9A9EA5",
    fg="#263B5E"
)
lbl_receitas.pack()


# LABEL DE DESPESAS

lbl_titulo_despesas = tk.Label(
    card_despesas,
    text="DESPESAS",
    font=("Arial", 9, "bold"),
    bg="#9A9EA5",
    fg="#DC3545"
)
lbl_titulo_despesas.pack()

lbl_despesas = tk.Label(
    card_despesas,
    text="R$ 0.00",
    font=("Arial", 11, "bold"),
    bg="#9A9EA5",
    fg="#263B5E"
)
lbl_despesas.pack()


# LABEL DE SALDO

lbl_titulo_saldo = tk.Label(
    card_saldo,
    text="SALDO",
    font=("Arial", 9, "bold"),
    bg="#9A9EA5",
    fg="#263B5E"
)
lbl_titulo_saldo.pack()

lbl_saldo = tk.Label(
    card_saldo,
    text="R$ 0.00",
    font=("Arial", 11, "bold"),
    bg="#9A9EA5",
    fg="#263B5E"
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


# AJUSTE SUAVE EM TELAS PEQUENAS (SEM ESTICAR)

def tamanho_tela(largura):
    if largura < 420:
        return "pequena"
    elif largura < 520:
        return "media"
    else:
        return "grande"


def responsividade(event):
    if event.widget != aba:
        return

    tamanho = tamanho_tela(event.width)

    if tamanho == "pequena":
        titulo.configure(font=("Arial", 12, "bold"))
        estilo.configure("Treeview", font=("Arial", 8))
        estilo.configure("Treeview.Heading", font=("Arial", 8, "bold"))

        botao_adicionar.grid(row=0, column=0, pady=3, padx=5)
        botao_alterar.grid(row=1, column=0, pady=3, padx=5)
        botao_excluir.grid(row=2, column=0, pady=3, padx=5)

    elif tamanho == "media":
        titulo.configure(font=("Arial", 15, "bold"))
        estilo.configure("Treeview", font=("Arial", 9))
        estilo.configure("Treeview.Heading", font=("Arial", 9, "bold"))

        botao_adicionar.grid(row=0, column=0, pady=0, padx=5)
        botao_alterar.grid(row=0, column=1, pady=0, padx=5)
        botao_excluir.grid(row=0, column=2, pady=0, padx=5)

    else:
        titulo.configure(font=("Arial", 18, "bold"))
        estilo.configure("Treeview", font=("Arial", 10))
        estilo.configure("Treeview.Heading", font=("Arial", 10, "bold"))

        botao_adicionar.grid(row=0, column=0, pady=0, padx=5)
        botao_alterar.grid(row=0, column=1, pady=0, padx=5)
        botao_excluir.grid(row=0, column=2, pady=0, padx=5)


aba.bind("<Configure>", responsividade)


# CARREGAR TRANSACOES SALVAS
gerenciador.carregar_transacoes()


# ATUALIZAR INTERFACE
controlador.atualizar_tela()
controlador.atualizar_resumo()


# EXECUTAR PROGRAMA
aba.mainloop()