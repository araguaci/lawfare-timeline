# Próximos passos · lawfare-timeline

**Atualizado:** 2026-12-20 (main 2179 · T-285)

> Espelho: `docs/TODO.md` · Notas: `_data/processados/todo.md` · Legado: `docs/TODO-LEGACY.md`

---

## Snapshot

| Track | Last | Próximo | Validação |
|-------|------|---------|-----------|
| Main | **2179** | **2180** | lawfare.json **2.040** entradas (36 marcadas como duplicata) · validate-ids 0 erros |
| Thematic | **T-285** | **T-286** | T-282–T-285: Dragão e a Onça |
| Dragão e a Onça | **2177** / **T-285** | — | 27 UFs cobertas; `dragao-onca.json` com 213 registros |
| Fila `_data/todo/` | `_staging/` HTML/MD | — | nenhum lote pendente |

---

## Rodada 20/12/2026 ✅ — Linha do tempo por ano

- **`/timeline/`** virou índice de anos com a contagem e os 20 últimos registros (de 1.632 KB para cerca de 51 KB de HTML). Cada ano tem página própria (`/timeline/2026/`); os anteriores a 2003 ficam em `/timeline/ate-2002/`. As páginas são geradas por `_plugins/timeline_years.rb`.
- **Sem data:** os 11 textos datados de 01/01/1900 aparecem como "Sem data"; os posts não mudaram.
- **Links:** 8 links para `/timeline/entries/ID` (404), em 5 posts do Dragão e a Onça, agora apontam para os posts.

---

## Rodada 19/12/2026 ✅ — Paginação, peso das páginas e fichas 2178–2179

