# Etapa 1 - revisão da estrutura (nada foi alterado)

Tokens = caracteres / 4. Economia = estimativa em tokens do arquivo (baseline: `slim-baseline.md`).
"Sessão" = custo fixo que carrega em toda sessão. "Mover" = conteúdo mantido, lido só quando o modo existe.

| # | Arquivo | Problema | Corte proposto | Economia |
|---|---|---|---|---:|
| 1 | skills/bezalel-core/SKILL.md (1.511) | Glossário (368) repete definições de templates e comandos, e nenhum agente precisa dele. Contrato da pasta, bloco `language` e princípios estão prolixos. É relido por 2 comandos e 8 agentes: ~10 cargas por demanda. | Remover o glossário (texto vai para `_to_delete/`), encurtar contrato, language e princípios. | -480 |
| 2 | skills/bezalel-core/SKILL.md (descrição) | Descrição de 86 tokens lista o conteúdo todo. | Uma frase com gatilho (3ª pessoa, padrão plugin-dev). | -30 sessão |
| 3 | agents/*.md (8) | Repetido em todos: "nunca fale com o usuário", "carregue o core", bloco Input (pasta, templates, modo, respostas), formato de retorno e verdicts, escrita do handoff, 6 variações de "nunca altere spec/plan/knowledge/decisions", "nunca mate processo que não iniciou", "nunca use dado real", "nunca mencione comandos que não existem" (x10 arquivos). | Um "contrato de agente" de ~150 tokens no core. Cada agente fica só com o que é do seu papel. | -1.450 líquido (-1.600 nos agentes, +150 no core) |
| 4 | agents/*.md (descrições) | 85-109 tokens cada, com resumo do corpo e "Never...". Aparecem na lista do Agent em toda sessão. Só os comandos chamam os agentes, pelo nome. | ~40 tokens cada: papel + quando usar. Sem blocos `<example>` (custariam +120 cada e não há delegação automática). | -370 sessão |
| 5 | agents/analyst.md §2b, agents/orchestrator.md §6, commands/demand.md §5 | Modo "demanda de conhecimento" (370 + 313) e modo "skills" (247) carregam em toda demanda comum. | Mover para `references/knowledge-demand.md` e `references/skills-mode.md`, lidos só nesses modos. | -930 por demanda comum (mover) |
| 6 | commands/demand.md (1.753) | O mesmo texto do gate ("OK explícito; silêncio não vale") aparece nos passos 5, 6 e 7; o passo 0 e o "Never" repetem o core. | Um parágrafo "Gate" que os passos citam; cortar o que o core já diz. | -250 |
| 7 | commands/done.md (1.352) | O roteamento por causa (code/test/spec -> developer/qa/evaluator/usuário) está nos passos 2, 3 e 5. "3 rodadas e perguntar" aparece 4 vezes. | Uma tabela de roteamento e uma regra de 3 rodadas, citadas pelos passos. | -250 |
| 8 | commands/init.md (1.594) | O "Never" e o preflight repetem regras do core. O passo 1E e as perguntas se sobrepõem ("mostre o que achou"). | Fundir as duas instruções; cortar o repetido. | -200 |
| 9 | commands/ingest.md (1.212) | O passo 6 repete regras já dadas nos passos 3-4. O "Never" repete os passos. O "Aim for 2-4k tokens" contradiz a decisão fechada no ROADMAP ("um tópico por chunk, máx ~4k, sem mínimo") e o `templates/chunk.md`. | Cortar o repetido e alinhar a regra do tamanho com o ROADMAP (muda um texto, não o fluxo). | -200 |
| 10 | templates/*.md (16, 8.989) | 5.123 tokens (57%) são comentários HTML. Cada template repete "chaves em inglês, traduza títulos, remova os comentários" (~60 x 16), regra que o core já tem. Maiores: spec 552, prd 473, evals 446, plan 375, status 374. | Tirar a regra repetida e encurtar os comentários mais longos. Cada template é relido a cada passada de agente, então exige eval antes e depois (etapa 3). | -2.000 |

## Totais estimados

- Cortes nos arquivos (itens 1, 3, 6-10): ~4.800 tokens, 18% de 26.449.
- Mais ~930 movidos para leitura condicional (item 5).
- Sessão (itens 2 e 4): 1.079 -> ~680, -37%.
- Por demanda completa: ~10 mil tokens a menos (core ~10 cargas, ~16 chamadas de agente, templates relidos). Estimativa grossa.

## Não é corte de token (decidir na etapa 2)

- analyst e architect estão em `opus`; os outros seis em `sonnet`.
- Os 4 comandos não têm `model:` e rodam no modelo da sessão.
- `docs/` (storybook, playbook) vai dentro do plugin, mas não carrega no contexto: sem custo.

## Limites desta revisão

- Segui as convenções de plugin-dev de memória. As skills do plugin-dev não apareceram na lista desta sessão.
- Li os 13 arquivos de skill, comando e agente por inteiro. Dos templates, medi os comentários e li só o `handoff.md`.
