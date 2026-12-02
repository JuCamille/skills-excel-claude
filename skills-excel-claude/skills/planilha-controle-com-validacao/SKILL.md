---
name: planilha-controle-com-validacao
description: Transforma uma planilha de controle preenchida por várias pessoas num modelo à prova de erro: listas suspensas, colunas automáticas bloqueadas, mensagens de orientação, duplicados em vermelho e datas fora do período em amarelo. Também classifica a tabela com a aba protegida. Use quando o usuário pedir para "padronizar a planilha de controle", "aplicar o modelo" ou invocar /planilha-controle-com-validacao.
---

## Para que serve
Planilhas de controle preenchidas à mão por várias pessoas (ausências, escalas, ocorrências) acumulam os mesmos erros: datas digitadas como texto, categorias escritas de jeitos diferentes, linhas repetidas e fórmulas apagadas sem querer. Esta skill aplica um modelo que evita esses erros na hora do preenchimento.

Use também quando o usuário pedir para **classificar ou ordenar** a tabela. Nesse caso siga só a seção **Classificar a tabela**.

## Modelo de referência

**Aba Base, tabela `Tabela1` começando em C1 (colunas C:I)**

| Col | Cabeçalho | Conteúdo | Editável |
|---|---|---|---|
| C | Data | data `dd/mm/aaaa` | Sim |
| D | ID | texto ou número | Sim |
| E | Nome | texto | Sim |
| F | Categoria | lista suspensa da aba **Listas**, coluna A | Sim |
| G | Motivo | lista suspensa da aba **Listas**, coluna B | Sim |
| H | Sigla | automática: `=IF([@Motivo]="","",IFERROR(INDEX(Listas!$C$2:$C$N,MATCH([@Motivo],Listas!$B$2:$B$N,0)),""))` | Não |
| I | Chave | automática: `=[@Data]&[@ID]` | Não |

Os nomes dos cabeçalhos são um exemplo. Se a planilha do usuário tiver outros nomes, mantenha os dele e adapte as fórmulas. Nunca renomeie cabeçalhos sem perguntar, porque outros processos podem ler a planilha pelos nomes.

**Estilo**
- Fonte Calibri 9, centralizada, estilo de tabela `TableStyleLight4`, linhas de grade desligadas.
- Cabeçalho das colunas de preenchimento em cinza `#BFBFBF`; cabeçalho das colunas automáticas em laranja `#FAC482`; corpo das colunas automáticas em `#FCD9AE`.
- Regra visual única: **cinza = você preenche, laranja = automático, não mexer**.

**Mensagens de orientação (aparecem ao clicar na célula)**
Use `dataValidation.prompt` com `showPrompt = true`. Título com até 32 caracteres e mensagem com até 255.

| Col | Título | Mensagem |
|---|---|---|
| C | Preencher: data | Digite a data no formato dd/mm/aaaa. Datas fora do período do arquivo ficam amarelas. |
| D | Preencher: ID | Digite o identificador da pessoa ou do registro. |
| E | Preencher: nome | Digite o nome completo. |
| F | Preencher: escolha na lista | Escolha a categoria na lista. Para incluir uma nova, use a aba Listas. |
| G | Preencher: escolha na lista | Escolha o motivo na lista. A sigla ao lado é preenchida sozinha. |
| H | Automático: não preencher | Preenchida sozinha a partir do motivo. Não digite nem cole nada aqui. |
| I | Automático: não preencher | Chave gerada sozinha (data + ID) para achar duplicados. Não digite nem cole nada aqui. |

A coluna C também recebe **validação de data** (entre 01/01/2020 e 31/12/2099) com o alerta "Digite uma data válida no formato dd/mm/aaaa.", porque data digitada como texto escapa das regras de cor.

**Duplicados (linha vermelha)**
Formatação condicional em C2:I(última linha): `=AND($I2<>"",COUNTIF($I:$I,$I2)>1)`, preenchimento `#FFC7CE`, fonte `#9C0006`.

