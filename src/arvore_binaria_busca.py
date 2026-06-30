"""Implementação de uma Árvore Binária de Busca (BST).

A Árvore Binária de Busca é implementada manualmente, do zero, sem o uso de
qualquer biblioteca pronta de estrutura de dados ou de árvore. Toda a lógica
de inserção, busca, remoção e percursos foi escrita à mão.

Propriedade da Árvore Binária de Busca (BST):
    Para cada nó da árvore:
        - todos os valores da subárvore da ESQUERDA são MENORES que o valor
          do nó;
        - todos os valores da subárvore da DIREITA são MAIORES que o valor
          do nó.

Decisões de projeto:
    - Valores REPETIDOS são IGNORADOS (não são inseridos novamente).
    - Convenção de altura:
        * árvore vazia .......... altura = -1;
        * árvore só com a raiz .. altura =  0.
    - A remoção de um nó com DOIS filhos usa o SUCESSOR EM-ORDEM (o menor
      valor da subárvore da direita) para substituir o valor removido.
"""

from src.no import No


class ArvoreBinariaBusca:
    """Árvore Binária de Busca de números inteiros.

    A árvore mantém apenas a referência para a raiz. Todas as demais
    operações são feitas a partir dela, normalmente por meio de métodos
    auxiliares (privados) recursivos.

    Atributos:
        raiz (No | None): o nó raiz da árvore; ``None`` quando a árvore
            está vazia.
    """

    def __init__(self):
        """Cria uma árvore inicialmente vazia."""
        self.raiz = None

    # ------------------------------------------------------------------ #
    # Verificação de árvore vazia
    # ------------------------------------------------------------------ #
    def esta_vazia(self):
        """Informa se a árvore está vazia.

        Returns:
            bool: ``True`` se a árvore não possui nenhum nó; ``False`` caso
            contrário.
        """
        return self.raiz is None

    # ------------------------------------------------------------------ #
    # Inserção
    # ------------------------------------------------------------------ #
    def inserir(self, valor):
        """Insere um valor na árvore mantendo a propriedade da BST.

        Valores repetidos são ignorados: se o valor já existir na árvore,
        nada é alterado.

        Args:
            valor (int): o valor a ser inserido.
        """
        self.raiz = self._inserir(self.raiz, valor)

    def _inserir(self, no, valor):
        """Insere ``valor`` na subárvore com raiz ``no`` (recursivo).

        Args:
            no (No | None): raiz da subárvore atual.
            valor (int): valor a ser inserido.

        Returns:
            No: a (nova) raiz da subárvore após a inserção.
        """
        # Caso base: chegamos a uma posição vazia -> criamos o nó aqui.
        if no is None:
            return No(valor)

        if valor < no.valor:
            # Menor: vai para a subárvore da esquerda.
            no.esquerda = self._inserir(no.esquerda, valor)
        elif valor > no.valor:
            # Maior: vai para a subárvore da direita.
            no.direita = self._inserir(no.direita, valor)
        # else: valor igual -> repetido, é ignorado (nada a fazer).

        return no

    # ------------------------------------------------------------------ #
    # Busca
    # ------------------------------------------------------------------ #
    def buscar(self, valor):
        """Verifica se um valor está presente na árvore.

        Args:
            valor (int): o valor procurado.

        Returns:
            bool: ``True`` se o valor existe na árvore; ``False`` caso
            contrário.
        """
        return self._buscar(self.raiz, valor)

    def _buscar(self, no, valor):
        """Procura ``valor`` na subárvore com raiz ``no`` (recursivo).

        Args:
            no (No | None): raiz da subárvore atual.
            valor (int): valor procurado.

        Returns:
            bool: ``True`` se encontrado; ``False`` caso contrário.
        """
        if no is None:
            # Chegamos ao fim de um caminho sem encontrar o valor.
            return False
        if valor == no.valor:
            return True
        if valor < no.valor:
            return self._buscar(no.esquerda, valor)
        return self._buscar(no.direita, valor)

    # ------------------------------------------------------------------ #
    # Remoção
    # ------------------------------------------------------------------ #
    def remover(self, valor):
        """Remove um valor da árvore, se ele existir.

        A remoção trata os três casos clássicos:
            1. nó folha (sem filhos);
            2. nó com apenas um filho;
            3. nó com dois filhos (usa o sucessor em-ordem).

        Remover um valor que não existe não causa erro: a árvore
        simplesmente permanece inalterada.

        Args:
            valor (int): o valor a ser removido.
        """
        self.raiz = self._remover(self.raiz, valor)

    def _remover(self, no, valor):
        """Remove ``valor`` da subárvore com raiz ``no`` (recursivo).

        Args:
            no (No | None): raiz da subárvore atual.
            valor (int): valor a ser removido.

        Returns:
            No | None: a (nova) raiz da subárvore após a remoção.
        """
        # Caso base: valor não encontrado -> nada muda.
        if no is None:
            return None

        if valor < no.valor:
            no.esquerda = self._remover(no.esquerda, valor)
        elif valor > no.valor:
            no.direita = self._remover(no.direita, valor)
        else:
            # Encontramos o nó a ser removido.

            # Caso 1 e 2: nó sem filho à esquerda (folha ou só filho direito).
            if no.esquerda is None:
                return no.direita
            # Caso 2: nó com apenas o filho à esquerda.
            if no.direita is None:
                return no.esquerda

            # Caso 3: nó com DOIS filhos.
            # Buscamos o sucessor em-ordem (menor valor da subárvore direita),
            # copiamos o seu valor para este nó e então removemos o sucessor.
            sucessor = self._menor_no(no.direita)
            no.valor = sucessor.valor
            no.direita = self._remover(no.direita, sucessor.valor)

        return no

    # ------------------------------------------------------------------ #
    # Menor e maior valor
    # ------------------------------------------------------------------ #
    def menor_valor(self):
        """Retorna o menor valor armazenado na árvore.

        Returns:
            int | None: o menor valor, ou ``None`` se a árvore estiver vazia.
        """
        if self.raiz is None:
            return None
        return self._menor_no(self.raiz).valor

    def maior_valor(self):
        """Retorna o maior valor armazenado na árvore.

        Returns:
            int | None: o maior valor, ou ``None`` se a árvore estiver vazia.
        """
        if self.raiz is None:
            return None
        # O maior valor está sempre o mais à direita possível.
        no = self.raiz
        while no.direita is not None:
            no = no.direita
        return no.valor

    def _menor_no(self, no):
        """Retorna o nó de menor valor da subárvore com raiz ``no``.

        O menor valor de uma BST está sempre o mais à esquerda possível.

        Args:
            no (No): raiz (não nula) da subárvore.

        Returns:
            No: o nó que contém o menor valor da subárvore.
        """
        atual = no
        while atual.esquerda is not None:
            atual = atual.esquerda
        return atual

    # ------------------------------------------------------------------ #
    # Percursos (travessias)
    # ------------------------------------------------------------------ #
    def pre_ordem(self):
        """Percurso em PRÉ-ORDEM: raiz, esquerda, direita.

        Returns:
            list[int]: lista com os valores na ordem de visita.
        """
        resultado = []
        self._pre_ordem(self.raiz, resultado)
        return resultado

    def _pre_ordem(self, no, resultado):
        """Auxiliar recursivo do percurso em pré-ordem.

        Args:
            no (No | None): raiz da subárvore atual.
            resultado (list[int]): lista acumuladora dos valores visitados.
        """
        if no is None:
            return
        resultado.append(no.valor)      # visita a raiz
        self._pre_ordem(no.esquerda, resultado)
        self._pre_ordem(no.direita, resultado)

    def em_ordem(self):
        """Percurso EM-ORDEM: esquerda, raiz, direita.

        Em uma BST, este percurso devolve os valores em ordem CRESCENTE.

        Returns:
            list[int]: lista com os valores em ordem crescente.
        """
        resultado = []
        self._em_ordem(self.raiz, resultado)
        return resultado

    def _em_ordem(self, no, resultado):
        """Auxiliar recursivo do percurso em-ordem.

        Args:
            no (No | None): raiz da subárvore atual.
            resultado (list[int]): lista acumuladora dos valores visitados.
        """
        if no is None:
            return
        self._em_ordem(no.esquerda, resultado)
        resultado.append(no.valor)      # visita a raiz
        self._em_ordem(no.direita, resultado)

    def pos_ordem(self):
        """Percurso em PÓS-ORDEM: esquerda, direita, raiz.

        Returns:
            list[int]: lista com os valores na ordem de visita.
        """
        resultado = []
        self._pos_ordem(self.raiz, resultado)
        return resultado

    def _pos_ordem(self, no, resultado):
        """Auxiliar recursivo do percurso em pós-ordem.

        Args:
            no (No | None): raiz da subárvore atual.
            resultado (list[int]): lista acumuladora dos valores visitados.
        """
        if no is None:
            return
        self._pos_ordem(no.esquerda, resultado)
        self._pos_ordem(no.direita, resultado)
        resultado.append(no.valor)      # visita a raiz

    # ------------------------------------------------------------------ #
    # Contagens e altura
    # ------------------------------------------------------------------ #
    def contar_nos(self):
        """Conta a quantidade total de nós da árvore.

        Returns:
            int: número de nós (0 se a árvore estiver vazia).
        """
        return self._contar_nos(self.raiz)

    def _contar_nos(self, no):
        """Auxiliar recursivo para contar nós.

        Args:
            no (No | None): raiz da subárvore atual.

        Returns:
            int: número de nós da subárvore.
        """
        if no is None:
            return 0
        return 1 + self._contar_nos(no.esquerda) + self._contar_nos(no.direita)

    def contar_folhas(self):
        """Conta a quantidade de folhas da árvore.

        Uma folha é um nó que não possui nenhum filho.

        Returns:
            int: número de folhas (0 se a árvore estiver vazia).
        """
        return self._contar_folhas(self.raiz)

    def _contar_folhas(self, no):
        """Auxiliar recursivo para contar folhas.

        Args:
            no (No | None): raiz da subárvore atual.

        Returns:
            int: número de folhas da subárvore.
        """
        if no is None:
            return 0
        # Nó sem filhos -> é uma folha.
        if no.esquerda is None and no.direita is None:
            return 1
        return self._contar_folhas(no.esquerda) + self._contar_folhas(no.direita)

    def altura(self):
        """Calcula a altura da árvore.

        Convenção adotada:
            - árvore vazia .......... altura = -1;
            - árvore só com a raiz .. altura =  0.

        A altura é o número de arestas no caminho mais longo da raiz até
        uma folha.

        Returns:
            int: a altura da árvore.
        """
        return self._altura(self.raiz)

    def _altura(self, no):
        """Auxiliar recursivo para calcular a altura.

        Args:
            no (No | None): raiz da subárvore atual.

        Returns:
            int: altura da subárvore (-1 quando ``no`` é ``None``).
        """
        if no is None:
            return -1
        altura_esquerda = self._altura(no.esquerda)
        altura_direita = self._altura(no.direita)
        return 1 + max(altura_esquerda, altura_direita)
