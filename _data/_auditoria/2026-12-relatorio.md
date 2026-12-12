# Auditoria Candeia, dezembro de 2026: relatório final

Data: 2026-12-12. Branch: `fix/auditoria-candeia-2026-12`. Base: auditoria automática Candeia sobre `_data/lawfare.json` (extração de 03/12/2026, 2.029 fichas).

**Resultado geral:** o arquivo continua com 2.029 fichas. Nenhum ID foi reutilizado ou renumerado, e nenhuma ficha foi apagada. Nenhuma ficha protegida (1449–1511) foi alterada fora do que foi aprovado na fase 2.5 (campo de evidência de 1481–1505). Cada correção em ficha existente tem nota datada em `meta.observacao`.

## O que mudou por fase

| Fase | Commit | O que mudou |
|---|---|---|
| 1 | `68ab147cb8` | METHODOLOGY v2.9: próximo ID 2166 / T-286; título do §7b corrigido para "P01 a P14"; novo §2.5 "Níveis de evidência", com as duas definições encontradas (A e B) transcritas e marcadas `TODO: definição do mantenedor`. |
| 2 | `7e7a2e3505` | Grafia canônica das tags de padrão (143 fichas). Campos `patterns` e `padroes_ativados` renomeados para `padroes_sistemicos`. Rótulos de template removidos de pessoas (567 fichas; 29 receberam o valor de "Autoridade"). `g20`/`g7` → `cupula-g20`/`cupula-g7`. Tags repetidas removidas (118 fichas). Mesmas mudanças nas tags de 112 posts. |
| 2.5 | `d070368b76` | Evidência num campo único: `evidence_status` guarda o código e `evidencia_nota` o texto livre. Quando há dois níveis, vale o mais fraco. 41 fichas que só tinham a tag receberam o campo; a 2068 ficou fora (`ev-reported`). |
| 2.6 | `a0e2c725fa` | Adendo: os demais rótulos de template e códigos de padrão saíram de `pessoas_envolvidas` (1.138 fichas; o campo ficou vazio em 1.095). O extrator passa a ignorar esses rótulos. |
| 3 | `246d5528f9`, `f90d01ac03`, `c5f6b37f01` | Fontes da ficha 1551. Descrições escritas a partir das fontes listadas: 82, 95, 114, 161, 424, 709, 843, 283, 284, 823, 827, 849, 850. Títulos com ">" restaurados (445, 446, 469, 621, 843, 1152). Fichas sem fonte que as sustente foram para pendências. |
| 4 | `6372291e35` | Fichas indistinguíveis corrigidas com fonte nova lida: 553, 573, 729, 765, 815, 882, 962, 1085 (datas, títulos e evidência). Grupos de duplicatas encaminhados à fase 5. |
| 5 | `560cd47b54` | 61 pares classificados (`duplicatas-2026-12.md`). 36 duplicatas marcadas com `meta.duplicata_de`; fontes, padrões e pessoas únicos copiados para o ID menor. 7 pares de mesmo evento ligados por `connections`. `_plugins/duplicatas.rb` tira a duplicata das listagens, tags, busca, feed e sitemap e redireciona a página dela. Os scripts de contagem deixam de contar duplicatas. |
| 6 | `52928884a2` | `lawfare-unified-corpus.json`: `padroes_referencia` com os nomes canônicos do §7b. `claude.ai-corpus-ids-sync.json`: IDs conferidos (último 2165, próximo 2166); "Formalizar P04b" marcado como concluído. Relatório de higiene (títulos longos, excesso de tags). |
| build | (commit de `docs/`) | Site regenerado com todas as fases. |

## Contagens antes e depois

"Antes" é a extração de 03/12. "Fase 4" é o estado antes das duplicatas, ainda com todas as 2.029 fichas. "Final" exclui as 36 duplicatas marcadas.

### Padrões (`tools/count_patterns.py`)

