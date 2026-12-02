---
name: semlinhas
description: Remove as linhas de grade (gridlines) de todas as abas da planilha ativa. Use quando o usuário pedir para "tirar linhas de grade", "remover gridlines", "sem linhas" ou invocar /semlinhas.
---

# Remover linhas de grade de todas as abas

## When to use
Quando o usuário pedir para remover/ocultar as linhas de grade (gridlines) de todas as abas da planilha, ou invocar `/semlinhas`.

Se o usuário pedir explicitamente para aplicar apenas em uma aba específica, faça só naquela aba. O padrão é "todas as abas".

## Passos

### 1. Aplicar `showGridlines = false` em todas as worksheets
Use `execute_office_js`. Itere por `context.workbook.worksheets.items` e defina `showGridlines = false` em cada uma. Faça um único `context.sync()` no final.

```javascript
const sheets = context.workbook.worksheets;
sheets.load("items/name");
await context.sync();
const names = [];
for (const s of sheets.items) {
  s.showGridlines = false;
  names.push(s.name);
}
await context.sync();
return { ok: true, count: names.length, sheets: names };
```

**Done when:** O retorno lista todas as abas e `ok: true`.

### 2. Confirmar ao usuário
Responda em uma linha curta informando quantas abas foram afetadas. Não liste todas as abas no chat a menos que sejam poucas (≤5).

Exemplo: "Linhas de grade removidas das 13 abas."

## Notas
- **Não use** `s.gridlines`: essa propriedade não existe no Office.js. O nome correto é `showGridlines`.
- `showGridlines = false` apenas oculta a visualização das linhas de grade; não altera bordas aplicadas às células.
- Para reverter, basta definir `showGridlines = true`.
