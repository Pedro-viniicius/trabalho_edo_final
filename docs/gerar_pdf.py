"""Gerador de PDF do relatório, escrito em Python puro (sem bibliotecas externas).

Este script lê ``docs/relatorio.md`` e gera ``docs/relatorio.pdf``. Ele não
depende de nenhuma ferramenta externa (pandoc, LaTeX, LibreOffice etc.) nem de
pacotes de terceiros: usa apenas a biblioteca padrão do Python. Os bytes do
arquivo PDF são montados manualmente.

O conversor entende um subconjunto simples de Markdown (suficiente para o
relatório):
    - títulos (`#`, `##`, `###`);
    - listas com marcador (`- ...`);
    - tabelas (`| ... | ... |`);
    - parágrafos de texto comum, com quebra automática de linha.

Como executar (a partir da pasta ``bst-projeto/``):

    python3 docs/gerar_pdf.py
"""

import os

# --------------------------------------------------------------------------- #
# Configuração de página e de fontes (em pontos PDF; 1 ponto = 1/72 polegada)
# --------------------------------------------------------------------------- #
LARGURA_PAGINA = 595      # A4
ALTURA_PAGINA = 842       # A4
MARGEM_ESQ = 60
MARGEM_DIR = 60
MARGEM_TOPO = 60
MARGEM_BASE = 60
LARGURA_UTIL = LARGURA_PAGINA - MARGEM_ESQ - MARGEM_DIR

# Estilos: (tamanho da fonte, altura de linha, fonte, espaço extra antes)
ESTILOS = {
    "h1":     (19, 28, "F2", 16),
    "h2":     (15, 22, "F2", 12),
    "h3":     (12.5, 19, "F2", 9),
    "corpo":  (11, 15, "F1", 0),
    "lista":  (11, 15, "F1", 0),
    "tabela": (10, 14, "F1", 0),
}

# Mapa de substituição para caracteres que não existem na codificação cp1252
# (WinAnsi). Garante que o texto seja sempre representável no PDF.
SUBSTITUICOES = {
    "→": "->",   # seta para a direita →
    "←": "<-",   # seta para a esquerda ←
    "⇒": "=>",   # seta dupla ⇒
    "≤": "<=",   # menor ou igual ≤
    "≥": ">=",   # maior ou igual ≥
    "≡": "==",   # idêntico ≡
    "≈": "~",    # aproximadamente ≈
}


def sanitizar(texto):
    """Troca caracteres não suportados por equivalentes da codificação cp1252.

    Cada caractere é mantido se puder ser codificado em cp1252; caso contrário,
    usa-se o mapa de substituição ou, como último recurso, ``?``.
    """
    saida = []
    for ch in texto:
        try:
            ch.encode("cp1252")
            saida.append(ch)
        except UnicodeEncodeError:
            saida.append(SUBSTITUICOES.get(ch, "?"))
    return "".join(saida)


def largura_em(ch):
    """Estima a largura de um caractere em unidades de "em" (1.0 = tamanho da fonte).

    É uma aproximação das métricas da fonte Helvetica, suficiente para a quebra
    de linha sem estouro de margem.
    """
    if ch == " ":
        return 0.278
    if ch in "iljt.,'!|:;()[]I":
        return 0.30
    if ch in "mwMW":
        return 0.86
    if ch.isupper():
        return 0.70
    if ch.isdigit():
        return 0.556
    return 0.52


def largura_texto(texto, tamanho):
    """Retorna a largura aproximada do ``texto`` (em pontos) para um ``tamanho``."""
    return sum(largura_em(ch) for ch in texto) * tamanho


def quebrar_linha(texto, tamanho, largura_max):
    """Quebra ``texto`` em várias linhas que cabem em ``largura_max`` pontos."""
    palavras = texto.split()
    if not palavras:
        return [""]

    linhas = []
    atual = ""
    for palavra in palavras:
        tentativa = palavra if atual == "" else atual + " " + palavra
        if largura_texto(tentativa, tamanho) <= largura_max:
            atual = tentativa
        else:
            if atual:
                linhas.append(atual)
            # Palavra isolada maior que a largura: quebra caractere a caractere.
            if largura_texto(palavra, tamanho) > largura_max:
                pedaco = ""
                for ch in palavra:
                    if largura_texto(pedaco + ch, tamanho) <= largura_max:
                        pedaco += ch
                    else:
                        linhas.append(pedaco)
                        pedaco = ch
                atual = pedaco
            else:
                atual = palavra
    if atual:
        linhas.append(atual)
    return linhas