| Linha | Antes | Fase 4 | Final |
|---|---|---|---|
| Fichas contadas | 2.029 | 2.029 | 1.993 (36 duplicatas fora) |
| sem-padrao | 1.006 | 1.006 | 986 |
| P5 recurso público | 383 | 383 | 379 |
| P3 captura judicial | 260 | 260 | 253 |
| P10 infraestrutura compartilhada | 167 | 167 | 166 |
| P11 loop de extração | 135 | 135 | 134 |
| P2 inversão / retaliação | 113 | 113 | 112 |
| P6 silêncio e prescrição | 89 | 89 | 89 |
| P4 narrativa | 66 | 66 | 66 |
| P9 captura cultural | 52 | 52 | 51 |
| P1 anulação processual | 47 | 47 | 46 |
| P4b both-sidesism | 43 | 43 | 43 |
| P13 porta giratória | 35 | 35 | 34 |
| P8 fintechs | 32 | 32 | 32 |
| P7 captura transgeracional | 18 | 18 | 17 |
| P14 espionagem de Estado | 9 | 9 | 9 |
| P12 capacidade analítica | 2 | 2 | 2 |

As fases 1 a 4 não mudaram nenhuma contagem de padrão. Todas as quedas vêm de não contar as duplicatas. P4 ficou em 66 porque entrou em 1637 e 1638 e saiu das duplicatas 1822 e 1823.

### Documentação por gravidade (`tools/count_dimensions.py`)

Própria / fraca / ausente:

| Gravidade | Antes | Fase 4 | Final |
|---|---|---|---|
| G1 | 40 / 0 / 0 | 40 / 0 / 0 | 39 / 0 / 0 |
| G2 | 389 / 212 / 48 | 395 / 207 / 47 | 389 / 198 / 47 |
| G3 | 300 / 389 / 52 | 313 / 378 / 50 | 310 / 370 / 50 |
| G4 | 106 / 112 / 87 | 106 / 112 / 87 | 103 / 109 / 87 |
| G0 | 201 / 61 / 32 | 201 / 61 / 32 | 201 / 58 / 32 |
| Fila de resgate (G1–G2 sem fonte própria) | 260 | 254 | 245 |

## Pendências que dependem do mantenedor

### Decisões de método

1. **Definição dos níveis de evidência** (METHODOLOGY §2.5): escolher a definição A (quatro níveis, `artigos/lawfare-timeline-projeto-xarticle.md`) ou a B (três níveis, dossiê Gilmar Mendes).
2. **`ev-reported`** (ficha 2068): quinto nível ou equivalente de um dos quatro?
3. **P03-A** (1926–1936, mortes de réus do 8/1): virar subpadrão candidato na METHODOLOGY, ser absorvido em P03 ou sair. Se sair, 1929, 1931 e 1934 ficam sem classificação.
4. **P12-B** (1594 e 1857 no `lawfare.json`; 1590, 1592 e 1594 no `lawfare-unified-corpus.json`): formalizar ou remover. Remover exige marcar `sem-padrao`.
5. **P03-B** (ficha 2022 no `lawfare-unified-corpus.json`): não está no §7b.
6. **Subpadrões sem padrão-mãe que não são candidatos da METHODOLOGY:** P05-B em 980 e 1187 (1936 é candidato). P01-B em 1805, 1807, 1808 e 1809 aguarda a mesma decisão de candidatura.
7. **13 divergências entre as tags de padrão e o campo `padroes_sistemicos`:** 1497–1500 e 1502–1505 (protegidas) e 1572–1576. As oito `sem-padrao` da verificação 2.3 estão entre elas. Nada foi alterado.

### Fichas cuja fonte não sustenta o conteúdo (fase 3)

31, 34, 35, 36, 37, 38, 41, 46, 61, 66, 68, 72, 73, 74, 83, 107, 109, 328, 343, 834, 1260. O motivo de cada uma está em `_data/classificacao-padroes/auditoria-candeia-fase3-2026-12-12.json`. Precisam de fonte nova ou de revisão do conteúdo.

