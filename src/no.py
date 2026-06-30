"""Definição do nó da Árvore Binária de Busca.

Este módulo contém apenas a classe :class:`No`, que representa um único
elemento (nó) da árvore. A estrutura é implementada totalmente do zero,
sem o uso de bibliotecas prontas de estruturas de dados.
"""


class No:
    """Representa um nó da Árvore Binária de Busca.

    Cada nó guarda um valor inteiro e as referências para os seus dois
    filhos: o filho à esquerda (valores menores) e o filho à direita
    (valores maiores). Ao ser criado, um nó é sempre uma folha, ou seja,
    ainda não possui filhos.

    Atributos:
        valor (int): o valor armazenado no nó.
        esquerda (No | None): referência para o filho à esquerda.
        direita (No | None): referência para o filho à direita.
    """

    def __init__(self, valor):
        """Cria um novo nó já como folha (sem filhos).

        Args:
            valor (int): o valor a ser armazenado no nó.
        """
        self.valor = valor
        self.esquerda = None
        self.direita = None

    def __repr__(self):
        """Retorna uma representação textual útil para depuração."""
        return f"No({self.valor})"
