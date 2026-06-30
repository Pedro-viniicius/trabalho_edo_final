"""Execução de todos os casos de teste obrigatórios da Árvore Binária de Busca.

Este script:
    - executa os 7 casos de teste exigidos pelo professor;
    - imprime os resultados de forma organizada, em Português;
    - compara, para cada verificação, o resultado OBTIDO com o ESPERADO,
      mostrando "OK" ou "FALHOU";
    - grava toda a saída em ``saida/saida_testes.txt``;
    - apresenta, ao final, um resumo com o total de verificações que
      passaram e que falharam.

Como executar (a partir da pasta ``bst-projeto/``):

    python3 testes/executar_testes.py
"""

import os
import sys

# Garante que o pacote ``src`` seja encontrado independentemente de onde o
# script for chamado: adicionamos a raiz do projeto ao caminho de busca.
RAIZ_PROJETO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if RAIZ_PROJETO not in sys.path:
    sys.path.insert(0, RAIZ_PROJETO)

from src.arvore_binaria_busca import ArvoreBinariaBusca  # noqa: E402


# Caminho do arquivo de saída: bst-projeto/saida/saida_testes.txt
CAMINHO_SAIDA = os.path.join(RAIZ_PROJETO, "saida", "saida_testes.txt")


class Relator:
    """Acumula as mensagens e escreve, ao mesmo tempo, no terminal e no arquivo.

    Também mantém a contagem de verificações que passaram e que falharam,
    permitindo montar o resumo final.
    """

    def __init__(self):
        self.linhas = []        # todas as linhas escritas (para o arquivo)
        self.passou = 0         # quantidade de verificações com "OK"
        self.falhou = 0         # quantidade de verificações com "FALHOU"

    def escrever(self, texto=""):
        """Imprime ``texto`` no terminal e guarda para gravar no arquivo."""
        print(texto)
        self.linhas.append(texto)

    def secao(self, titulo):
        """Escreve um cabeçalho de seção no formato ``=== TITULO ===``."""
        self.escrever()
        self.escrever(f"=== {titulo} ===")

    def verificar(self, descricao, obtido, esperado):
        """Compara ``obtido`` com ``esperado`` e registra OK/FALHOU.

        Args:
            descricao (str): texto que descreve o que está sendo verificado.
            obtido: valor produzido pela árvore.
            esperado: valor que se espera obter.
        """
        if obtido == esperado:
            self.passou += 1
            self.escrever(f"[OK]     {descricao}")
        else:
            self.falhou += 1
            self.escrever(f"[FALHOU] {descricao}")
            self.escrever(f"         esperado: {esperado}")
            self.escrever(f"         obtido:   {obtido}")

    def gravar_arquivo(self):
        """Grava todas as linhas acumuladas em ``saida/saida_testes.txt``."""
        os.makedirs(os.path.dirname(CAMINHO_SAIDA), exist_ok=True)
        with open(CAMINHO_SAIDA, "w", encoding="utf-8") as arquivo:
            arquivo.write("\n".join(self.linhas) + "\n")


def valores_para_texto(valores):
    """Converte uma lista de inteiros em texto separado por espaços."""
    return " ".join(str(v) for v in valores)


def construir_arvore(valores):
    """Cria uma árvore e insere, em sequência, todos os ``valores``."""
    arvore = ArvoreBinariaBusca()
    for valor in valores:
        arvore.inserir(valor)
    return arvore


