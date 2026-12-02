---
name: proteger-planilha
description: Protege ou desprotege todas as abas e a estrutura da pasta de trabalho de uma vez, mantendo a possibilidade de selecionar, copiar, filtrar e classificar. Use quando o usuário pedir para "proteger a planilha", "travar tudo", "desproteger" ou invocar /proteger-planilha.
---

Protege ou desprotege **todas as abas** e a **estrutura da pasta de trabalho** ativa numa única ação.

## Quando usar
- "Proteger a planilha", "bloquear as abas", "travar tudo".
- "Desproteger", "destravar", "liberar edição".

Se não estiver claro se é para proteger ou desproteger, pergunte antes.

## Senha
**Peça a senha ao usuário** em toda execução. Nunca grave uma senha nesta skill, não invente uma e não repita a senha no chat depois de usá-la.

## O que continua permitido com a planilha protegida
- Selecionar células e copiar
- Filtrar (`allowAutoFilter`)
- Classificar (`allowSort`)
- Usar tabelas dinâmicas e segmentações (`allowPivotTables`)

Fica bloqueado: editar valores e fórmulas, formatar, inserir ou excluir linhas e colunas, editar objetos. A estrutura também é protegida, o que impede renomear, mover, excluir, inserir e reexibir abas.

## Passo 0: Checar células desbloqueadas
Células desbloqueadas continuam editáveis mesmo com a aba protegida. Antes de proteger, verifique o atributo "Bloqueada" do intervalo usado de cada aba e avise o usuário se alguma tiver células desbloqueadas (`locked: false` ou `null`, que indica mistura).

```javascript
const sheets = context.workbook.worksheets;
sheets.load("items/name");
await context.sync();
const res = [];
for (const s of sheets.items) {
  const ur = s.getUsedRange();
  ur.load("address,format/protection/locked");
  res.push({ s, ur });
}
await context.sync();
return res.map(r => ({ aba: r.s.name, usado: r.ur.address, locked: r.ur.format.protection.locked }));
```

## Passo 1: Proteger todas as abas
Se a aba já estiver protegida, desproteja antes de reaplicar (proteger duas vezes dá erro). Trate cada aba em `try/catch`, para uma falha não interromper as outras.

```javascript
const SENHA = "<senha informada pelo usuário>";
const OPCOES = {
  allowAutoFilter: true, allowSort: true, allowPivotTables: true,
  allowEditObjects: false, allowEditScenarios: false,
  allowFormatCells: false, allowFormatColumns: false, allowFormatRows: false,
  allowInsertColumns: false, allowInsertRows: false, allowInsertHyperlinks: false,
  allowDeleteColumns: false, allowDeleteRows: false
};
const sheets = context.workbook.worksheets;
sheets.load("items/name,items/protection/protected");
await context.sync();
const ok = [], falhas = [];
for (const s of sheets.items) {
  try {
    if (s.protection.protected) s.protection.unprotect(SENHA);
    s.protection.protect(OPCOES, SENHA);
    await context.sync();
    ok.push(s.name);
  } catch (e) {
    falhas.push({ aba: s.name, erro: e.message });
  }
}
return { protegidas: ok, falhas };
```

## Passo 2: Proteger a estrutura
Execute sempre junto do Passo 1.

```javascript
const wb = context.workbook;
wb.protection.load("protected");
await context.sync();
if (!wb.protection.protected) { wb.protection.protect(SENHA); await context.sync(); }
```

## Passo 3: Desproteger tudo
Ordem inversa: primeiro a estrutura, depois as abas, com a mesma senha.

## Passo 4: Verificar
Releia o estado real de cada aba e da estrutura antes de responder. Nunca confie só no sucesso da escrita.

## Passo 5: Responder
Uma linha: ação feita, quantas abas, que a estrutura também foi protegida e o que continua permitido. Cite qualquer aba que falhou.

Se o usuário perguntar se a proteção é segura, seja honesto:
- senha de planilha é trava contra alteração acidental, não segurança;
- copiar o conteúdo para outro arquivo sempre é possível;
- células desbloqueadas continuam editáveis.

## Observações
- Macros que escrevem em abas protegidas falham, a menos que desprotejam e protejam de novo.
- Atualizar consultas e tabelas dinâmicas costuma falhar com a aba protegida: desproteja antes de atualizar.
