# Skills de Excel para o Claude

Coleção de skills que criei para automatizar tarefas repetitivas no Excel com o Claude. Cada skill é um conjunto de instruções que ensina o Claude a executar uma tarefa sempre do mesmo jeito: da limpeza de dados colados até o modelo de uma planilha de controle preenchida por várias pessoas.

Elas nasceram de problemas reais do dia a dia com relatórios e controles operacionais e foram reescritas de forma genérica, para servir a qualquer planilha.

## Skills

### Limpeza e padronização de dados

| Skill | O que faz |
|---|---|
| [conv-numero](skills/conv-numero/SKILL.md) | Converte números que estão no formato "Geral" ou guardados como texto para formato de número, sem mexer em datas e horas. |
| [converter-csv-coluna](skills/converter-csv-coluna/SKILL.md) | Separa em colunas um CSV que foi colado inteiro numa coluna só, respeitando aspas e vírgulas dentro dos campos. |
| [padronizar-cadastro](skills/padronizar-cadastro/SKILL.md) | Trata planilhas de cadastro recebidas de outras áreas: datas em texto viram data, textos em caixa alta, números em texto viram número e IDs duplicados ficam em vermelho. Inclui script em Python. |
| [padronizar-formulas](skills/padronizar-formulas/SKILL.md) | Encontra fórmulas que fogem do padrão da coluna e corrige a causa dos triângulos verdes de "fórmula inconsistente". |

### Formatação e apresentação

| Skill | O que faz |
|---|---|
| [formatar-tabela-indicadores](skills/formatar-tabela-indicadores/SKILL.md) | Aplica um padrão visual a tabelas de indicadores: cabeçalho, zebra, formatos de número por bloco, bordas e cabeçalho congelado. |
| [semlinhas](skills/semlinhas/SKILL.md) | Remove as linhas de grade de todas as abas de uma vez. |

### Controle e proteção

| Skill | O que faz |
|---|---|
| [planilha-controle-com-validacao](skills/planilha-controle-com-validacao/SKILL.md) | Transforma uma planilha preenchida por várias pessoas num modelo à prova de erro: listas suspensas, colunas automáticas bloqueadas, mensagens de orientação, duplicados em vermelho e datas fora do período em amarelo. |
| [proteger-planilha](skills/proteger-planilha/SKILL.md) | Protege ou desprotege todas as abas e a estrutura da pasta de trabalho de uma vez, mantendo filtro e classificação liberados. |

## Destaques

- **Período lido do nome do arquivo.** Na `planilha-controle-com-validacao`, um arquivo salvo como `10_2026_Controle.xlsx` já sabe que o período é outubro de 2026 e pinta de amarelo as datas fora dele, sem nenhuma célula auxiliar. No mês seguinte, basta salvar com o novo nome.
- **Corrigir a causa, não esconder o aviso.** A `padronizar-formulas` não apenas silencia o aviso de fórmula inconsistente: ela descobre o padrão dominante da coluna e reescreve só as células que fogem dele, mostrando a mudança antes de aplicar.
- **Nada é apagado sem o usuário ver.** Duplicados são destacados, não removidos, e toda skill termina com um relatório curto do que mudou.

## Como usar

1. Baixe a pasta da skill que quiser (cada uma tem um `SKILL.md`).
2. Compacte a pasta em `.zip` e envie na área de Skills das configurações do Claude.
3. Abra a planilha com o Claude no Excel e peça a tarefa, por exemplo "padroniza esse cadastro" ou `/semlinhas`.

As skills usam as ferramentas do Claude no Excel (Office.js). A `padronizar-cadastro` também roda fora do Excel, com Python e `openpyxl`.

## Autora

**Júlia Dias**, estudante de Estatística na UFMG.
[LinkedIn](https://www.linkedin.com/in/juliacadias)