# ====================================================================== #
# Casos de teste
# ====================================================================== #
def teste_1_insercao_basica(rel):
    """TESTE 1 — Inserção básica e percursos/informações da árvore."""
    rel.escrever()
    rel.escrever("########################################################")
    rel.escrever("TESTE 1 - INSERCAO BASICA")
    rel.escrever("########################################################")

    valores = [10, 5, 15, 2, 7, 12, 20]
    arvore = construir_arvore(valores)

    rel.secao("INSERINDO VALORES")
    rel.escrever(valores_para_texto(valores))

    rel.secao("PERCURSOS")
    rel.escrever("Pré-ordem: " + valores_para_texto(arvore.pre_ordem()))
    rel.escrever("Em-ordem: " + valores_para_texto(arvore.em_ordem()))
    rel.escrever("Pós-ordem: " + valores_para_texto(arvore.pos_ordem()))

    rel.secao("INFORMAÇÕES")
    rel.escrever(f"Altura: {arvore.altura()}")
    rel.escrever(f"Quantidade de nós: {arvore.contar_nos()}")
    rel.escrever(f"Quantidade de folhas: {arvore.contar_folhas()}")
    rel.escrever(f"Menor valor: {arvore.menor_valor()}")
    rel.escrever(f"Maior valor: {arvore.maior_valor()}")

    rel.secao("VERIFICAÇÕES")
    rel.verificar("Em-ordem", arvore.em_ordem(), [2, 5, 7, 10, 12, 15, 20])
    rel.verificar("Pré-ordem", arvore.pre_ordem(), [10, 5, 2, 7, 15, 12, 20])
    rel.verificar("Pós-ordem", arvore.pos_ordem(), [2, 7, 5, 12, 20, 15, 10])
    rel.verificar("Altura", arvore.altura(), 2)
    rel.verificar("Quantidade de nós", arvore.contar_nos(), 7)
    rel.verificar("Quantidade de folhas", arvore.contar_folhas(), 4)


def teste_2_busca(rel):
    """TESTE 2 — Busca de valores presentes e ausentes."""
    rel.escrever()
    rel.escrever("########################################################")
    rel.escrever("TESTE 2 - BUSCA")
    rel.escrever("########################################################")

    arvore = construir_arvore([10, 5, 15, 2, 7, 12, 20])

    rel.secao("BUSCAS")

    def texto_busca(valor):
        return "encontrado" if arvore.buscar(valor) else "não encontrado"

    rel.escrever(f"Buscar 7: {texto_busca(7)}")
    rel.escrever(f"Buscar 12: {texto_busca(12)}")
    rel.escrever(f"Buscar 99: {texto_busca(99)}")
    rel.escrever(f"Buscar 1: {texto_busca(1)}")

    rel.secao("VERIFICAÇÕES")
    rel.verificar("Buscar 7", arvore.buscar(7), True)
    rel.verificar("Buscar 12", arvore.buscar(12), True)
    rel.verificar("Buscar 99", arvore.buscar(99), False)
    rel.verificar("Buscar 1", arvore.buscar(1), False)


def teste_3_minimo_maximo(rel):
    """TESTE 3 — Menor e maior valor da árvore."""
    rel.escrever()
    rel.escrever("########################################################")
    rel.escrever("TESTE 3 - MENOR E MAIOR VALOR")
    rel.escrever("########################################################")

    arvore = construir_arvore([10, 5, 15, 2, 7, 12, 20])

    rel.secao("INFORMAÇÕES")
    rel.escrever(f"Menor valor: {arvore.menor_valor()}")
    rel.escrever(f"Maior valor: {arvore.maior_valor()}")

    rel.secao("VERIFICAÇÕES")
    rel.verificar("Menor valor", arvore.menor_valor(), 2)
    rel.verificar("Maior valor", arvore.maior_valor(), 20)


def teste_4_remover_folha(rel):
    """TESTE 4 — Remoção de um nó folha (caso 1)."""
    rel.escrever()
    rel.escrever("########################################################")
    rel.escrever("TESTE 4 - REMOVER NÓ FOLHA")
    rel.escrever("########################################################")

    arvore = construir_arvore([10, 5, 15, 2, 7, 12, 20])

    rel.secao("REMOÇÃO")
    rel.escrever("Removendo 2 (folha)")
    arvore.remover(2)
    rel.escrever("Em-ordem: " + valores_para_texto(arvore.em_ordem()))

    rel.secao("VERIFICAÇÕES")
    rel.verificar("Em-ordem após remover folha 2",
                  arvore.em_ordem(), [5, 7, 10, 12, 15, 20])


def teste_5_remover_um_filho(rel):
    """TESTE 5 — Remoção de um nó com apenas um filho (caso 2)."""
    rel.escrever()
    rel.escrever("########################################################")
    rel.escrever("TESTE 5 - REMOVER NÓ COM UM FILHO")
    rel.escrever("########################################################")

    arvore = construir_arvore([10, 5, 15, 2, 7, 6])

    rel.secao("REMOÇÃO")
    rel.escrever("Removendo 7 (nó com um único filho: 6)")
    arvore.remover(7)
    rel.escrever("Em-ordem: " + valores_para_texto(arvore.em_ordem()))

    rel.secao("VERIFICAÇÕES")
    rel.verificar("Em-ordem após remover nó com um filho 7",
                  arvore.em_ordem(), [2, 5, 6, 10, 15])


