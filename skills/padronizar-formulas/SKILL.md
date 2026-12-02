---
name: padronizar-formulas
description: Detecta e corrige fórmulas inconsistentes com as vizinhas da mesma coluna num intervalo/planilha, eliminando a causa dos triângulos verdes de "fórmula inconsistente" do Excel. Use quando o usuário pedir para "padronizar fórmulas", "tirar os triângulos verdes", "ignorar/corrigir erros de fórmula inconsistente" ou "deixar as fórmulas iguais".
---

Padroniza fórmulas que divergem do padrão da coluna, removendo a causa dos avisos verdes de "fórmula inconsistente com a região". O botão nativo "Ignorar erro" NÃO é acessível via API, então este skill corrige a causa em vez de esconder o aviso.

## Quando usar
- "padronizar fórmulas", "deixar as fórmulas iguais", "tirar os triângulos verdes"
- "ignorar/corrigir os erros de fórmula inconsistente"
- Uma coluna onde a maioria das células segue um padrão de fórmula e algumas fogem dele.

## Escopo
- Se o usuário selecionou um intervalo (`<user_context>` → Selected ranges), trabalhe nesse intervalo.
- Senão, pergunte se é a planilha ativa inteira ou um intervalo específico.

## Passos

1. **Ler as fórmulas do intervalo.** Use `get_cell_ranges` para pegar valores E fórmulas de cada coluna do escopo.
   - Done when: você tem o mapa coluna→linha→fórmula de todo o escopo.

2. **Identificar o padrão de cada coluna.** Para cada coluna, normalize cada fórmula trocando as referências relativas de linha por um placeholder (ex.: `D7`→`D{r}`, `A7`→`A{r}`) e agrupe. O padrão dominante é o template com mais ocorrências.
   - Trate colunas alternadas: em dashboards é comum linha de VALOR (ex.: linhas ímpares) e linha de FAIXA/medalha (ex.: linhas pares) se alternarem. Compare cada célula só com as do MESMO tipo (mesma paridade / mesmo template base), nunca misture os dois padrões.
   - Done when: para cada (coluna, tipo de linha) você tem o template dominante e a lista de células divergentes.

3. **Listar as divergências ao usuário ANTES de escrever.** Mostre célula, fórmula atual e a fórmula padronizada proposta (com as referências de linha ajustadas). Cite os limiares/números que mudam (ex.: `>47` → `>47,99`).
   - Não invente o limiar "certo": use o que o template dominante da coluna usa naquela posição.
   - Done when: usuário confirmou (ou o pedido já era explícito para corrigir tudo).

4. **Escrever as fórmulas corrigidas.** Para cada célula divergente, gere a fórmula a partir do template dominante substituindo `{r}` pela linha real. Use `set_cell_range` com `allow_overwrite: true` (você está substituindo fórmulas existentes conhecidas). Escreva por coluna/seção, não tudo num payload gigante.
   - Done when: `formula_results` das células escritas não tem #REF!/#NAME!/#VALUE! e os valores continuam coerentes com os vizinhos.

5. **Verificar.** Releia o intervalo com `get_cell_ranges` e confirme que cada célula corrigida agora casa com o template da coluna. Reporte quais células mudaram e quais ranges você releu.

## Observação obrigatória ao usuário
Explique que padronizar a fórmula corrige a causa e faz o triângulo verde sumir. Se ele quiser APENAS esconder o aviso sem mudar fórmulas, isso é manual no Excel: selecionar as células → clicar no ícone ⚠️ → "Ignorar erro"; ou Arquivo → Opções → Fórmulas → desmarcar "Fórmulas inconsistentes com outras fórmulas na região".

## Cuidados
- Nunca altere fórmulas que já estão no padrão.
- Não mude referências absolutas (`$A$4:$I$14`): só ajuste a parte relativa de linha ao instanciar o template.
- Se uma célula diverge de propósito (valor claramente único, sem template dominante confiável), aponte e pergunte em vez de forçar.
