import tkinter as tk
from tkinter import messagebox
from tkinter import simpledialog

import transacao as tsc


class ControladorFinanceiro:

    def __init__(
        self,
        gerenciador,
        entrada_descricao,
        entrada_valor,
        combo_tipo,
        tabela,
        lbl_receitas,
        lbl_despesas,
        lbl_saldo
    ):
        self.gerenciador = gerenciador
        self.entrada_descricao = entrada_descricao
        self.entrada_valor = entrada_valor
        self.combo_tipo = combo_tipo
        self.tabela = tabela
        self.lbl_receitas = lbl_receitas
        self.lbl_despesas = lbl_despesas
        self.lbl_saldo = lbl_saldo

    def adicionar_transacao(self):

        descricao = self.entrada_descricao.get()
        valor = self.entrada_valor.get()
        tipo = self.combo_tipo.get()

        if not descricao or not valor or not tipo:
            messagebox.showerror(
                "Erro na criação de cadastro",
                "Preencha todos os campos!"
            )
            return

        try:
            valor = float(valor.replace(",", "."))
        except ValueError:
            messagebox.showerror(
                "Erro",
                "Digite um valor numérico válido!"
            )
            return

        if valor <= 0:
            messagebox.showerror(
                "Erro",
                "O valor deve ser maior que zero!"
            )
            return

        nova_transacao = tsc.Transacao(descricao, valor, tipo)
        self.gerenciador.adicionar_transacao(nova_transacao)
        self.gerenciador.salvar_transacoes()

        self.atualizar_tela()
        self.atualizar_resumo()

        self.entrada_descricao.delete(0, tk.END)
        self.entrada_valor.delete(0, tk.END)
        self.combo_tipo.set("")

    def alterar_valor(self):

        selecao = self.tabela.selection()

        if not selecao:
            messagebox.showwarning(
                "Aviso",
                "Selecione uma transação para alterar!"
            )
            return

        dados = self.tabela.item(selecao[0])
        valores = dados["values"]

        for transacao in self.gerenciador.transacoes:

            if (
                transacao.get_descricao() == valores[0]
                and transacao.get_valor() == float(valores[1])
                and transacao.get_tipo() == valores[2]
            ):

                novo_valor = simpledialog.askstring(
                    "Alterar valor",
                    "Digite o novo valor:"
                )

                if novo_valor is None:
                    return

                try:
                    novo_valor = float(novo_valor.replace(",", "."))

                except ValueError:
                    messagebox.showerror(
                        "Erro",
                        "Digite um valor numérico válido!"
                    )
                    return

                if novo_valor <= 0:
                    messagebox.showerror(
                        "Erro",
                        "O valor deve ser maior que zero!"
                    )
                    return

                transacao.alterar_valor(novo_valor)
                self.gerenciador.salvar_transacoes()
                break

        self.atualizar_tela()
        self.atualizar_resumo()

    def excluir_transacao(self):

        selecao = self.tabela.selection()

        if not selecao:
            messagebox.showwarning(
                "Aviso",
                "Selecione uma transação para excluir!"
            )
            return

        dados = self.tabela.item(selecao[0])
        valores = dados["values"]

        confirmar = messagebox.askyesno(
            "Confirmar exclusão",
            f"Tem certeza que deseja excluir a transação '{valores[0]}'?"
        )

        if confirmar == False:
            return

        for transacao in self.gerenciador.transacoes:

            if (
                transacao.get_descricao() == valores[0]
                and transacao.get_valor() == float(valores[1])
                and transacao.get_tipo() == valores[2]
            ):

                self.gerenciador.excluir_transacao(transacao)
                self.gerenciador.salvar_transacoes()
                break

        self.atualizar_tela()
        self.atualizar_resumo()

    def atualizar_tela(self):

        self.tabela.delete(*self.tabela.get_children())

        for transacao in self.gerenciador.transacoes:

            descricao = transacao.get_descricao()
            valor = transacao.get_valor()
            tipo = transacao.get_tipo()

            self.tabela.insert(
                "",
                "end",
                values=(descricao, valor, tipo)
            )

        quantidade = len(self.gerenciador.transacoes)
        altura_maxima = 5
        nova_altura = min(max(quantidade, 1), altura_maxima)
        self.tabela.configure(height=nova_altura)

    def atualizar_resumo(self):

        receitas = self.gerenciador.calcular_receitas()
        despesas = self.gerenciador.calcular_despesas()
        saldo = self.gerenciador.calcular_saldo()

        self.lbl_receitas.configure(
            text=f"R$ {receitas:.2f}"
        )

        self.lbl_despesas.configure(
            text=f"R$ {despesas:.2f}"
        )

        self.lbl_saldo.configure(
            text=f"R$ {saldo:.2f}"
        )

        if saldo > 0:
            cor_saldo = "#198754"

        elif saldo < 0:
            cor_saldo = "#DC3545"

        else:
            cor_saldo = "#263B5E"

        self.lbl_saldo.configure(
            fg=cor_saldo
        )