def teste_6_remover_dois_filhos(rel):
    """TESTE 6 — Remoção de um nó com dois filhos (caso 3, sucessor em-ordem)."""
    rel.escrever()
    rel.escrever("########################################################")
    rel.escrever("TESTE 6 - REMOVER NÓ COM DOIS FILHOS")
    rel.escrever("########################################################")

    arvore = construir_arvore([10, 5, 15, 2, 7, 12, 20])

    rel.secao("REMOÇÃO")
    rel.escrever("Removendo 10 (nó com dois filhos)")
    rel.escrever("Sucessor em-ordem esperado: 12 (menor da subárvore direita)")
    arvore.remover(10)
    rel.escrever("Nova raiz: " + str(arvore.raiz.valor))
    rel.escrever("Em-ordem: " + valores_para_texto(arvore.em_ordem()))

    rel.secao("VERIFICAÇÕES")
    rel.verificar("Sucessor em-ordem assumiu a posição (raiz = 12)",
                  arvore.raiz.valor, 12)
    rel.verificar("Em-ordem após remover nó com dois filhos 10",
                  arvore.em_ordem(), [2, 5, 7, 12, 15, 20])


def teste_7_arvore_degenerada(rel):
    """TESTE 7 — Inserção em ordem crescente gera árvore degenerada."""
    rel.escrever()
    rel.escrever("########################################################")
    rel.escrever("TESTE 7 - ÁRVORE DEGENERADA")
    rel.escrever("########################################################")

    valores = [1, 2, 3, 4, 5]
    arvore = construir_arvore(valores)

    rel.secao("INSERINDO VALORES")
    rel.escrever(valores_para_texto(valores) + "  (já em ordem crescente)")

    rel.secao("INFORMAÇÕES")
    rel.escrever("Em-ordem: " + valores_para_texto(arvore.em_ordem()))
    rel.escrever(f"Altura: {arvore.altura()}")
    rel.escrever(f"Quantidade de nós: {arvore.contar_nos()}")
    rel.escrever(f"Quantidade de folhas: {arvore.contar_folhas()}")

    rel.secao("VERIFICAÇÕES")
    rel.verificar("Em-ordem", arvore.em_ordem(), [1, 2, 3, 4, 5])
    rel.verificar("Altura (degenerada)", arvore.altura(), 4)
    rel.verificar("Quantidade de nós", arvore.contar_nos(), 5)
    rel.verificar("Quantidade de folhas", arvore.contar_folhas(), 1)


def main():
    """Executa todos os testes, grava a saída e devolve o código de saída."""
    rel = Relator()

    rel.escrever("============================================================")
    rel.escrever("   TESTES DA ÁRVORE BINÁRIA DE BUSCA (Estruturas de Dados II)")
    rel.escrever("============================================================")

    teste_1_insercao_basica(rel)
    teste_2_busca(rel)
    teste_3_minimo_maximo(rel)
    teste_4_remover_folha(rel)
    teste_5_remover_um_filho(rel)
    teste_6_remover_dois_filhos(rel)
    teste_7_arvore_degenerada(rel)

    # Resumo final.
    total = rel.passou + rel.falhou
    rel.escrever()
    rel.escrever("============================================================")
    rel.escrever("   RESUMO FINAL")
    rel.escrever("============================================================")
    rel.escrever(f"Total de verificações: {total}")
    rel.escrever(f"Passaram (OK):         {rel.passou}")
    rel.escrever(f"Falharam (FALHOU):     {rel.falhou}")
    if rel.falhou == 0:
        rel.escrever()
        rel.escrever("TODOS OS TESTES PASSARAM COM SUCESSO!")
    else:
        rel.escrever()
        rel.escrever("ATENÇÃO: existem verificações que falharam.")

    rel.gravar_arquivo()
    rel.escrever()
    rel.escrever(f"(Saída também gravada em: saida/saida_testes.txt)")

    # Código de saída 0 quando tudo passou; 1 caso contrário.
    return 0 if rel.falhou == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