**Data fora do período (linha amarela)**
O período vem do **nome do arquivo**, que começa com `MM_AAAA` (ex.: `10_2026_Controle.xlsx`). Por padrão o período é o mês do arquivo; se o usuário trabalhar com um dia de corte (ex.: do dia 21 do mês anterior ao dia 20 do mês do arquivo), ajuste `PeriodoInicio` e `PeriodoFim`.

Sem células auxiliares: o período fica em nomes definidos da pasta de trabalho.

| Nome | Fórmula (padrão: mês do arquivo) |
|---|---|
| PeriodoArquivo | `=MID(CELL("filename",Base!$A$1),FIND("[",CELL("filename",Base!$A$1))+1,7)` |
| PeriodoMes | `=VALUE(LEFT(PeriodoArquivo,2))` |
| PeriodoAno | `=VALUE(RIGHT(PeriodoArquivo,4))` |
| PeriodoInicio | `=DATE(PeriodoAno,PeriodoMes,1)` |
| PeriodoFim | `=EOMONTH(PeriodoInicio,0)` |

Regra em C2:I(última linha): `=AND(ISNUMBER($C2),OR($C2<PeriodoInicio,$C2>PeriodoFim))`, preenchimento `#FFEB9C`, fonte `#9C5700`. A regra de duplicados fica com prioridade maior: linha duplicada e fora do período aparece vermelha.

Limite: no Excel na Web, `CELL("filename")` não devolve o nome do arquivo, então a regra amarela só funciona no Excel do computador, com o arquivo salvo. Se estiver rodando na Web, diga isso no relatório em vez de afirmar que funciona.

**Proteção da aba Base**
- C:G e as linhas abaixo da tabela ficam desbloqueadas; H e I ficam bloqueadas.
- **Peça a senha ao usuário.** Nunca grave uma senha fixa nesta skill nem invente uma.
- Permitir: selecionar células, filtrar, classificar, inserir e excluir linhas, formatar linhas e colunas, tabelas dinâmicas. Não permitir: inserir ou excluir colunas, formatar células.
- Limitação do Excel: numa aba protegida, classificar falha quando o intervalo tem células bloqueadas. Por isso o usuário consegue filtrar, e para classificar usa a seção abaixo.

## Passos
1. **Ler o estado atual** com `execute_office_js`: endereço da tabela, cabeçalhos, última linha preenchida das listas, proteção da aba.
2. **Desproteger** a aba com a senha informada. Se falhar, pare e peça a senha de novo.
3. **Aplicar layout e estilo** numa chamada só. Confira relendo cabeçalhos, cores e larguras.
4. **Fórmulas automáticas** de H e I como colunas calculadas da tabela, para valerem em linhas novas. Confira que não há `#N/D`, `#NOME?` ou `#REF!`.
5. **Listas suspensas** em F e G, com o alerta "Escolha um item da lista. Para incluir itens, use a aba Listas."
6. **Mensagens de orientação** e validação de data em C (depois do passo 5, para não serem apagadas).
7. **Regra de duplicados**, removendo antes regras iguais para não duplicar.
8. **Regra de período**: criar ou atualizar os nomes definidos e a regra amarela, com duplicados em primeiro lugar.
9. **Bloqueio e proteção** com as opções acima.
10. **Relatório** em 2 ou 3 linhas: o que foi aplicado, quantas linhas ficaram vermelhas e amarelas, e o lembrete de que para classificar é só pedir.

## Classificar a tabela
1. Entenda a ordem pedida. Padrão: Data crescente, depois Nome crescente. Nunca use H ou I como chave.
2. Desproteja a aba com a senha do usuário.
3. Classifique pelo objeto da tabela (`table.sort.apply(...)`), para as linhas andarem inteiras. Se houver filtro aplicado, limpe antes e avise.
4. Proteja de novo com as mesmas opções, mesmo se a classificação der erro (`try/finally`), para a aba nunca ficar desprotegida.
5. Relatório em 1 linha.

## Observações
- Nunca apague linhas de dados: a skill só formata, valida e protege.
- Use referências estruturadas (`[@Motivo]`) dentro da tabela.
