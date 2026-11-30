
import json


class Transacao:

    def __init__(self, descricao, valor, tipo):
        self.__descricao = descricao
        self.__valor = valor
        self.__tipo = tipo

    def get_descricao(self):
        return self.__descricao

    def get_valor(self):
        return self.__valor

    def get_tipo(self):
        return self.__tipo

    def alterar_valor(self, novo_valor):
        if novo_valor > 0:
            self.__valor = novo_valor
        else:
            print("Insira um valor maior que 0 (zero)")

    def exibir_transacao(self):
        print(f"""Descrição: {self.get_descricao()}
Valor: R$ {self.get_valor()}
Tipo: {self.get_tipo()}""")


class GerenciadorFinanceiro:

    def __init__(self):
        self.transacoes = []

    def salvar_transacoes(self):

        dados = []

        for transacao in self.transacoes:

            dados.append({
                "descricao": transacao.get_descricao(),
                "valor": transacao.get_valor(),
                "tipo": transacao.get_tipo()
            })

        try:
            with open("transacoes.json", "w", encoding="utf-8") as arquivo:
                json.dump(dados, arquivo, indent=4, ensure_ascii=False)

        except OSError:
            print("Erro ao salvar as transações.")

    def carregar_transacoes(self):

        self.transacoes = []

        try:
            with open("transacoes.json", "r", encoding="utf-8") as arquivo:
                dados = json.load(arquivo)

            for item in dados:

                try:
                    valor = float(item["valor"])

                    transacao = Transacao(
                        item["descricao"],
                        valor,
                        item["tipo"]
                    )

                    self.adicionar_transacao(transacao)

                except KeyError:
                    print("Transação ignorada: faltam informações.")
                    continue

                except ValueError:
                    print("Transação ignorada: valor inválido.")
                    continue

        except FileNotFoundError:
            print("Arquivo de transações não encontrado.")

        except json.JSONDecodeError:
            print("O arquivo JSON está vazio ou inválido.")
            self.transacoes = []

    def adicionar_transacao(self, transacao):
        self.transacoes.append(transacao)

    def excluir_transacao(self, transacao):

        if transacao in self.transacoes:
            self.transacoes.remove(transacao)
            return True

        return False

    def listar_transacoes(self):
        for transacao in self.transacoes:
            transacao.exibir_transacao()

    def calcular_receitas(self):
        total_receitas = 0

        for transacao in self.transacoes:
            if transacao.get_tipo() == "Receita":
                total_receitas += transacao.get_valor()

        return total_receitas

    def calcular_despesas(self):
        total_despesas = 0

        for transacao in self.transacoes:
            if transacao.get_tipo() == "Despesa":
                total_despesas += transacao.get_valor()

        return total_despesas

    def calcular_saldo(self):
        receitas = self.calcular_receitas()
        despesas = self.calcular_despesas()

        saldo = receitas - despesas

        return saldo
