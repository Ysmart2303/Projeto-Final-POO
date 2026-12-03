# Gerenciador Financeiro

Aplicacao desktop para controle simples de receitas e despesas, desenvolvida em Python com interface grafica usando **Tkinter** e conceitos de Programacao Orientada a Objetos.

O sistema permite cadastrar transacoes, selecionar itens na tabela, alterar valores, excluir registros e acompanhar o total de receitas, despesas e saldo. Os dados sao persistidos em um arquivo JSON.

## Funcionalidades

- Adicao de receitas e despesas;
- Descricao e valor para cada transacao;
- Validacao dos campos e dos valores informados;
- Alteracao do valor de uma transacao selecionada;
- Exclusao de transacoes com confirmacao;
- Calculo automatico de receitas, despesas e saldo;
- Cores do saldo conforme a situacao: positivo, negativo ou neutro;
- Persistencia dos dados em `transacoes.json`;
- Interface responsiva para diferentes tamanhos de janela;
- Rolagem de registros na tabela.

## Tecnologias utilizadas

- **Python 3**
- **Tkinter**: interface grafica;
- **ttk**: componentes e estilos da tabela;
- **JSON**: armazenamento local das transacoes;
- **Programacao Orientada a Objetos**.

## Estrutura do projeto

```text
Projeto-Final-POO/
|-- main/
|   |-- main.py        # Interface grafica e inicializacao da aplicacao
|   |-- funcoes.py     # Controlador das acoes da interface
|   `-- transacao.py   # Classes de transacao e gerenciamento financeiro
|-- transacoes.json    # Dados persistidos pela aplicacao
|-- LICENSE
`-- README.md
```

## Como executar

### 1. Requisitos

- Python 3 instalado;
- Tkinter disponivel no ambiente Python.

No Windows, o Python instalado pela distribuicao oficial normalmente ja inclui o Tkinter.

### 2. Clonar o repositorio

```bash
git clone https://github.com/Ysmart2303/Projeto-Final-POO.git
cd Projeto-Final-POO
```

### 3. Iniciar a aplicacao

Execute o programa pela raiz do projeto:

```bash
python main/main.py
```

Uma janela com o titulo **Gerenciador Financeiro** sera exibida.

## Como utilizar

1. Digite uma descricao no campo **Descricao**.
2. Informe o valor no campo **Valor (R$)**.
3. Selecione **Receita** ou **Despesa** no campo **Tipo**.
4. Clique em **Adicionar**.
5. Selecione uma linha da tabela para alterar ou excluir o registro.
6. Use **Alterar valor** para informar um novo valor em uma janela separada.
7. Use **Excluir** para remover o registro selecionado.

Os totais sao atualizados automaticamente apos adicionar, alterar ou excluir uma transacao.

## Formato dos dados

As transacoes sao armazenadas em [transacoes.json](transacoes.json). Exemplo:

```json
[
    {
        "descricao": "Salario",
        "valor": 2500.0,
        "tipo": "Receita"
    },
    {
        "descricao": "Aluguel",
        "valor": 800.0,
        "tipo": "Despesa"
    }
]
```

Os arquivos sao lidos na inicializacao da aplicacao e atualizados automaticamente quando ocorre uma adicao, alteracao ou exclusao.

## Organizacao e conceitos utilizados

### `Transacao`

Representa uma movimentacao financeira e protege seus atributos com membros privados. Tambem fornece metodos para consultar os dados e alterar o valor.

### `GerenciadorFinanceiro`

Mantem a lista de transacoes e implementa as operacoes de:

- adicionar;
- excluir;
- listar;
- salvar;
- carregar;
- calcular receitas;
- calcular despesas;
- calcular o saldo.

### `ControladorFinanceiro`

Conecta os eventos da interface grafica aos metodos do gerenciamento financeiro. E responsavel por validar entradas, atualizar a tabela e modificar os cards de resumo.

## Validacoes

- Todos os campos devem ser preenchidos;
- O valor precisa ser numerico;
- Virgula e ponto sao aceitos como separadores decimais;
- O valor deve ser maior que zero;
- Uma transacao precisa ser selecionada antes de alterar ou excluir;
- O arquivo JSON invalido ou vazio nao impede a inicializacao da interface.

## Observacoes

- Os dados sao armazenados no arquivo [transacoes.json](transacoes.json), localizado na raiz do projeto;
- Execute a aplicacao pela raiz do projeto para garantir que o JSON seja criado e carregado no local esperado;
- Ao excluir ou alterar uma transacao, a confirmacao e feita pela propria interface.

## Licenca

Este projeto esta licenciado sob os termos definidos no arquivo [LICENSE](LICENSE).