---
name: padronizar-cadastro
description: Padroniza uma planilha de cadastro recebida de outra área: datas em texto viram data, textos em caixa alta, números em texto viram número e IDs duplicados ficam destacados em vermelho. Use quando o usuário pedir para "padronizar o cadastro", "tratar a planilha recebida" ou invocar /padronizar-cadastro.
---

# padronizar-cadastro

Deixa uma planilha de cadastro (colaboradores, clientes, produtos) pronta para conferência e carga em banco de dados. Resolve os problemas mais comuns de arquivos que chegam de outras áreas: datas digitadas como texto, nomes com espaços sobrando, números guardados como texto e registros repetidos.

## Antes de começar
Pergunte ao usuário, se não estiver claro:
- qual coluna identifica cada registro (o **ID**: matrícula, CPF, código do produto);
- quais colunas são numéricas, além do ID.

## O que a skill faz
1. **Datas:** colunas cujo cabeçalho contém "data" têm o texto `DD/MM/AAAA` convertido para data real (dia antes do mês) e formatado como `DD/MM/AAAA`. Valores que não forem data válida não são alterados e entram no relatório.
2. **Caixa alta:** os demais textos ficam em MAIÚSCULAS, sem espaços nas pontas e sem espaço duplo. O cabeçalho não muda. Acentos são mantidos.
3. **Números:** o ID e as colunas numéricas que vierem como texto viram número. IDs que começam com zero continuam texto, para não perder o zero.
4. **Duplicados:** formatação condicional que pinta de vermelho claro (`FFC7CE`, fonte `9C0006`) todas as linhas com ID repetido. A regra não é criada de novo se já existir.
5. **Nada é apagado:** duplicados são só destacados, para o usuário decidir o que fazer.
6. **Relatório** com número de linhas, datas convertidas, datas inválidas, textos padronizados e lista de IDs duplicados com as linhas.

## Como executar
Nunca edite o arquivo original: trabalhe numa cópia e entregue o resultado com o mesmo nome do arquivo de entrada.

Rode o script que acompanha esta skill:

```
python3 padronizar_cadastro.py entrada.xlsx saida.xlsx --id "Matrícula" --numeros "Salário,Carga Horária"
```

Entregue o arquivo e mostre o relatório em texto curto.

Se estiver rodando dentro do Excel (sem Python), aplique os mesmos passos direto na planilha ativa, com a regra de duplicados `=E($B2<>"";CONT.SE($B:$B;$B2)>1)` usando a letra da coluna de ID.
