"""
Gera um README.md a partir da planilha de trabalhos inscritos do Summit 2026.

Para cada linha da planilha, escreve um bloco com todos os campos no formato:
----------------------------------- trabalho N -------------------------------------------------
'Coluna': 
    valor
...

As colunas dos avaliadores (Amanda Coutinho, Bárbara Costa, etc.) são exibidas
em linha com o valor entre parênteses ao lado de cada nome.
"""

import pandas as pd
from pathlib import Path

ARQUIVO_ENTRADA = "/mnt/user-data/uploads/Planilha_Trabalhos_inscritos_Summit_2026.xlsx"
ARQUIVO_SAIDA = "/mnt/user-data/outputs/README.md"

# Ordem desejada das colunas na saída
COLUNAS_TEXTO = [
    'Título do trabalho',
    'Nome completo:',
    'Nome completo da sua instituição ou da sua organização:',
    'Autores do trabalho (Ex: Seu nome, Maria M. Silva e João J. Souza) ',
    'Por favor informe a(s) instituição(ções) dos autores (incluindo a sua) neste trabalho',
    'Você já usou dados do MapBiomas? Caso afirmativo, qual (quais) iniciativa(s) e módulo(s) já usou?',
    'Em qual grupo você se enquadra melhor?',
    'Onde você aplica o(s) produto(s) que usa?',
    'Alguma necessidade específica para a apresentação do trabalho? ',
    'Tema',
    'Descrição do trabalho',
]

# Avaliadores (mostrados em linha com valor entre parênteses)
AVALIADORES = [
    'Amanda Coutinho', 'Bárbara Costa', 'Brendon Cantuária',
    'Camila Damasceno', 'Dhemerson Cociane', 'Gabrielle Nunes',
    'Julia Shimbo', 'Marisa Fonseca', 'Priscila Claro', 'Pedro Alves',
    'Pedro Galve', 'Roberta Rocha', '\nVinicius Picanço',
]

COL_NUM_AVAL = 'Numero de avaliações do trabalho'


def formatar_valor(v) -> str:
    """Converte um valor da planilha em texto limpo (ou vazio se NaN)."""
    if pd.isna(v):
        return ""
    return str(v).strip()


def nome_visivel(coluna: str) -> str:
    """Remove quebras de linha do nome da coluna para exibição."""
    return coluna.replace("\n", "").strip()


COLUNAS_DESTAQUE = {
    'Título do trabalho',
    'Nome completo:',
}


def gerar_bloco(idx: int, linha: pd.Series) -> str:
    """Gera o bloco de texto para um trabalho."""
    partes = []
    cabecalho = f"----------------------------------- trabalho {idx} -------------------------------------------------"
    partes.append(cabecalho)

    # Campos de texto: 'Coluna':\n    valor
    for col in COLUNAS_TEXTO:
        valor = formatar_valor(linha.get(col, ""))
        partes.append(f"'{col}':")
        if col in COLUNAS_DESTAQUE and valor:
            partes.append(f"    **{valor.upper()}**")
        else:
            partes.append(f"    {valor}")

    # Avaliadores em linha (3-4 por linha, com valor entre parênteses)
    aval_itens = []
    for av in AVALIADORES:
        valor = formatar_valor(linha.get(av, ""))
        aval_itens.append(f"'{nome_visivel(av)}' ({valor})")

    # Quebra os avaliadores em linhas de 3 itens para legibilidade
    for i in range(0, len(aval_itens), 3):
        partes.append(", ".join(aval_itens[i:i + 3]) + ",")

    # Número de avaliações
    num_aval = formatar_valor(linha.get(COL_NUM_AVAL, ""))
    partes.append(f"'{COL_NUM_AVAL}'   {num_aval}")

    return "\n".join(partes)


def main():
    df = pd.read_excel(ARQUIVO_ENTRADA)

    blocos = [gerar_bloco(i + 1, linha) for i, (_, linha) in enumerate(df.iterrows())]

    Path(ARQUIVO_SAIDA).parent.mkdir(parents=True, exist_ok=True)
    with open(ARQUIVO_SAIDA, "w", encoding="utf-8") as f:
        f.write("# Trabalhos Inscritos - Summit 2026\n\n")
        for bloco in blocos:
            # Adiciona dois espaços no fim de cada linha para forçar <br> no markdown
            linhas_md = "  \n".join(bloco.split("\n"))
            f.write(linhas_md)
            f.write("\n\n")

    print(f"Arquivo gerado: {ARQUIVO_SAIDA}")
    print(f"Total de trabalhos processados: {len(df)}")


if __name__ == "__main__":
    main()
