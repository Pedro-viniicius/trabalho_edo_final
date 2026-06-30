# Relatório — Árvore Binária de Busca

**Disciplina:** Estruturas de Dados II

- **Aluno(a):** ____________________________
- **Instituição:** ____________________________
- **Professor(a):** ____________________________
- **Data:** 30/06/2026

---

## 1. Introdução

Este relatório descreve a implementação de uma **Árvore Binária de Busca**
(*Binary Search Tree* — BST), desenvolvida na linguagem **Python 3** como
trabalho da disciplina de Estruturas de Dados II.

Uma árvore binária de busca é uma estrutura de dados hierárquica em que cada
nó possui no máximo dois filhos e na qual os valores são organizados segundo
uma regra de ordenação. Essa organização permite realizar operações de busca,
inserção e remoção de forma eficiente, em geral muito mais rápida do que em
estruturas lineares como listas e vetores.

Toda a estrutura foi implementada **do zero**, sem o uso de bibliotecas
prontas de árvore ou de estruturas de dados.

## 2. Objetivo

O objetivo do trabalho é implementar uma Árvore Binária de Busca completa e
funcional, contemplando as seguintes operações:

- verificar se a árvore está vazia;
- inserir um valor;
- buscar um valor;
- remover um valor (tratando os três casos de remoção);
- encontrar o menor e o maior valor;
- percorrer a árvore em pré-ordem, em-ordem e pós-ordem;
- contar a quantidade de nós e de folhas;
- calcular a altura da árvore.

Além disso, o trabalho inclui um conjunto de testes que comprova o
funcionamento correto de cada operação.

## 3. Resumo da implementação

A solução foi organizada em duas classes principais:

- **`No`** (arquivo `src/no.py`): representa um nó da árvore. Cada nó guarda
  um `valor` e duas referências, `esquerda` e `direita`, para os seus filhos.
  Ao ser criado, um nó é sempre uma folha (filhos iguais a `None`).

- **`ArvoreBinariaBusca`** (arquivo `src/arvore_binaria_busca.py`): representa
  a árvore em si. Ela mantém apenas a referência para a `raiz`. A maior parte
  das operações é implementada por meio de **métodos auxiliares recursivos**
  (privados, com prefixo `_`), enquanto os métodos públicos oferecem uma
  interface simples para quem usa a árvore.

### 3.1. Decisões de projeto

- **Valores repetidos são ignorados.** Ao inserir um valor que já existe, a
  árvore não cria um novo nó; ela permanece inalterada. Dessa forma, cada
  valor aparece no máximo uma vez.

- **Remoção com dois filhos usa o sucessor em-ordem.** Quando o nó removido
  possui dois filhos, ele é substituído pelo **menor valor da subárvore da
  direita** (o sucessor em-ordem), e esse sucessor é então removido da sua
  posição original.

- **Convenção de altura:** árvore vazia tem altura `-1`; árvore só com a raiz
  tem altura `0`.

## 4. Explicação das principais operações

### 4.1. Inserção (`inserir`)

A inserção parte da raiz e desce pela árvore comparando o novo valor com o
valor de cada nó: se for **menor**, segue para a esquerda; se for **maior**,
segue para a direita. Ao encontrar uma posição vazia (`None`), o novo nó é
criado ali. Se o valor for **igual** a algum já existente, ele é ignorado.

### 4.2. Busca (`buscar`)

A busca também parte da raiz e usa a mesma lógica de comparação: vai para a
esquerda quando o valor procurado é menor e para a direita quando é maior. Se
encontrar o valor, retorna `True`; se chegar a uma posição vazia, retorna
`False`. A cada comparação, metade da árvore (em uma árvore balanceada) é
descartada.

### 4.3. Remoção (`remover`)

A remoção localiza o nó e trata três casos (detalhados na seção 6). Remover um
valor inexistente não causa erro: a árvore simplesmente não muda.

### 4.4. Menor e maior valor (`menor_valor` / `maior_valor`)

O **menor** valor está sempre no nó mais à esquerda possível; o **maior**, no
nó mais à direita possível. Em uma árvore vazia, ambos retornam `None`.

### 4.5. Percursos (`pre_ordem`, `em_ordem`, `pos_ordem`)

- **Pré-ordem:** visita raiz, depois esquerda, depois direita.
- **Em-ordem:** visita esquerda, depois raiz, depois direita — produz os
  valores em **ordem crescente**.
- **Pós-ordem:** visita esquerda, depois direita, depois raiz.

Os três retornam listas de inteiros.

### 4.6. Contagens e altura (`contar_nos`, `contar_folhas`, `altura`)

- `contar_nos`: soma 1 para o nó atual mais a contagem das duas subárvores.
- `contar_folhas`: conta os nós que não possuem nenhum filho.
- `altura`: retorna o número de arestas no caminho mais longo da raiz até uma
  folha (com a convenção de `-1` para a árvore vazia).

## 5. Casos de teste e resultados esperados

Os testes estão em `testes/executar_testes.py` e cobrem todas as operações.
A tabela a seguir resume os casos e os resultados esperados:

| Teste | Descrição | Resultado esperado |
|-------|-----------|--------------------|
| 1 | Inserção de 10, 5, 15, 2, 7, 12, 20 | Em-ordem: 2 5 7 10 12 15 20; Pré: 10 5 2 7 15 12 20; Pós: 2 7 5 12 20 15 10; Altura 2; Nós 7; Folhas 4 |
| 2 | Buscas na árvore do teste 1 | 7 → True; 12 → True; 99 → False; 1 → False |
| 3 | Menor e maior valor | Menor 2; Maior 20 |
| 4 | Remover folha (2) | Em-ordem: 5 7 10 12 15 20 |
| 5 | Remover nó com um filho (7), em 10,5,15,2,7,6 | Em-ordem: 2 5 6 10 15 |
| 6 | Remover nó com dois filhos (10) | Sucessor 12 assume; Em-ordem: 2 5 7 12 15 20 |
| 7 | Inserção já ordenada (1,2,3,4,5) | Em-ordem: 1 2 3 4 5; Altura 4; Nós 5; Folhas 1 |

