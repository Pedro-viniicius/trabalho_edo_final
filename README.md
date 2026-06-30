# Árvore Binária de Busca (BST)

Projeto da disciplina **Estruturas de Dados II**.

- **Aluno(a):** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
- **Instituição:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
- **Professor(a):** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
- **Disciplina:** Estruturas de Dados II
- **Data:** 30/06/2026

> Os campos acima são *placeholders*: substitua pelos seus dados antes de entregar.

---

## 1. Contexto do projeto

Este projeto implementa, **do zero**, uma **Árvore Binária de Busca**
(*Binary Search Tree* — BST) na linguagem **Python 3**. O objetivo é
demonstrar, na prática, a construção da estrutura e de suas principais
operações, atendendo aos requisitos da disciplina de Estruturas de Dados II.

> **Nenhuma biblioteca pronta de árvore ou de estrutura de dados foi
> utilizada.** Toda a lógica (inserção, busca, remoção, percursos, contagens
> e altura) foi escrita manualmente.

---

## 2. O que é uma Árvore Binária de Busca?

Uma **árvore binária** é uma estrutura de dados em que cada nó possui, no
máximo, dois filhos: um filho à **esquerda** e um filho à **direita**.

Uma **Árvore Binária de Busca (BST)** é uma árvore binária que mantém os
elementos **ordenados** de acordo com uma regra bem definida, o que torna
buscas, inserções e remoções eficientes.

### 2.1. A propriedade da BST

Para **todo** nó da árvore:

- todos os valores na **subárvore da esquerda** são **menores** que o valor
  do nó;
- todos os valores na **subárvore da direita** são **maiores** que o valor
  do nó.

Em resumo: **menores à esquerda, maiores à direita**. Essa propriedade vale
recursivamente para todas as subárvores.

---

## 3. Estrutura do projeto

```
bst-projeto/
├── README.md                      # este arquivo
├── src/
│   ├── __init__.py
│   ├── no.py                      # classe No (nó da árvore)
│   └── arvore_binaria_busca.py    # classe ArvoreBinariaBusca (a BST)
├── testes/
│   ├── __init__.py
│   └── executar_testes.py         # executa todos os testes obrigatórios
├── saida/
│   └── saida_testes.txt           # saída dos testes (gerada ao executar)
└── docs/
    ├── relatorio.md               # relatório acadêmico (texto-fonte)
    ├── gerar_pdf.py               # gerador de PDF em Python puro
    └── relatorio.pdf              # relatório em PDF (gerado)
```

---

## 4. Como executar o projeto

Pré-requisito: **Python 3** instalado (o projeto foi testado com Python 3.14,
mas funciona em qualquer Python 3 recente). Não há dependências externas.

Todos os comandos abaixo devem ser executados **dentro da pasta
`bst-projeto/`**.

### 4.1. Executar os testes

```bash
python3 testes/executar_testes.py
```

Caso o comando `python3` não exista no seu sistema, tente:

```bash
python testes/executar_testes.py
```

Ao rodar, o programa:

- imprime no terminal todos os resultados, em Português;
- mostra `[OK]` ou `[FALHOU]` para cada verificação;
- grava/atualiza o arquivo `saida/saida_testes.txt`;
- apresenta um resumo final (quantas verificações passaram e falharam).

### 4.2. Usar a árvore em outro código

```python
from src.arvore_binaria_busca import ArvoreBinariaBusca

arvore = ArvoreBinariaBusca()
for valor in [10, 5, 15, 2, 7]:
    arvore.inserir(valor)

print(arvore.em_ordem())   # [2, 5, 7, 10, 15]
print(arvore.buscar(7))    # True
print(arvore.altura())     # 2
```

---

## 5. Operações implementadas