def limpar_inline(texto):
    """Remove marcações inline simples de Markdown, mantendo o texto."""
    # Negrito **texto** e itálico *texto* -> apenas o texto.
    texto = texto.replace("**", "")
    # Código `texto` -> texto.
    texto = texto.replace("`", "")
    return texto


def eh_separador_tabela(celulas):
    """Indica se as células correspondem à linha separadora de uma tabela."""
    for c in celulas:
        if c and set(c) <= set("-: "):
            continue
        return False
    return True


def ler_blocos(caminho_md):
    """Lê o Markdown e devolve uma lista de blocos ``(estilo, texto)``.

    O estilo é uma das chaves de :data:`ESTILOS` ou ``"vazio"`` (linha em branco).
    """
    with open(caminho_md, "r", encoding="utf-8") as arquivo:
        linhas = arquivo.read().splitlines()

    blocos = []
    for linha in linhas:
        despojada = linha.strip()

        if despojada == "" :
            blocos.append(("vazio", ""))
            continue
        if despojada in ("---", "***", "___"):
            # Linha horizontal: vira um pequeno espaço.
            blocos.append(("vazio", ""))
            continue
        if despojada.startswith("### "):
            blocos.append(("h3", limpar_inline(despojada[4:])))
            continue
        if despojada.startswith("## "):
            blocos.append(("h2", limpar_inline(despojada[3:])))
            continue
        if despojada.startswith("# "):
            blocos.append(("h1", limpar_inline(despojada[2:])))
            continue
        if despojada.startswith("> "):
            blocos.append(("corpo", limpar_inline(despojada[2:])))
            continue
        if despojada.startswith("|") and despojada.endswith("|"):
            celulas = [c.strip() for c in despojada.strip("|").split("|")]
            if eh_separador_tabela(celulas):
                continue  # ignora a linha de traços da tabela
            texto = "   |   ".join(limpar_inline(c) for c in celulas)
            blocos.append(("tabela", texto))
            continue
        if despojada.startswith("- ") or despojada.startswith("* "):
            blocos.append(("lista", "• " + limpar_inline(despojada[2:])))
            continue

        blocos.append(("corpo", limpar_inline(despojada)))

    return blocos


def montar_paginas(blocos):
    """Transforma os blocos em páginas de comandos de desenho.

    Cada comando é uma tupla ``(x, baseline, fonte, tamanho, texto)``.
    Retorna uma lista de páginas, cada uma com sua lista de comandos.
    """
    paginas = []
    comandos = []
    y = ALTURA_PAGINA - MARGEM_TOPO

    def nova_pagina():
        nonlocal comandos, y
        paginas.append(comandos)
        comandos = []
        y = ALTURA_PAGINA - MARGEM_TOPO

    for estilo, texto in blocos:
        if estilo == "vazio":
            y -= 7
            continue

        tamanho, altura_linha, fonte, espaco_antes = ESTILOS[estilo]

        # Espaço extra antes de títulos (exceto no topo da página).
        if espaco_antes and y < ALTURA_PAGINA - MARGEM_TOPO:
            y -= espaco_antes

        # Recuo das listas (mantém o marcador alinhado e o texto deslocado).
        recuo = 0
        largura_disponivel = LARGURA_UTIL
        if estilo == "lista":
            recuo = 0  # marcador já incluso no texto
        for sub in quebrar_linha(texto, tamanho, largura_disponivel):
            if y - altura_linha < MARGEM_BASE:
                nova_pagina()
            comandos.append((MARGEM_ESQ + recuo, y, fonte, tamanho, sub))
            y -= altura_linha

    if comandos:
        paginas.append(comandos)
    if not paginas:
        paginas.append([])
    return paginas


def escapar_pdf(texto):
    """Escapa parênteses e barras invertidas para uso em strings literais PDF."""
    return (
        texto.replace("\\", "\\\\")
        .replace("(", "\\(")
        .replace(")", "\\)")
    )


