"""Padroniza uma planilha de cadastro (.xlsx).

Uso:
    python3 padronizar_cadastro.py entrada.xlsx saida.xlsx --id "Matrícula" [--numeros "Valor,Quantidade"]

O que faz na primeira aba (cabeçalho na linha 1):
- colunas cujo cabeçalho contém "data": texto dd/mm/aaaa vira data real
- coluna de ID e colunas de --numeros: texto numérico vira número
- demais textos: MAIÚSCULAS, sem espaços nas pontas e sem espaço duplo
- destaca em vermelho todas as linhas com ID repetido (não apaga nada)
"""
import argparse
import re
import sys
import unicodedata
from datetime import datetime

import openpyxl
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter


def norm(s):
    s = unicodedata.normalize("NFKD", str(s or ""))
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", s).strip().upper()


def para_numero(v):
    if isinstance(v, str) and re.fullmatch(r"\s*-?\d+([.,]\d+)?\s*", v):
        v = v.strip()
        if re.search(r"^0\d", v):  # ID com zero à esquerda continua texto
            return v
        return float(v.replace(",", ".")) if re.search(r"[.,]", v) else int(v)
    return v


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("entrada")
    ap.add_argument("saida")
    ap.add_argument("--id", required=True, help="nome do cabeçalho da coluna de identificação")
    ap.add_argument("--numeros", default="", help="cabeçalhos de colunas numéricas, separados por vírgula")
    a = ap.parse_args()

    wb = openpyxl.load_workbook(a.entrada)
    ws = wb.worksheets[0]
    cab = {norm(c.value): c.column for c in ws[1] if c.value}

    col_id = cab.get(norm(a.id))
    if not col_id:
        sys.exit(f"ERRO: coluna '{a.id}' não encontrada na linha 1")
    cols_num = {cab[norm(n)] for n in a.numeros.split(",") if n.strip() and norm(n) in cab}
    cols_num.add(col_id)
    cols_data = {col for nome, col in cab.items() if "DATA" in nome}

    ultima = max((r for r in range(2, ws.max_row + 1)
                  if any(ws.cell(r, c).value not in (None, "") for c in range(1, ws.max_column + 1))),
                 default=1)

    datas_ok, datas_ruins, textos, ids = 0, [], 0, {}
    for r in range(2, ultima + 1):
        for c in range(1, ws.max_column + 1):
            cel = ws.cell(r, c)
            v = cel.value
            if c in cols_data:
                if isinstance(v, str) and v.strip():
                    try:
                        cel.value = datetime.strptime(v.strip(), "%d/%m/%Y")
                        datas_ok += 1
                    except ValueError:
                        datas_ruins.append(f"{cel.coordinate}: {v}")
                if isinstance(cel.value, datetime):
                    cel.number_format = "DD/MM/YYYY"
            elif c in cols_num:
                cel.value = para_numero(v)
            elif isinstance(v, str):
                novo = re.sub(r"\s+", " ", v).strip().upper()
                if novo != v:
                    cel.value = novo
                    textos += 1
        idv = ws.cell(r, col_id).value
        if idv not in (None, ""):
            ids.setdefault(idv, []).append(r)

    L = get_column_letter(col_id)
    formula = f'AND(${L}2<>"",COUNTIF(${L}:${L},${L}2)>1)'
    if not any(formula in (rule.formula or []) for cf in ws.conditional_formatting for rule in cf.rules):
        ws.conditional_formatting.add(
            f"A2:{get_column_letter(ws.max_column)}5000",
            FormulaRule(formula=[formula],
                        fill=PatternFill(start_color="FFC7CE", end_color="FFC7CE", fill_type="solid"),
                        font=Font(color="9C0006")))
    wb.save(a.saida)

    dups = {k: v for k, v in ids.items() if len(v) > 1}
    print(f"Linhas de dados: {ultima - 1}")
    print(f"Datas convertidas de texto: {datas_ok}")
    print(f"Datas inválidas: {datas_ruins or 'nenhuma'}")
    print(f"Células de texto padronizadas: {textos}")
    print("IDs duplicados: " + (", ".join(f"{k} (linhas {v})" for k, v in dups.items()) or "nenhum"))


if __name__ == "__main__":
    main()