| Operação                       | Método                  | Descrição                                            |
|--------------------------------|-------------------------|------------------------------------------------------|
| Verificar se está vazia        | `esta_vazia()`          | Retorna `True` se a árvore não tem nós.              |
| Inserir valor                  | `inserir(valor)`        | Insere mantendo a propriedade da BST.               |
| Buscar valor                   | `buscar(valor)`         | Retorna `True`/`False`.                              |
| Remover valor                  | `remover(valor)`        | Remove o valor tratando os três casos.              |
| Menor valor                    | `menor_valor()`         | Retorna o menor valor (`None` se vazia).            |
| Maior valor                    | `maior_valor()`         | Retorna o maior valor (`None` se vazia).            |
| Percurso pré-ordem             | `pre_ordem()`           | Lista: raiz, esquerda, direita.                     |
| Percurso em-ordem              | `em_ordem()`            | Lista em ordem **crescente**.                       |
| Percurso pós-ordem             | `pos_ordem()`           | Lista: esquerda, direita, raiz.                     |
| Contar nós                     | `contar_nos()`          | Número total de nós.                                 |
| Contar folhas                  | `contar_folhas()`       | Número de nós sem filhos.                            |
| Calcular altura                | `altura()`              | Altura da árvore (ver convenção abaixo).            |

---

## 6. Valores repetidos são ignorados

Por decisão de projeto, **valores repetidos são ignorados**. Se um valor que
já existe na árvore for inserido novamente, a árvore permanece inalterada
(nenhum nó duplicado é criado). Assim, cada valor aparece **no máximo uma
vez** na árvore.

---

## 7. Convenção de altura

A **altura** é o número de arestas no caminho mais longo da raiz até uma
folha. As convenções adotadas neste projeto são:

- árvore **vazia** → altura = **-1**;
- árvore **só com a raiz** → altura = **0**.

---

## 8. Os três casos de remoção

A remoção de um valor pode cair em um dos três casos abaixo:

1. **Nó folha** (sem filhos): o nó é simplesmente removido.
2. **Nó com apenas um filho**: o nó é removido e o seu único filho assume o
   lugar dele.
3. **Nó com dois filhos**: o nó é substituído pelo seu **sucessor em-ordem**,
   isto é, o **menor valor da subárvore da direita**. Depois, esse sucessor é
   removido da sua posição original. Essa estratégia preserva a propriedade
   da BST.

> Remover um valor que **não existe** na árvore **não causa erro**: a árvore
> apenas continua inalterada.

---

## 9. Saída esperada

Ao executar `python3 testes/executar_testes.py`, a saída segue o formato:

```
=== INSERINDO VALORES ===
10 5 15 2 7 12 20

=== PERCURSOS ===
Pré-ordem: 10 5 2 7 15 12 20
Em-ordem: 2 5 7 10 12 15 20
Pós-ordem: 2 7 5 12 20 15 10

=== INFORMAÇÕES ===
Altura: 2
Quantidade de nós: 7
Quantidade de folhas: 4
Menor valor: 2
Maior valor: 20

=== BUSCAS ===
Buscar 7: encontrado
Buscar 99: não encontrado

=== REMOÇÃO ===
Removendo 2
Em-ordem: 5 7 10 12 15 20
```

A saída completa, com todos os 7 testes e o resumo final, fica registrada em
[`saida/saida_testes.txt`](saida/saida_testes.txt).

---

## 10. Relatório em PDF

O relatório acadêmico está em [`docs/relatorio.md`](docs/relatorio.md) e a
versão em PDF em [`docs/relatorio.pdf`](docs/relatorio.pdf).

### 10.1. Gerar/atualizar o PDF (sem dependências)

Como o ambiente pode não ter ferramentas de conversão instaladas, este
projeto inclui um **gerador de PDF próprio, em Python puro** (sem bibliotecas
externas):

```bash
python3 docs/gerar_pdf.py
```

Isso lê `docs/relatorio.md` e (re)gera `docs/relatorio.pdf`.

### 10.2. Alternativa: usar o pandoc (opcional)

Se você tiver o [pandoc](https://pandoc.org/) instalado, pode gerar uma
versão com formatação mais elaborada:

```bash
pandoc docs/relatorio.md -o docs/relatorio.pdf
```

---

## 11. Observação final

Nenhuma biblioteca pronta de árvore ou de estrutura de dados foi utilizada.
A Árvore Binária de Busca, todas as suas operações e até o gerador de PDF do
relatório foram implementados manualmente, usando apenas a biblioteca padrão
do Python.
