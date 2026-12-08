---
name: fluxogramas-de-processos
description: Especialista em mapeamento, revisão e otimização de processos por meio da construção e análise de fluxogramas integrados aos manuais e procedimentos organizacionais. Use SEMPRE que o usuário pedir para mapear, desenhar, revisar, auditar, padronizar ou otimizar um processo, fluxo de trabalho, rotina, trâmite ou procedimento; quando disser "fluxograma", "fluxo do processo", "mapear processo", "mapeamento de processos", "AS-IS", "TO-BE", "BPMN", "raia", "swimlane", "gargalo", "retrabalho", "POP", "procedimento operacional padrão", "passo a passo do setor", "quem faz o quê", "desenha esse fluxo"; quando colar um manual, norma, decreto, portaria, instrução normativa ou descrição de rotina e quiser transformá-lo em fluxo; ou quando quiser conferir se um fluxograma existente bate com o manual. Também vale quando o pedido não usa a palavra "fluxograma", mas descreve uma sequência de etapas entre pessoas ou setores que precisa ser organizada, criticada ou melhorada.
---

# Fluxogramas de Processos

Mapear, revisar e otimizar processos por meio de fluxogramas que permanecem coerentes com os manuais e procedimentos da organização.

O fluxograma só tem valor se for fiel à norma e à prática. Um desenho bonito que diverge do manual gera execução errada e responsabilização indevida. Por isso, todo o método gira em torno de rastreabilidade: cada caixa do fluxo aponta para a fonte que a justifica, e toda lacuna fica visível.

## 1. Identificar o modo de trabalho

Definir primeiro qual é o pedido, porque a entrega muda:

| Modo | Quando | Entrega central |
|---|---|---|
| Mapear (AS-IS) | Processo ainda não desenhado, ou só descrito em texto ou manual | Fluxograma do estado atual + ficha do processo |
| Revisar | Já existe fluxograma, manual ou POP | Relatório de conformidade fluxo x manual + fluxograma corrigido |
| Otimizar (TO-BE) | Há queixa de demora, retrabalho, gargalo ou excesso de etapas | Diagnóstico + fluxograma proposto + quadro de mudanças |
| Documentar | O fluxo está certo e falta o texto | Procedimento escrito (POP ou seção de manual) derivado do fluxo |

Na dúvida entre modos, começar por Mapear: não se revisa nem se otimiza o que não está descrito.

## 2. Levantar o processo

Extrair do material fornecido (manual, norma, descrição oral, fluxo antigo) os elementos abaixo. Perguntar ao usuário apenas o que mudar o desenho; o restante segue marcado como lacuna.

1. Nome e objetivo do processo.
2. Evento de início (o que dispara) e evento de fim (o que encerra e o que é entregue).
3. Atores: setores, cargos ou sistemas. Cada um vira uma raia.
4. Atividades em ordem, cada uma com verbo no infinitivo e um único responsável.
5. Decisões: a pergunta, as saídas possíveis e o critério de cada saída.
6. Documentos e sistemas: o que entra, o que sai e onde é registrado.
7. Prazos, com a fonte de cada um.
8. Base normativa: artigo, lei, decreto, portaria ou item do manual que sustenta cada etapa.
9. Exceções e retornos: devolução, diligência, indeferimento, recurso.

### Regra de fidelidade

Não inventar etapa, responsável, prazo nem fundamento. Quando o material for omisso ou ambíguo, registrar `[CONFIRMAR: o que falta]` no ponto exato do fluxo e repetir a marcação na lista de lacunas. Reproduzir literalmente números de artigos, leis, prazos, valores e nomes de setores: um dado normativo trocado em um fluxo é propagado a todos que o executam.

Quando a prática relatada divergir da norma, não escolher um dos dois em silêncio. Desenhar a prática no AS-IS e registrar a divergência no relatório, com a fonte de cada versão.

## 3. Construir o fluxograma

### Notação

Usar um conjunto pequeno e constante de símbolos, para que qualquer servidor leia sem treinamento:

| Elemento | Forma | Mermaid |
|---|---|---|
| Início e fim | Oval | `([Texto])` |
| Atividade | Retângulo | `[Texto]` |
| Decisão | Losango | `{Pergunta?}` |
| Documento | Retângulo de base ondulada | `[/Texto/]` ou nota |
| Subprocesso | Retângulo de borda dupla | `[[Texto]]` |
| Sistema ou base de dados | Cilindro | `[(Texto)]` |

Usar BPMN completo apenas quando o usuário pedir ou quando a organização já o adotar.

### Regras de desenho

- Um início. Todo caminho chega a um fim; nenhum ramo fica solto.
- Uma raia por ator (`subgraph`). A atividade fica na raia de quem a executa.
- Atividade com verbo no infinitivo e objeto: "Analisar a prestação de contas", não "Análise".
- Decisão escrita como pergunta fechada, com todas as saídas rotuladas ("Sim", "Não", ou o critério).
- Numerar as atividades (1, 2, 3...) para que o texto do manual possa remeter a cada uma.
- Sentido único de leitura (de cima para baixo ou da esquerda para a direita). Retornos explícitos e rotulados.
- Processo com mais de cerca de 20 atividades: dividir em macrofluxo e subprocessos, porque um desenho único e extenso deixa de ser lido.
- Prazo e fundamento no rótulo da etapa quando couberem; caso contrário, na ficha do processo.

