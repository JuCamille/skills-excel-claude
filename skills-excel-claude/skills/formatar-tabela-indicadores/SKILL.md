---
name: formatar-tabela-indicadores
description: Aplica um padrão visual profissional a tabelas de indicadores no Excel (cabeçalho colorido, zebra, formatos numéricos por bloco, bordas e cabeçalho congelado). Use quando o usuário pedir para "formatar a tabela", "deixar no padrão", "padronizar a tabela de indicadores" ou invocar /formatar-tabela-indicadores.
---

Deixa uma tabela de indicadores pronta para leitura e apresentação. Funciona com tabelas que têm uma linha de cabeçalho e, opcionalmente, uma coluna que separa os dados em blocos (por exemplo, `tipo` com os valores `VALOR` e `PONTUACAO`).

## Quando usar
- "Formata essa tabela", "deixa no padrão", "aplica o formato verde".
- Depois de colar ou importar um CSV e a tabela estar sem formatação.

## Passo 1: Localizar a tabela
Leia a aba ativa (ou a indicada) com `get_cell_ranges` e identifique:
- a **linha de cabeçalho**;
- a **primeira e a última linha de dados**;
- se existir, a **coluna de bloco** e a linha em que um bloco termina e o outro começa.

**Pronto quando:** você sabe o intervalo do cabeçalho, o dos dados e a fronteira entre blocos (se houver).

## Passo 2: Corrigir tipos inconsistentes
Colunas de texto que parecem número ou data (ex.: `mes_ano`, `ultima_atualizacao`) às vezes viram número ao colar. Aplique o formato `"@"` e regrave o texto original, para todas as linhas ficarem iguais. Colunas de data ficam em `dd/mm/aaaa`.

**Pronto quando:** as colunas de texto mostram o mesmo padrão em todas as linhas.

## Passo 3: Formatos numéricos por bloco
Use `execute_office_js` (numberFormat por intervalo):
- **Bloco de valores:** colunas de percentual em `0.00%`; demais métricas em `0.00`.
- **Bloco de pontuação:** todas as métricas em `0.00` (já são pontos, não percentuais).
- Sem coluna de bloco: decida pelo cabeçalho e pelos valores (taxas entre 0 e 1 viram percentual). Na dúvida, pergunte.

**Pronto quando:** percentuais aparecem como % só onde fazem sentido.

## Passo 4: Cabeçalho
Preenchimento `#375623`, fonte branca `#FFFFFF` em negrito, centralizado na horizontal e na vertical, `wrapText = true`, altura da linha em torno de 42.

## Passo 5: Corpo e zebra
No intervalo de dados: fonte `Aptos Narrow` 11, cor `#000000`, tudo centralizado. Limpe preenchimentos antigos (`format.fill.clear()`) e aplique zebra: linhas pares `#EAF1E3`, ímpares `#FFFFFF`.

## Passo 6: Bordas e separador
- Grade interna fina `#A9D08E` em toda a tabela.
- Contorno externo médio `#548235`.
- Se houver blocos, borda inferior média `#548235` na última linha do primeiro bloco.

## Passo 7: Larguras e congelamento
- Larguras uniformes (cerca de 58) nas colunas de métrica; colunas de data e hora mais largas (cerca de 120).
- Congele a linha do cabeçalho (`freezePanes.freezeRows(<linha do cabeçalho>)`).

## Passo 8: Verificar
Releia algumas células representativas (um percentual, um decimal, uma coluna de texto) e, se útil, capture uma imagem do intervalo. Confirme que não há `#REF!` ou `#VALUE!`.

**Pronto quando:** formatos conferidos e nenhum erro de fórmula.

## Observações
- Suspenda o recálculo automático (`calculationMode = manual`) antes de escritas grandes e restaure no fim.
- Não invente valores: se uma métrica vier zerada ou vazia, mantenha e avise o usuário.
- Paleta: cabeçalho `#375623`, zebra `#EAF1E3`, grade `#A9D08E`, contorno `#548235`. Para outra cor, troque só esses quatro códigos.
