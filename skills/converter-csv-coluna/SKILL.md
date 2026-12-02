---
name: converter-csv-coluna
description: Divide dados CSV que estão empilhados em uma única coluna do Excel em várias colunas, respeitando aspas e vírgulas dentro de campos. Use quando o usuário pedir para "converter em colunas", "separar em colunas", "dividir CSV" ou quando os dados de uma planilha estão todos numa coluna só com vírgulas como separador.
---

## Quando usar

Use este skill quando:
- O usuário pedir "converter em colunas", "separar em colunas", "dividir CSV", "splitar"
- Você ver dados em uma única coluna onde cada célula contém uma linha CSV (vírgulas separando campos, possivelmente com aspas duplas)
- A seleção do usuário ou a aba ativa tem 1 coluna e várias linhas com strings tipo `"5,""2026"",""202301"",...`

## Como executar

### Passo 1: Identificar o intervalo
- Use `Selected ranges:` do `<user_context>` se houver uma seleção real
- Caso contrário, use `get_used_range` ou leia a coluna A da aba ativa para descobrir até onde vão os dados
- Confirme que é uma única coluna; se for mais de uma, pergunte ao usuário antes de prosseguir

### Passo 2: Ler os dados
Use `get_range_as_csv` com `includeHeaders: false` para puxar o conteúdo bruto.

### Passo 3: Dividir via Office.js
Execute um `execute_office_js` que:
1. Lê os valores do intervalo
2. Para cada célula, faz parse CSV respeitando aspas duplas (incluindo `""` escapado como aspa literal)
3. Normaliza todas as linhas para o mesmo número de colunas (preenche com `""`)
4. Converte strings que são números puros (`/^-?\d+(\.\d+)?$/`) em Number; mantém o resto como texto. **Cuidado**: códigos/IDs que começam com 0 devem permanecer texto: se detectar esse caso, mantenha string.
5. Limpa o intervalo original com `range.clear(Excel.ClearApplyTo.contents)`
6. Escreve a matriz resultante começando em A1 (ou na primeira célula do intervalo selecionado), expandindo para `maxCols` colunas
7. Aplica negrito na linha 1 (cabeçalho) se a primeira linha parecer um cabeçalho (todos os campos não-numéricos)
8. Chama `autofitColumns()` no intervalo final

### Parser CSV de referência (JavaScript)
```javascript
function parseCsvRow(line) {
  const out = [];
  let cur = "";
  let inQuotes = false;
  for (let i = 0; i < line.length; i++) {
    const ch = line[i];
    if (ch === '"') {
      if (inQuotes && line[i + 1] === '"') { cur += '"'; i++; }
      else { inQuotes = !inQuotes; }
    } else if (ch === ',' && !inQuotes) {
      out.push(cur); cur = "";
    } else {
      cur += ch;
    }
  }
  out.push(cur);
  return out;
}
```

### Passo 4: Confirmar
Diga ao usuário em uma linha: quantas colunas foram criadas, qual o intervalo final, e cite o range com markdown link.

**Done when:** o intervalo original mostra os dados separados em colunas, com cabeçalho em negrito, números convertidos, e o usuário consegue ver cada campo em uma célula distinta.

## Detalhes de formatação
- Cabeçalho em **negrito** se a primeira linha for de rótulos de texto
- `autofitColumns()` no final
- Não aplicar formatação numérica específica (deixar o Excel inferir) a menos que o usuário peça
- Preservar células vazias do CSV como string vazia, não como zero

## Exemplos de entrada (em A1)
```
mes_ref,"ano_ref","codigo","produto","quantidade"
5,"2026","000123","CADERNO","6.6"
```
Resultado: 5 colunas, cabeçalho em A1:E1 negrito, dados em A2:E2.