- **Paginação (PR #79):** `/page2` a `/page228` davam 404 em produção porque estavam no `.gitignore` e no `.vercelignore`. Voltaram ao ar, com 10 posts por página.
- **Peso:** a home caiu de 310 KB para 56 KB de HTML. O excesso era espaço em branco dos laços do painel lateral.
- **Scripts:** CSS e botão Buy Me a Coffee carregados uma vez só; Mermaid apenas nas 11 páginas com diagrama.
- **Busca:** o `search.json` (1,57 MB) só é baixado quando alguém usa o campo de busca; as páginas de tags ainda o carregam ao abrir.
- **Indecoro:** fontes com endereço, datas corrigidas e 3 fichas removidas.

| ID | Data | Fato | Evidência |
|---|---|---|---|
| **2178** | 15/12 | STF valida a Lei da Dosimetria (Lei 15.402/2026); recálculo das penas é caso a caso, com Moraes | ev-confirmed |
| **2179** | 17/12 | PGR segue sem decidir sobre Moraes, Toffoli e Nunes Marques; Fachin abre novo prazo de 15 dias | ev-confirmed |

## Rodadas de 01 a 16/12/2026 ✅ — Resumo

| IDs | Conteúdo |
|---|---|
| **2114–2115** | USAID Files: Meta e YouTube |
| **2116–2165**, **T-282–T-285** | O Dragão e a Onça: atualização de dezembro, Neusoft e Os Sete de Fora |
| **2166–2167** | Alckmin e Bornhausen, renumerados após colisão em 1577/1578 |
| **2168–2176** | Faroeste (Sandra Inês Azevedo) e penduricalhos |
| **2177** | Estudo do INPI sobre bioinsumos da Amazônia |

Auditoria Candeia (PR #72): relatório e decisões em aberto em `_data/_auditoria/2026-12-relatorio.md`.

---

## Rodada 29/11/2026 (b) ✅ — Penduricalhos 2026 (IDs 2050–2061)

O corpus não registrava penduricalhos depois de 08/08/2026, nem nada fora do Judiciário. Lote `_data/processados/lawfare-batch-penduricalhos-2026-2050-2061.json`:

| ID | Data | Fato |
|---|---|---|
| 2050 | 28/01 | Moraes tira receitas próprias do MPU do arcabouço fiscal |
| 2051 | 03/02 | Congresso aprova R$ 790 mi para servidores da Câmara e do Senado |
| 2052 | 18/02 | Lula sanciona Leis 15.349/15.350/15.351 e veta a licença indenizável |
| 2053 | 11/06 | TCE-RJ: R$ 11,8 mi a sete conselheiros; quase R$ 3 mi em um mês |
| 2054 | 11/06 | TCU cria a Gaac "indenizatória" por portaria |
| 2055 | 15/07 | TCU decide por 8×1, contra a área técnica, teto separado para chefias |
| 2056 | 12/08 | Moraes e Dino mandam devolver em sete TJs |
| 2057 | 14/10 | MPs de SP, RJ e MG dobraram a média na janela da regulamentação |
| 2058 | 09/11 | Manifesto: R$ 24,3 bi acima do teto em 2025 |
| 2059 | 10/11 | Pedido de R$ 533 mi em crédito extra; a Justiça Federal recua |
| 2060 | 10/11 | TJMS: cerca de 210 magistrados acima do teto local |
| 2061 | 11/11 | Pacote fiscal: 120 dias para regulamentar verbas indenizatórias |

Também nesta rodada:
- Entradas 1439–1448 marcadas com P11, e P05 quando registram pagamento.
- Candidato P11-B incluído no METHODOLOGY (v2.5).
- Atualização no T-226 e no post "Treze padrões".

Pendências:
- Decisão do STF sobre os R$ 324 mi do MPU.
- Número e tramitação do PLP do pacote fiscal (relator Eduardo Braga).
- Valor devolvido pelos sete TJs.
- Situação dos vetos de fevereiro.
- Contestação do acórdão do TCU de 15/07.
- ~~Entradas de penduricalhos de 2023–2025 sem padrão~~: resolvido. As 64 entradas foram marcadas com P05+P11 (a 1028, PL dos Supersalários, com P06+P11).
- Cobertura geral de padrões: 1.934 de 1.934 entradas classificadas (100%), 989 delas `sem-padrao`. Em 30/11 saíram do corpus 63 páginas de tópico sem conteúdo (ids 1340–1402), 19 entradas de dossiê sem lastro, as duplicatas 1971, 1225 e 1293 e os 12 textos de reflexão (ids 1–12) (listas em `_data/classificacao-padroes/`). Candidatos sem código em aberto: "governo por liminar" (30), "venda de decisão judicial" (52), "indenização assimétrica por erro judiciário" (1512, 1513, 1836, 1838) e, como possibilidade, bloqueio em massa de sites sob sigilo (1590–1594). Recontar com `python tools/count_patterns.py --markdown`.
- **Dimensões e gravidade (METHODOLOGY v2.7, §7c):** as 989 entradas `sem-padrao` receberam dimensão (D00–D12) e gravidade (G0–G4) em 30/11 (`_data/classificacao-padroes/sem-padrao-dimensoes-2026-11-30.json`; artigo `_posts/2026-11-30-sem-padrao-nao-e-sem-gravidade.md`). Pendências: (1) **fila de resgate**, 147 entradas G1/G2 sem fonte própria, a começar por 898 e 1077, que não têm nenhuma URL (`python tools/count_dimensions.py --fila 147`) [19/12: 898 e 1077 já têm fontes; a fila, agora com todo o corpus, está em 245]; (2) ~~aplicar os dois eixos às 945 entradas com padrão~~ (feito em 01/12); (3) fundir a id 1152, sem título nem descrição, com a 1156; (4) testar as URLs do corpus e registrar quantas já retornam 404.
- **USAID Files × Brasil (01/12/2026):** entradas 2071–2073 publicadas a partir dos quatro PDFs originais (snapshots do Wayback de 25/11/2026, SHA-256 no `_meta` do lote em `_data/processados/lawfare-batch-usaid-files-2071-2073.json`). Varredura dos demais arquivos feita em 01/12 (222 dos 248 PDFs estavam no Wayback) e relato da Meta publicado na 2114. Pendente: documentar repasse ao Brasil ligado ao relatório (sobe M de 2071).
- **Lote de 01/12/2026 (2074–2113, T-281, patch 1632):** cinco lotes e o estudo T-281 publicados (registro em `_data/classificacao-padroes/lote-2074-2113-2026-12-01.json`). Resolvido no mesmo dia: Fux deu o voto de desempate no Tema 118 (21/10/2026, 6 a 5), sem suspeição, e a 2107 subiu para G1; E$quema S foi extinta na Justiça estadual do RJ em 04/04/2022, com anulação da delação de Diniz (2100); o PAD de Olair Sampaio teve o afastamento negado e o juiz segue em atividade (2112); capa do T-281 em `assets/img/estudos/tribunal-de-familia-frontmatter-hero.webp`. Pendências: (1) ~~três candidatos a padrão~~: formalizados em 01/12/2026 como P06-C (punição pelo processo), P13-B (nomeação de confiança pessoal) e P13-C (canal de acesso familiar), METHODOLOGY v2.8, 26 entradas marcadas; falta medir a assimetria de cobertura (P06-C) e a taxa de suspeição dos nomeados (P13-B); (2) segunda fonte ainda não localizada em 01/12/2026 para a inadmissão dos recursos do MPF no caso Léo Lins (2081, só O Fator), para a carteira de Rodrigo Fux no Tema 118 (2107, só Broadcast) e para o caso Domingos Costa × desembargador José Jorge Figueiredo dos Anjos (busca sem resultado; continua fora); (3) sem novidade pública em 01/12/2026: PP do CNJ sobre o desembargador Cogan (2109, sigiloso), recurso de Linhares ao TJMA (2111), vaga de Barroso no STF sem novo indicado (2092), AImp 45 Janot × Gilmar (2098), código de conduta do STF ainda com a relatora (2108), modulação do Tema 118 em embargos (2107); (4) `_data/automacao/guardiao-wayback.json` e `monitor-tribunal-de-familia.json` são especificações de automação, não lotes: saíram da fila e ainda não têm script.
- **Revisar 1843 e 1846:** tipificadas como P02+P07 e P02+P06 antes das regras atuais. Os mesmos fatos aparecem como 1330/1339 (P10) e 1326 (P03+P10), coerentes com o T-271.
- **Dossiê, revisão de evidência:** das 22 entradas pendentes, 19 saíram do corpus. Restam 868 e 985 (a fonte não sustenta o fato) e 614 (contradiz o corpus). Verificar, corrigir ou remover.

## Rodada 29/11/2026 ✅ — Varredura nacional 26/10–29/11

Varredura web dos eixos abertos (INQ 4.781, Master×STF, Flávio, 8/1). Lacuna encontrada: a saída de Flávio do país (26–31/10) não entrou na rodada de 11/11. IDs **2041–2049** livres, sem realocação. Batch: `_data/processados/lawfare-batch-varredura-nov2026-2041-2049.json`.

| ID | Data | Conteúdo | Evidência |
|----|------|----------|-----------|
| **2041** | 25/10 | PF pede apreensão dos passaportes 7 min após o resultado (21h09 → 21h16); Moraes defere na mesma noite sem ouvir a PGR | ev-confirmed (fonte única replicada) |
| **2042** | 27/10 | Flávio cruza por Puerto Iguazú e entra em Miami com passaporte diplomático cancelado | ev-confirmed (rota/financiador: ev-alleged) |
| **2043** | 31/10 | Trump: «pode ficar o tempo que quiser»; Rubio nega ajuda | ev-confirmed (Jason Miller: ev-alleged) |
| **2044** | 10/11 | Defesa de Vorcaro pede Gilmar e aciona a CIDH | ev-confirmed |
| **2045** | 19/11 | Fachin envia à PGR relatórios sobre Moraes, Mendonça, Nunes Marques, Toffoli; arquiva 6 | ev-confirmed |
| **2046** | 25/11 | Relatórios omitem 47 das 52 mensagens e o contrato Barci; PF nega | ev-contested |
| **2047** | 27/11 | Fachin libera R$ 316,4 mi ao BRB | ev-confirmed |
| **2048** | 28/11 | 11ª fase Compliance Zero: prisão de Augusto Lima | ev-confirmed (Credcesta: ev-alleged) |
| **2049** | 29/11 | STF pauta Lei da Dosimetria (04–15/12) | ev-confirmed |

**Status atualizados:** 1899 recebeu fontes (STF/CNJ/Migalhas) e virou ev-confirmed · 1925 corroborado (Agência Brasil/Misereor) e virou ev-confirmed · 1907/1908 rechecados, seguem ev-alleged · seção «Atualizacao 2026-11-29» em 2032, 2037, 2038, 2039, 2040.

Não registrado (sem fonte suficiente): internação de Bolsonaro em 20/11 (uma fonte); data da diplomação de Lula (não localizada).

---

## Rodada 11/11/2026 (c) ✅ — Raspagem out–nov sem colidir IDs

A fila pedia **2025–2033** (2º turno, INQ 4.781, Vorcaro×Moraes) e **T-276**. Essa faixa já era o capítulo Sun Tzu (**2025–2031** / **T-276**). Sem overwrite. Referências internas reescritas para os IDs novos. **2037** e **2038** (mensagens e encontros) seguem `ev-contested`. **2040** (temor no STF / Brasil 247) segue `ev-alleged`.

| Na fila | Final | Conteúdo |
|---------|-------|----------|
| 2025 | **2032** | PF envia ao STF segundo inquérito contra Flávio Bolsonaro (Willer Tomaz); relatoria Moraes |
| 2026 | **2033** | Zanin prorroga o 2º turno até 19h; TSE pausa a divulgação |
| 2027 | **2034** | Flávio não reconhece o resultado e desiste da anulação no dia seguinte |
| 2028 | **2035** | Fachin arquiva três investigações do INQ 4.781 (Malafaia, Eduardo, Fiuza) |
| 2029 | **2036** | Fachin arquiva mais cinco e revoga preventiva de Flávia Cordeiro Magalhães |
| 2030 | **2037** | UOL recupera 316 interações Vorcaro–contato atribuído a Moraes |
| 2031 | **2038** | Encontros de 14 e 16/11/2025; pesquisa sobre Tremembé |
| 2032 | **2039** | Fachin arquiva o INQ 4.781 após 2.797 dias e preserva ações derivadas |
| 2033 | **2040** | PCO cobra abertura integral dos autos |
| T-276 | **T-277** | [INQ 4.781 — ciclo fechado](/posts/2026-11-11-inq-4781-ciclo-fechado-20192026-arquivado-por-conflito-interno-nao-por-controle-externo/) |

2025–2031 e T-276 intactos (CPFL/State Grid e Sun Tzu). Próximo main **2041** · próximo temático **T-278**.

---

## Rodada 11/11/2026 (b) ✅ — T-276 Sun Tzu

Capítulo 19 de O Dragão e a Onça. Os IDs provisórios **1986–1992** colidiam com o corpus (já em 2024). Renumerados para **2025–2031**. T-276 estava livre. T-275 permanece no sync.

| Final | Conteúdo |
|-------|----------|
| **2025–2031** | Camargo/CPFL, Concremat/CCCC, fechamento CPFL, Cotton, BNDES–Cexim, CEBC 2025, UHV State Grid |
| **T-276** | [Vencer sem lutar](/posts/2026-11-11-t276-dragao-onca-suntzu/) |

Dossiê: `odragaoeaonca/dragao-onca-suntzu.html`. **2025** segue `ev-alleged` no nexo Lava Jato → venda. Próximo main **2032** · próximo temático **T-277**.

---

## Rodada 11/11/2026 ✅ — Fila 9/jan + Fé e voto sem colidir IDs

A fila pedia **1986–1988** (dia 9/jan e imagens) e outro **1986** (Fé e voto). Esses números já estavam no corpus, de Stoppe/COP28 (**1986**) a Gilmar/impeachment (**2020**). O sync ainda marcava last **1985**. Sem overwrite. Referências internas do lote do 9/jan foram reescritas para os IDs novos.

| Na fila | Final | Conteúdo |
|---------|-------|----------|
| 1986 | **2021** | Exército barra a PM na noite de 8/1; prisões adiadas para 9/1 |
| 1987 | **2022** | ~1.200 levados ao ginásio da ANP; 599 liberados |
| 1988 | **2023** | Imagens do Palácio da Justiça apagadas (4 de 185 câmeras) |
| 1986 | **2024** | Estudo «Fé e voto» (More in Common / Passagens-UFRJ) |
| T-275 | **T-275** | [Quem falou e quem calou](/posts/2026-10-21-quem-falou-quem-calou-8jan-oab-ongs/) |

Posts: [2021](/posts/2023-01-08-comando-do-exercito-barra-pm-em-frente-ao-qg-na-noite-de-81-e-operacao-de-retirada-e-adiad/) · [2022](/posts/2023-01-09-cerca-de-1200-pessoas-do-acampamento-do-qg-sao-levadas-em-mais-de-40-onibus-ao-ginasio-da-/) · [2023](/posts/2023-08-29-pf-confirma-a-cpmi-que-imagens-das-cameras-do-palacio-da-justica-de-81-foram-apagadas-mini/) · [2024](/posts/2026-10-11-more-in-common-brasil-e-passagensufrj-publicam-estudo-fe-e-voto-propaganda-eleitoral-em-32/).

Catch-up do sync: **1986–2020** anotados como já presentes em `lawfare.json`, sem reescrever fichas. Próximo main **2025** · próximo temático **T-276**.

---

## Rodada 18/10/2026 ✅ — Caserna/Poder + Estado comprador

Lote já vinha numerado no próximo livre (**1974** / **T-273**). Sem realocação. HTML `privatizaram-para-estados.html` foi para `_staging/` (não é ID). T-274 recebeu `tipo: analise_estrutural` para o sync não explodir em `entries` string.

| Faixa | Conteúdo |
|-------|----------|
| **1974–1979** | Caserna e poder: Villas Bôas/Twitter, ADI 6457, recusa da minuta, AP 2668, execução das penas, STM |
| **1980–1985** | Estado comprador: Galeão/TCU, Aena, Zurich/Natal, State Grid, OPP-4, ITG02 (contraexemplo) |
| **T-273** | [Ciclos do Brasil — Caserna e Poder](/posts/2026-10-07-ciclos-do-brasil-caserna-poder/) |
| **T-274** | [Estado comprador](/posts/2026-10-10-estado-comprador-privatizaram-para-estados/) |

Ponte Itaparica / CEEE-T / Foz do Amazonas **não** duplicadas (já 1719–1725, 1763, 1759). IDs 1918–1973 intactos. Próximo main **1986** · próximo temático **T-275**.

---

## Rodada 06/10/2026 (b) ✅ — Fila lock/todo sem colidir IDs

Lote em `_data/lock/` pedia **1918–1944** (Master/RPPS/Cedae/STF) e colidia com Brumadinho **1918–1925** e mortalidade 8/1 **1926–1942**. Realocado **+25 → 1943–1969**. `PENDENTE_SYNC` → **1970–1971**. Gilmarpalooza → **1972**. Comparação P05 → **1973**. HTML rotulados T-270/T-271 viraram **T-271** (Sete de Onze) e **T-272** (Sob Medida); T-270 permanece o Compilado. Batch `1943–1959` da fila era **duplicata** de 1926–1942 — arquivado sem merge.

| Faixa | Conteúdo |
|-------|----------|
| **1943–1946** | Impedimento STF / Rodrigo Fux / Iter / Kassio |
| **1947–1951** | Crise Moraes (editoriais, OAB, Fachin, sessão 15/09, imprensa) |
| **1952–1957** | Gilmar–Alcolumbre–Motta–Castro |
| **1958–1961** | Patrocínios / Iter / Dark Horse |
| **1962–1963** | RPPS + encerramento da delação Vorcaro |
| **1964–1969** | Rioprevidência / Cedae / Castro |
| **1970–1971** | Coronel PCC/SSP + visto da embaixadora Viotti |
| **1972** | Gilmarpalooza / Four Seasons Lisboa |
| **1973** | Comparação P05 (bloqueios 8/1 vs. acesso Vorcaro) · `ev-inference` |
| **T-271** | [Sete de Onze](/posts/2026-09-17-sete-de-onze-stf-banco-master/) |
| **T-272** | [Sob Medida](/posts/2026-09-17-sob-medida-rioprevidencia-cedae/) |

Sem overwrite de 1918–1942. Próximo main **1974** · próximo temático **T-273**. HTML/EPUB em `docs/` ainda não republicados nesta rodada.

---

## Rodada 06/10/2026 ✅ — T-270 Compilado Lawfare

Estudo-livro em [`_posts/estudos/2026-10-06-compilado-lawfare.md`](_posts/estudos/2026-10-06-compilado-lawfare.md): **Parte A** síntese por eixos + catálogo com URL canônica; **Parte B** texto integral dos **128** estudos de `_posts/estudos`, links internos absolutos. Gerador: `tools/build_compilado_lawfare.py`. JSON: `_data/processados/thematic-T270-compilado-lawfare.json`. Não altera `lawfare.json`. Permalink: `/posts/2026-10-06-compilado-lawfare/`.

---

## Rodada 13/09/2026 (b) ✅ — Mortalidade 8/1 · P05 · Madame Satã

Lote na fila veio como `1918-1934` e **colidia** com Brumadinho. Realocado para **1926–1942** (17 fichas). Sem overwrite. `ev-alleged`: 1934 (Cláudio Fernando), 1938 (Rebeca Ramagem). `ev-contested`: 1929 (Eder Jacinto), 1941 (festa Madame Satã / presença de autoridades).

| Faixa | Conteúdo |
|-------|----------|
| **1926–1936** | Óbitos da coorte 8/1 (Papuda, tornozeleira, ANPP, exílio) |
| **1937–1940** | Bloqueios patrimoniais (Paola Daniel, Rebeca Ramagem, Allan dos Santos, Marcos do Val) |
| **1941–1942** | Vorcaro / Madame Satã e derrubada do perfil @anatrackid |

## Rodada 13/09/2026 ✅ — T-269 premissa protetora (só confirmado)

Três rascunhos (`suspensao-simetrica`, `captura-cultural-bonhoeffer`, `selectividade-imprensa-stf`) unificados em [T-269](/posts/2026-09-13-premissa-protetora-julgamento-critico-o-que-se-confirma/). T-268 permanece O Loop da Lama. Descartadas alegações sem fonte primária (autoria do vídeo, audiência, 2000 exilados, «toda a imprensa», The Economist secundária). JSON em `_data/processados/thematic-T269-premissa-protetora-confirmado.json`.

## Rodada 12/09/2026 ✅ — O Negócio da Lama / Brumadinho

| Faixa | Batch | Conteúdo |
|-------|-------|----------|
| **1918** | `brumadinho-negocio-lama` | Acordo de confidencialidade Vale–Green Metals–Flapa (20/07/2017) |
| **1919** | mesmo lote | LAC1 COPAM + anúncio New Steel US$ 500 mi no mesmo dia (11/12/2018) |
| **1920** | mesmo lote | Laudos TÜV SÜD e arquivamento do MP de Brumadinho |
| **1921** | mesmo lote | Perícia da PF: perfuração da Vale como gatilho da B1 |
| **1922** | mesmo lote | Declaração à CVM (rejeito ≠ ativo) vs. tese ao CADE |
| **1923** | mesmo lote | Incorporação/extinção da New Steel (R$ 78,5 mi vs. R$ 1,9 bi) |
| **1924** | mesmo lote | STJ mantém reabertura da ação penal contra Schvartsman |
| **1925** | mesmo lote | Audiências em Munique contra a TÜV SÜD (`ev-alleged`) |
| **T-268** | mesmo lote | [O Loop da Lama](/posts/2026-06-12-o-loop-da-lama-rejeito-como-ativo-bilionario-perante-o-cade-passivo-inexistente-perante-a-/) |

IDs 1918–1925 e T-268 estavam livres. Sem realocação. Datas mês-only (1920, 1925) normalizadas para o dia 01. **1925** permanece `ev-alleged` (fonte única).

---

## Rodada 11/09/2026 (b) ✅ — A Turma / Compliance Zero

| Faixa | Batch | Conteúdo |
|-------|-------|----------|
| **1914** | `turma-lauro-jardim` | 3ª fase: milícia «A Turma» e plano de agressão a Lauro Jardim |
| **1915** | `morte-sicario-custodia` | Morte de Mourão sob custódia da PF (`ev-contested`) |
| **1916** | `prisao-henrique-vorcaro` | 6ª fase: prisão de Henrique Vorcaro |
| **1917** | `hc-henrique-felipe-vorcaro` | 2ª Turma mantém prisões 3×1; cruza [T-215](/posts/2026-06-16-2-turma-do-stf-mantem-prisao-de-pai-e-primo-de-daniel-vorcaro-por-31-gilmar-mendes-diverge/) |

IDs 1914–1917 estavam livres. Sem realocação. Data do 1917 alinhada a 17/06 (fontes do resultado; sessão exata segue lacuna).

---

## Rodada 11/09/2026 ✅ — Sigilo Master / Fachin

| Faixa | Batch | Conteúdo |
|-------|-------|----------|
| **1913** | `1905-sigilo-master-fachin` | Mendonça levanta sigilo da PET 15.556 e 14 conexos a pedido de Fachin (véspera da sessão de 15/09) |

ID 1913 estava livre. Sem realocação. Dark Horse / Ciro Nogueira / Jaques Wagner permanece `ev-contested` (1 de 8 fontes).

---

## Rodada 10/09/2026 (c) ✅ — T-267 minérios / terras raras

Estudo temático do extrato `_data/minerios-terras-raras.json` (**80 IDs**). Hero do X Article `118 DIAS`. Próximo temático: **T-268**.

| ID | Post |
|----|------|
| **T-267** | `_posts/estudos/2026-09-10-minerios-terras-raras-dois-mercados.md` |

---

## Rodada 10/09/2026 (b) ✅ — Fachin / Temer / Projeto Topázio

| Faixa | Batch | Conteúdo |
|-------|-------|----------|
| **1910** | `fachin-pf-temer-topazio` | Fachin suspende Mendonça/Dino sobre a PF e tira Moraes do INQ 4.781 |
| **1911** | mesmo lote | Temer pede «serenidade» após aconselhar Moraes em privado (URLs Metrópoles/247 inseridas no merge) |
| **1912** | mesmo lote | Extração forense Gmais confirma «Projeto Topázio» (elo Nikolas/Vorcaro) |

IDs 1910–1912 estavam livres. Sem realocação.

---

## Rodada 10/09/2026 ✅ — Crise Moraes / Mendonça / INQ 4781

| Faixa | Batch | Conteúdo |
|-------|-------|----------|
| **1905–1908** | `crise-moraes-mendonca-inq4781` | Sigilo do relatório Master; Moraes encaminha Fachin via 4.781; PF aponta risco de nulidade; relatório de inteligência prévio (`ev-alleged`) |
| **1909** | mesmo lote | Nikolas pede prisão de Moraes e os áudios com Vorcaro (P04b) |

IDs pediam 1905–1909 e estavam livres. Sem realocação.

---

## Rodada 01/09/2026 ✅ — Fila com colisão 1889

Dois batches pediam **1889+**. Realocados antes do merge.

| Faixa | Batch | Conteúdo |
|-------|-------|----------|
| **1889–1897** | Radiolão / Machado | Denúncia de inserções, exoneração, PAD, CNJ, plano de mídia 2026 |
| **1898–1904** | INQ 4781 cronologia | Receita 133 contribuintes → ADC 43/44/54 → validação do inquérito → Toffoli/Moro → Reino Unido → bloqueio do X |
| **T-263** | Auditoria MCD-05/2024 | Mapa das Conexões (P04b/P09/P10) |
| **T-264–T-266** | Editoriais do lote INQ | Transparência Internacional/Dallagnol; Estadão «Sete anos de exceção»; Talhari / legítima defesa institucional |

`lawfare-batch-inq4781-cronologia-1889-1898.json` **não** manteve 1889–1898.

---

## Rodada 20/08/2026 (c) ✅ — Vaza Toga 5 + 2 + 3 (IDs atrasados)

A fila reapresentou 4 batches com numeração antiga. **VT4 era duplicata** de 1869–1873 — não mergeado. VT5/VT2/VT3 realocados a partir de **1874**.

| Faixa | Batch | Conteúdo |
|-------|-------|----------|
| **1874–1876** | VT5 (era 1865–1867) | 2.119 CPFs; PET 11228 Dino; sigilo Exército |
| **1877–1882** | VT2 (era 1873–1878) | Certidões GestBio / Dia da Mulher |
| **1883–1888** | VT3 (era 1879–1884) | Fraude exposta (Constantino/Fiuza, Gettr, Zambelli, Palver) |
| — | VT4 (1868–1872) | **Skip** — já publicado como **1869–1873** |

---

## Pendências abertas

| Item | Prioridade |
|------|------------|
| **PGR × ministros (2179)**: manifestação após o novo prazo de 15 dias aberto em 17/12; a imprensa espera resposta só depois de fev/2027 | Alta |
| **Lei da Dosimetria (2178)**: acórdão, lista oficial de votos e primeiros pedidos de recálculo | Alta |
| **Flávio (2042)**: acompanhar preventiva por descumprimento / extradição / apuração da PF sobre o voo | Alta |
| **Fila de resgate**: 245 fichas G1/G2 sem fonte própria (`python tools/count_dimensions.py --fila 245`) | Alta |
| **Dossiê**: 868, 985 e 614 (ver rodada 29/11 b) | Média |
| **Possíveis duplicatas**: 898 × 1077 (Sisamnes) e 1152 × 1156 (Marco Civil; a 1152 segue sem descrição) | Média |
| **Tipificação**: 1843 e 1846 (anteriores às regras atuais) e 2179 (P02 herdado da 2045) | Média |
| **Auditoria Candeia**: níveis de evidência, subpadrões P03-A/P03-B/P12-B, 13 divergências de tags, 37 conflitos de slug | Média |
| **PR #63** (regra de compilação): aberto; disputa a versão 2.9 da METHODOLOGY com a auditoria Candeia | Média |
| **INQ 4.781 (2039)**: levantamento do sigilo sem prazo; checar a cada rodada | Média |
| **Vorcaro (2044)**: decisão sobre domiciliar/soltura; reportagem de 15/12 diz que Fachin devolveu o caso a Mendonça | Média |
| Stubs **725** e **728** vs registro definitivo 1869–1873: decidir patch ou arquivar (729 reescrita na auditoria) | Média |
| **1907** / **1908** `ev-alleged`: rechecados em 29/11, só corroboração parcial | Média |
| **Performance**: fontes, imagens e cache; plano em `_data/todo/plano-paginacao-performance.md` | Baixa |
| `todo-usaid-files-brasil.md`: marcar as caixas do que já virou 2071–2073, 2114 e 2115 | Baixa |
| Diplomação de Lula (TSE, dez/2026): data não localizada em 29/11 | Baixa |
| Staging: HTML e MD em `_data/todo/_staging/`, decidir destino | Baixa |

**Concluídas desde 29/11:** prazo da PGR (2045 → 2179) e julgamento da Dosimetria (2049 → 2178) · HTML dos posts 1943–1973, T-271 e T-272 · P13 e P04b na METHODOLOGY · `/tags/p10/` no ar.

---

## Comandos

```bash
python scripts/reassign_todo_batch_ids.py   # antes de sync, se batch conflitar
python scripts/sync_todo_current.py
python tools/sync_corpus_ids.py
pwsh -File tools/validate-ids.ps1
bundle exec jekyll build
```

---

## Referências

- Corpus: `_data/lawfare.json` (**2.040** entradas · main até **2179**)
- Unified: `_data/lawfare-unified-corpus.json`
- Sidecar dragão: `_data/dragao-onca.json` (213 · **1763/1764** = CEEE-T / JMEV intactos)