Na execução, todos os 20 itens verificados resultaram em `[OK]`, e o resumo
final indicou **0 falhas**. A saída completa está em `saida/saida_testes.txt`.

## 6. Os três casos de remoção

A remoção de um nó pode ocorrer em três situações:

1. **Nó folha (sem filhos):** o nó é removido diretamente, sem afetar o
   restante da árvore.

2. **Nó com apenas um filho:** o nó é removido e o seu único filho ocupa o
   lugar dele, mantendo a ligação com o nó pai.

3. **Nó com dois filhos:** não é possível simplesmente remover o nó, pois ele
   tem duas subárvores. A solução adotada é substituir o valor do nó pelo do
   seu **sucessor em-ordem** — o **menor valor da subárvore da direita** — e,
   em seguida, remover esse sucessor da sua posição original (que cai sempre
   em um dos dois casos mais simples). Essa estratégia preserva a propriedade
   da BST.

## 7. Perguntas obrigatórias

### 7.1. Por que o percurso em-ordem de uma BST gera os valores em ordem crescente?

Porque o percurso em-ordem visita os nós na sequência **esquerda → raiz →
direita**. Pela propriedade da BST, todos os valores à esquerda de um nó são
menores que ele, e todos os à direita são maiores. Assim, ao visitar primeiro
toda a subárvore esquerda (valores menores), depois a raiz, e por fim a
subárvore direita (valores maiores) — e ao aplicar essa mesma regra
recursivamente em cada subárvore — os valores são emitidos do menor para o
maior, ou seja, em ordem crescente.

### 7.2. Qual a diferença entre uma árvore binária comum e uma árvore binária de busca?

Uma **árvore binária comum** apenas estabelece que cada nó tem no máximo dois
filhos, **sem nenhuma regra sobre os valores**: um filho pode conter qualquer
valor, maior ou menor que o pai. Já a **árvore binária de busca** acrescenta a
**propriedade de ordenação**: para todo nó, os valores à esquerda são menores
e os à direita são maiores. É justamente essa ordenação que permite buscas,
inserções e remoções eficientes na BST, algo que a árvore binária comum não
garante.

### 7.3. Por que a altura da árvore influencia o desempenho?

Porque as operações de busca, inserção e remoção percorrem um **caminho da
raiz até um nó (ou folha)**, e o comprimento máximo desse caminho é a
**altura** da árvore. Quanto menor a altura, menos comparações são
necessárias. Em uma árvore **balanceada**, a altura é proporcional a
`log n`, então as operações custam `O(log n)`. Em uma árvore **degenerada**
(que vira praticamente uma lista), a altura é proporcional a `n`, e as
operações custam `O(n)`. Por isso, a altura é o fator que determina o
desempenho.

### 7.4. O que acontece quando os valores são inseridos já ordenados?

Quando os valores são inseridos **já em ordem crescente** (ou decrescente),
cada novo valor é sempre maior (ou sempre menor) que todos os anteriores. Isso
faz com que cada nó tenha apenas um filho, sempre do mesmo lado, gerando uma
**árvore degenerada** — uma estrutura que se comporta como uma **lista
encadeada**. Nesse caso, a altura passa a ser `n - 1` e as operações perdem a
eficiência, custando `O(n)`. No Teste 7, ao inserir 1, 2, 3, 4, 5, obtém-se
uma árvore com altura 4 e apenas uma folha, exatamente esse cenário.

### 7.5. Qual o custo médio esperado para busca em uma BST balanceada?

O custo médio é **`O(log n)`**, onde `n` é a quantidade de nós. Em uma árvore
balanceada, cada comparação elimina aproximadamente metade dos nós restantes,
de modo que o número de comparações cresce de forma logarítmica em relação ao
tamanho da árvore.

### 7.6. Qual o pior caso para busca em uma BST degenerada?

O pior caso é **`O(n)`**. Em uma árvore degenerada (por exemplo, construída a
partir de valores já ordenados), a estrutura se comporta como uma lista
encadeada; assim, buscar um valor pode exigir percorrer todos os `n` nós, um
a um.

### 7.7. Explique os três casos de remoção.

1. **Folha:** o nó não tem filhos e é removido diretamente.
2. **Um filho:** o nó é removido e seu único filho assume a posição dele.
3. **Dois filhos:** o valor do nó é substituído pelo do **sucessor em-ordem**
   (menor valor da subárvore direita), e esse sucessor é removido de sua
   posição original. Isso mantém a propriedade da BST.

## 8. Conclusão

A implementação atendeu a todos os requisitos propostos: a Árvore Binária de
Busca foi construída do zero, com todas as operações exigidas, e validada por
um conjunto completo de testes que conferem os resultados esperados. Os testes
confirmaram o correto funcionamento das inserções, buscas, remoções (nos três
casos), percursos, contagens e do cálculo de altura.

O trabalho também evidenciou, na prática, a importância da **altura** para o
desempenho: quando os dados são inseridos já ordenados, a árvore degenera e
perde eficiência, reforçando o motivo pelo qual, em aplicações reais, são
usadas árvores **balanceadas**.

Reforça-se, por fim, que **valores repetidos foram ignorados** e que a
**remoção de nós com dois filhos utiliza o sucessor em-ordem**, conforme as
decisões de projeto descritas neste relatório.