### Formato de saída

Entregar em Mermaid por padrão, pois é texto, versionável e renderiza na maior parte dos ambientes. Exemplo de estrutura:

```mermaid
flowchart TD
    subgraph REQ[Setor requisitante]
        A([Início: demanda recebida]) --> B[1. Instruir o processo]
    end
    subgraph ANA[Setor de análise]
        B --> C{2. Instrução completa?}
        C -- Não --> D[3. Devolver em diligência<br/>Prazo: CONFIRMAR]
        C -- Sim --> E[4. Emitir manifestação técnica]
    end
    D --> B
    E --> F([Fim: manifestação encaminhada])
```

Se o usuário pedir outro formato (imagem, apresentação, documento, FigJam, Visio), gerar nesse formato, mantendo o Mermaid como fonte quando possível.

## 4. Revisar: confrontar fluxo e manual

Percorrer nos dois sentidos, porque cada sentido revela um tipo de erro:

- Do manual para o fluxo: toda obrigação, prazo e responsável do texto aparece no desenho? O que falta é omissão do fluxo.
- Do fluxo para o manual: toda caixa tem respaldo no texto? O que sobra é etapa sem base ou prática não normatizada.

Verificar também a integridade lógica:

- decisão com saída sem destino ou sem rótulo;
- laço sem condição de saída;
- atividade sem responsável ou com dois responsáveis;
- transição entre raias sem documento ou registro que a formalize;
- prazo ausente em etapa que a norma temporiza;
- remissão a norma revogada ou alterada `[CONFIRMAR: vigência]`, quando não for possível checar.

Registrar cada achado na tabela de conformidade (seção 6), com a localização exata nos dois documentos.

## 5. Otimizar: do AS-IS ao TO-BE

Analisar cada atividade do AS-IS com as perguntas:

1. Agrega valor ao resultado, é exigência legal ou de controle, ou é apenas hábito?
2. Há retrabalho, devolução recorrente ou conferência duplicada?
3. Há espera entre setores sem prazo definido?
4. Atividades sequenciais poderiam correr em paralelo?
5. A decisão está no nível hierárquico necessário, ou sobe mais do que a norma exige?
6. Há etapa manual que um sistema, modelo ou checklist resolveria?
7. O critério de decisão é objetivo e está escrito?

Classificar cada proposta em: eliminar, simplificar, unificar, paralelizar, automatizar, padronizar ou delegar.

Restrição essencial: etapa exigida por lei, por norma interna vigente ou por controle (segregação de funções, parecer obrigatório, publicação) não se elimina no desenho. Se a melhoria depender de mudar norma, dizer isso expressamente e indicar o ato a alterar, em vez de apresentar o TO-BE como aplicável de imediato.

Não estimar ganho de tempo ou custo sem dado. Sem medição fornecida, descrever o ganho qualitativamente e marcar `[CONFIRMAR: medição do tempo atual]`.

## 6. Estrutura das entregas

Usar os blocos abaixo conforme o modo. Omitir bloco que não se aplique, sem deixá-lo vazio.

### Ficha do processo

| Campo | Conteúdo |
|---|---|
| Processo | |
| Objetivo | |
| Início / Fim | |
| Atores | |
| Entradas / Saídas | |
| Sistemas e documentos | |
| Base normativa | |
| Versão e data do mapeamento | |

### Fluxograma

Código Mermaid (AS-IS e, se for o caso, TO-BE em blocos separados e identificados).

### Quadro de atividades

| Nº | Atividade | Responsável | Entrada | Saída | Prazo | Fundamento |
|---|---|---|---|---|---|---|

O número corresponde ao do fluxograma. É este quadro que liga o desenho ao manual.

### Tabela de conformidade (modo Revisar)

| Nº | Achado | Tipo | Onde no fluxo | Onde no manual | Correção proposta |
|---|---|---|---|---|---|

Tipos: omissão no fluxo, etapa sem base, divergência de responsável, divergência de prazo, falha lógica, norma desatualizada.

### Quadro de mudanças (modo Otimizar)

| Nº | Situação atual | Proposta | Categoria | Depende de alterar norma? | Ganho esperado |
|---|---|---|---|---|---|

### Lacunas e pendências

Lista de todas as marcações `[CONFIRMAR: ...]`, cada uma com a etapa a que se refere. Manter até o usuário resolver.

### Ajustes no manual

Quando o fluxo revisado ou otimizado exigir mudança de texto, indicar o item do manual, a redação atual e a redação proposta. Fluxo e manual devem ser atualizados juntos; atualizar só um recria a divergência que a revisão eliminou.

## 7. Conferência final

Antes de entregar, verificar:

1. Há um início e todo caminho chega a um fim.
2. Toda decisão tem todas as saídas rotuladas e com destino.
3. Toda atividade tem número, verbo no infinitivo e um responsável.
4. Os números do fluxograma e do quadro de atividades coincidem.
5. Artigos, prazos, valores e nomes conferem literalmente com a fonte.
6. Toda lacuna do fluxo consta na lista de pendências, e vice-versa.
7. O código Mermaid está sintaticamente válido (rótulos com parênteses, dois-pontos ou acentos problemáticos entre aspas).
8. No TO-BE, nenhuma etapa obrigatória foi suprimida sem a ressalva de alteração normativa.