### Fontes que não foi possível ler (fase 3)

371, 416, 446, 691, 733, 816, 825, 830, 832 (404), 836, 837, 840, 1286. As ferramentas de leitura recusam bbc.com, g1, O Globo, Band, tse.jus.br e web.archive.org, e o curl não foi autorizado nesses hosts. Na 1286 só há páginas iniciais de veículos. Como 825, 830, 836, 837 e 446 agora são duplicatas, a pendência delas passa para o ID canônico (824, 829, 836, 445).

### Divergências e dados não confirmados

- **161:** a nota P14 da METHODOLOGY fala em denúncia contra a ex-secretária; o Bahia Notícias (29/07/2008) diz que o inquérito contra Kátia Alves foi arquivado.
- **823:** o título diz "com apoio do PT", mais do que a fonte sustenta (anotado em `meta.observacao`).
- **Prorrogações sem data confirmada** (fase 4): 477, 535, 589, 673, 685, 700, 718, 794, 841. Decisão da fase 4: aguardar a liberação de sigilo, se houver, e dar prioridade a ev-confirmed.
- **Prorrogação de 01/07/2020** sem ficha.
- **1206:** a data (01/08/2025) diverge da fonte (20/08/2025).
- **1638:** ficha canônica com D12/G3, enquanto a duplicata 1823 tinha D10/G4. Dimensão e gravidade não foram copiadas.
- **Pares de duplicata sem fonte para decidir** (fase 5): 466/467, 259/261, 183/314, 882/1095.
- **Grupos do decano sem fonte** (fase 4): título e data já os distinguem.

### Lacunas de volume

- Cerca de 190 descrições curtas dependem só de páginas de compilação. Recomenda-se uma rodada de busca de fonte nova.
- A faixa "para revisar" de duplicatas (cosseno 0,93–0,96) tem 208 pares, só registrados.
- Restam itens isolados em `pessoas_envolvidas` que não são nomes nem rótulos comuns, como títulos de tópico com dois-pontos ("Certidões Informais:"). Alguns nomes reais também vêm com dois-pontos ("Vildete da Silva Guardia:").
- Higiene, só relatório (`fase6-higiene-2026-12-12.md`): 436 títulos com mais de 120 caracteres e 65 fichas com mais de 15 tags.

### Site

- Posts com o mesmo slug geram a mesma URL (`/posts/:title/`) e só um é publicado. O build final ainda aponta 37 conflitos desse tipo, todos anteriores a esta auditoria. Exemplos: prorrogações; Zelotes em escandalos, justica, bancos e operacoes; Malafaia e o inquérito contra Flávio Bolsonaro em lawfare/operacoes e lawfare/stf. Nenhum par marcado na fase 5 continua em conflito, porque o post duplicado sai do site. Os pares que restam ou são candidatos a duplicata fora da faixa ≥ 0,96, ou precisam de permalink próprio.
- Build final de 2026-12-12: concluído sem erro, em cerca de 26 minutos. Conferido: os 12 redirecionamentos de duplicatas com URL diferente funcionam; nos 23 casos de mesma URL, a página publicada é a canônica (exemplo: 826, com a descrição da fase 3); nenhuma duplicata aparece em `search.json`.

## Arquivos desta auditoria

- `_data/_auditoria/duplicatas-2026-12.md`: tabela de classificação da fase 5.
- `_data/_auditoria/fase4-indistinguiveis-2026-12-12.json`: registro da fase 4.
- `_data/_auditoria/fase5-duplicatas-2026-12-12.json`: registro da fase 5.
- `_data/_auditoria/fase6-higiene-2026-12-12.md`: higiene.
- `_data/classificacao-padroes/auditoria-candeia-fase3-2026-12-12.json`: registro da fase 3.
