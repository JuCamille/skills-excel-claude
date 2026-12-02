---
name: conv-numero
description: Encontra células com valores numéricos quantitativos no formato "Geral" e converte para formato de Número, ignorando datas, meses e horas. Use quando o usuário pedir para "converter geral em número", "arrumar números que estão como geral", "conv.numero" ou invocar /conv-numero.
---

Converte células que estão no formato **Geral** e contêm números **quantitativos** para o formato **Número**. Não mexe em datas, meses, horas ou texto.

## Quando usar
- O usuário invoca `/conv-numero` (ou escreve "conv.numero").
- Pede para "converter geral em número", "arrumar/formatar números que estão como geral", "deixar os números como número e não geral", "tirar o formato geral dos números".

## Escopo (decida antes de agir)
1. Se houver uma **seleção de mais de uma célula**, opere só nela.
2. Se a seleção for uma única célula OU não houver seleção útil, opere no **intervalo usado da aba ativa** (`getUsedRange()`).
3. Se o usuário nomear uma aba/coluna específica, use essa.
Se ficar em dúvida entre "só a seleção" e "a aba inteira", pergunte em uma linha antes de escrever.

**Done when:** você sabe exatamente qual intervalo/aba será processado.

## Passo 1: Ler o estado atual
Com `execute_office_js`, no intervalo em escopo, carregue `values`, `numberFormat`, `valueTypes` e `text`.
- `range.load("values, numberFormat, valueTypes, text, rowCount, columnCount, address")`
- Para intervalos grandes (>50k células), processe por blocos de colunas ou de ~1000 linhas.

**Done when:** você tem, por célula, o valor, o formato e o tipo.

## Passo 2: Classificar cada célula (quais converter)
Uma célula é **candidata** quando as DUAS condições valem:
- O `numberFormat` é `"General"` (equivale a "Geral"), e
- O conteúdo é um número quantitativo.

Considere quantitativo quando:
- `valueType` é `Double`/número **e** o valor não parece um serial de data/hora, **ou**
- `valueType` é `String` mas o texto é um número puro (ex.: "1234", "12,5", "1.234,56", "10%") → é "número armazenado como texto"; coerça para número.

**NÃO converta (pule) quando:**
- O `numberFormat` já é de data, hora ou porcentagem (contém `d`, `m`, `y`, `h`, `s`, `AM/PM`, `%`, ou `/` e `:` de data/hora).
- O cabeçalho da coluna (1ª linha do intervalo) contém palavras como **data, dia, mês/mes, hora, horário, período, ano, checkin, checkout, embarque, criação, fechamento, abertura, atualização** → trate a coluna inteira como data/tempo e pule.
- O valor é texto não-numérico, booleano, fórmula que retorna texto, ou célula vazia/erro.
- O número "Geral" cai na faixa típica de serial de data (aprox. 30000 a 60000) **e** o cabeçalho sugere data → pule por segurança.

**Done when:** você tem a lista de endereços a converter e confirmou que datas/meses/horas ficaram de fora.

## Passo 3: Escolher o formato de Número
Para o conjunto de células candidatas de cada coluna:
- Se **todos** os valores forem inteiros → aplique `"#,##0"`.
- Se houver casas decimais → aplique `"#,##0.00"`.
(O separador é renderizado conforme o locale pt-BR: milhar com `.` e decimal com `,`.)
Se o usuário pediu um formato específico (ex.: sem separador de milhar, N casas), use o que ele pediu.

## Passo 4: Aplicar
- Para "número como texto": primeiro grave o valor numérico (coerção) e depois aplique o `numberFormat`, senão o texto continua alinhado à esquerda. Ex.: setar `range.values` com o número e `range.numberFormat` com o formato.
- Para número já numérico em Geral: basta setar `numberFormat`.
- Agrupe por coluna/faixa contígua para escrever em poucos lotes.

**Done when:** todas as candidatas receberam o formato Número (e as de texto viraram número de fato).

## Passo 5: Verificar
Releia `numberFormat`, `values` e `text` das células alteradas.
- Confirme que nenhuma data/hora foi tocada.
- Confirme que não surgiram `#VALUE!`/`#REF!`.
- Confirme que os números de texto agora estão alinhados à direita (viraram número).

**Done when:** a releitura mostra o formato aplicado e nenhum erro.

## Relatório
Diga em 1 ou 2 linhas: quantas células foram convertidas, em quais colunas/aba, e quais colunas foram puladas por serem data/mês/hora. Não cole listas longas de células no chat.

## Cuidados
- Nunca converta datas mesmo que estejam em Geral. Na dúvida sobre uma coluna, pergunte antes.
- Preserve o valor; só o **formato** deve mudar (exceto na coerção texto→número).
- Se a seleção incluir a linha de cabeçalho, não formate o cabeçalho.