def construir_stream_conteudo(comandos):
    """Gera os bytes do fluxo de conteúdo (texto) de uma página."""
    partes = []
    for x, y, fonte, tamanho, texto in comandos:
        texto_seguro = escapar_pdf(sanitizar(texto))
        partes.append(
            f"BT /{fonte} {tamanho:g} Tf {x:g} {y:g} Td ({texto_seguro}) Tj ET"
        )
    return ("\n".join(partes) + "\n").encode("cp1252")


def gerar_pdf(caminho_md, caminho_pdf):
    """Lê o Markdown e escreve o arquivo PDF correspondente."""
    blocos = ler_blocos(caminho_md)
    paginas = montar_paginas(blocos)
    n_paginas = len(paginas)

    # Numeração dos objetos:
    #   1 = Catálogo, 2 = Pages, 3 = Fonte Helvetica, 4 = Helvetica-Bold
    #   para cada página p (0-based): página = 5 + 2p ; conteúdo = 6 + 2p
    total_objetos = 4 + 2 * n_paginas
    objetos = {}

    # Catálogo e árvore de páginas.
    objetos[1] = b"<< /Type /Catalog /Pages 2 0 R >>"
    refs_paginas = " ".join(f"{5 + 2 * p} 0 R" for p in range(n_paginas))
    objetos[2] = (
        f"<< /Type /Pages /Kids [{refs_paginas}] /Count {n_paginas} >>"
    ).encode("cp1252")

    # Fontes base-14 com codificação WinAnsi (cobre os acentos do Português).
    objetos[3] = (
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica "
        b"/Encoding /WinAnsiEncoding >>"
    )
    objetos[4] = (
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold "
        b"/Encoding /WinAnsiEncoding >>"
    )

    # Páginas e seus fluxos de conteúdo.
    for p, comandos in enumerate(paginas):
        num_pagina = 5 + 2 * p
        num_conteudo = 6 + 2 * p
        objetos[num_pagina] = (
            f"<< /Type /Page /Parent 2 0 R "
            f"/MediaBox [0 0 {LARGURA_PAGINA} {ALTURA_PAGINA}] "
            f"/Resources << /Font << /F1 3 0 R /F2 4 0 R >> >> "
            f"/Contents {num_conteudo} 0 R >>"
        ).encode("cp1252")

        fluxo = construir_stream_conteudo(comandos)
        objetos[num_conteudo] = (
            f"<< /Length {len(fluxo)} >>\nstream\n".encode("cp1252")
            + fluxo
            + b"endstream"
        )

    # --- Serialização com tabela de referência cruzada (xref) ---------------- #
    saida = bytearray()
    saida += b"%PDF-1.4\n"
    saida += b"%\xe2\xe3\xcf\xd3\n"  # comentário binário (boa prática)

    offsets = {}
    for num in range(1, total_objetos + 1):
        offsets[num] = len(saida)
        saida += f"{num} 0 obj\n".encode("cp1252")
        saida += objetos[num]
        saida += b"\nendobj\n"

    inicio_xref = len(saida)
    tamanho = total_objetos + 1
    saida += f"xref\n0 {tamanho}\n".encode("cp1252")
    saida += b"0000000000 65535 f \n"
    for num in range(1, total_objetos + 1):
        saida += f"{offsets[num]:010d} 00000 n \n".encode("cp1252")

    saida += b"trailer\n"
    saida += f"<< /Size {tamanho} /Root 1 0 R >>\n".encode("cp1252")
    saida += b"startxref\n"
    saida += f"{inicio_xref}\n".encode("cp1252")
    saida += b"%%EOF\n"

    with open(caminho_pdf, "wb") as arquivo:
        arquivo.write(saida)

    return n_paginas


def main():
    """Gera ``docs/relatorio.pdf`` a partir de ``docs/relatorio.md``."""
    pasta = os.path.dirname(os.path.abspath(__file__))
    caminho_md = os.path.join(pasta, "relatorio.md")
    caminho_pdf = os.path.join(pasta, "relatorio.pdf")

    if not os.path.exists(caminho_md):
        print(f"ERRO: arquivo não encontrado: {caminho_md}")
        return 1

    n_paginas = gerar_pdf(caminho_md, caminho_pdf)
    print("PDF gerado com sucesso!")
    print(f"  Arquivo: {caminho_pdf}")
    print(f"  Páginas: {n_paginas}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
