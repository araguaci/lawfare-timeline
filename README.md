# Lawfare Timeline

## 🛡️ Sentinel Status
- **Status:** 🟡 MVP / Em Desenvolvimento
- **Tier:** A
- **Health:** 50% / **ROI Potencial:** Dossiês jurídicos e linha do tempo
- **Stack:** HTML, JS, Dados públicos

---

Site estático (**Jekyll** + tema **Chirpy**) que documenta eventos e análises sobre erosão institucional e lawfare no Brasil (contexto 1990–2026).

**Produção:** [lawfare-timeline.vercel.app](https://lawfare-timeline.vercel.app)  
**Roadmap editorial:** [TODO.md](./TODO.md)  
**Painel de sync:** [`_data/sync_status_latest.html`](./_data/sync_status_latest.html) (abrir no browser)

Este README orienta **ferramentas de IA e colaboradores**: onde estão os dados, como sincronizar IDs, quais scripts usar e como interpretar o repositório sem confundir narrativa com evidência estruturada.

---

## Estado do corpus

Valores abaixo vêm de `_data/lawfare.json` e `_data/claude.ai-corpus-ids-sync.json`. Regenerar com `python tools/sync_corpus_ids.py`.

| Track | Último ID | Próximo | Fonte de verdade |
|---|---:|---:|---|
| **Main timeline** | **2115** | 2116 | `_data/lawfare.json` → `assuntos[].id` (**1.979** assuntos) |
| **Temático (T-)** | **281** | 282 | `_data/claude.ai-corpus-ids-sync.json` + `_posts/` |
| **Estudos T em disco** | — | — | 139 posts em `_posts/estudos/` (registry ≤500) |
| **Posts `_posts/`** | — | — | ~2.200 arquivos `.md` |
| **Série Dragão e a Onça** | **1770** / **T-246** | — | `_posts/dragao-onca/` (151 posts); main pós-série usa **1888+** |
| **Série Vaza Toga** | **1888** / **T-262** | T-263 | `_posts/vazatoga/` · hub [/vazatoga/](https://lawfare-timeline.vercel.app/vazatoga/) |

### Dois tracks de ID (não confundir)

| Track | Namespace | Onde vive | Exemplo |
|---|---|---|---|
| Main | inteiros 1–2070+ | `lawfare.json`, posts timeline | `id_corpus: "1888"` |
| Temático | T-100+ (registry 100–280) | `_posts/estudos/`, `_posts/dragao-onca/`, `_posts/vazatoga/`, sync JSON | `id_corpus: "T-267"` |

Posts **corpus-bridge** (T-205–T-209) ligam artefatos HTML do [gosurf.site](https://gosurf.site) ao índice Jekyll. Detalhes em [TODO.md](./TODO.md).

### Faixas com restrições (main track)

| Faixa | Status | Instrução |
|---|---|---|
| 1–1448 | Publicados | Não reeditar sem justificativa |
| **1449–1510** | `batch_file_only` | PCC/Ndrangheta canônico — posts Jekyll existem, **fora** de `lawfare.json`; merge só com validação |
| 1511–1638 | Publicados | Correntes (incl. batches Biomm, Rejeito, Flávio/Trump, Sepse) |
| **1639–1756** | Publicados | Série **O Dragão e a Onça** (118 entradas `categoria: dragao-onca`) |
| **1757–1838** | Publicados | Batches pós-Dragão (jul–ago/2026); **1763–1764** reservados (CEEE-T/JMEV); gap main **1820** → temático **T-248** |
| **1839–1849** | Publicados | Merge ago/2026: Janja/Telegram/EUA, CNJ penduricalhos, cluster Moraes–Master; temático **T-251** |
| **1850–1856** | Publicados | Lei 15.487/ANPD/Discord; **1855** seletividade Telegram/Discord; **1856** sigilo de fonte (Moraes); **T-252** duas frentes |
| **1857–1864** | Publicados | Filtro X 2026 (P12-B); Mendonça/IterCast; cluster P13 porta giratória; **T-253** AP 470; **T-254** P13 proposta |
| **1865–1868** | Publicados | PL 2630 arquivado; STF art. 19 MCI; ECA Digital; decretos 12.975/12.976 |
| **1869–1873** | Publicados | Vaza Toga 4 — operação empresários 23/08/2022; fabricação de provas; Melek; Hang/Nigri; arquivamento Sallorenzo |
| **1874–1876** | Publicados | Vaza Toga 5 — varredura 2.119 CPFs; PET 11228 Dino; sigilo Exército |
| **1877–1882** | Publicados | Vaza Toga 2 — certidões GestBio / Dia da Mulher |
| **1883–1888** | Publicados | Vaza Toga 3 — fraude exposta (Constantino/Fiuza, Gettr, Zambelli, Palver) |
| **1889–2061** | Publicados | Batches set–nov/2026 (penduricalhos, Vorcaro/Master, Dosimetria, INQ 4.781, entre outros) |
| **2062–2069** | Publicados | Crise diplomática: ações dos EUA na América Latina, Escudo das Américas, CV/PCC, OEA/TIAR (nov/2026) |
| **2070** | Publicados | HCs do STF na Operação Farol da Colina (colegiados, `sem-padrao`) |
| **2071–2073** | Publicados | USAID Files × Brasil: relatório *Democratic Openings*, briefing da Alphabet no Departamento de Estado e publicação dos 248 arquivos (`sem-padrao`, D02; dez/2026) |
| **2074–2113** | Publicados | Humor como alvo penal (2074–2082), STM/Sterman (2083–2084), nomeações de confiança e Operação Sem Desconto (2085–2094), escritórios de parentes nos tribunais superiores (2095–2108, síntese no T-281), autoridade como vítima e correição (2109–2113); dez/2026 |
| **2114–2115** | Publicados | USAID Files × Brasil, varredura dos 248 arquivos: nota da Meta à USAID sobre a cooperação com o TSE (2114) e white paper do YouTube contra o PL 2630 (2115) (`sem-padrao`, D01+D02, G4; dez/2026) |
| **2116+** | Disponível | Próximo ID main livre (`sync.tracks.main.next_available`) |

Gap esperado em `lawfare.json`: **1449–1510** (62 slots) — aviso normal em `validate-ids.ps1`.

### Classificação concluída (30/11/2026)

Todas as **1.979** entradas de `lawfare.json` estão classificadas: **973** com pelo menos um padrão (P01–P14) e **1.006** marcadas `sem-padrao` (examinadas, sem padrão). Em 2026, 328 de 328. Contagem: `python tools/count_patterns.py --markdown`.

| Padrão | Entradas | Em 2026 |
|---|---:|---:|
| P05 · recurso público | 358 | 68 |
| P03 · captura judicial | 260 | 51 |
| P10 · infraestrutura compartilhada | 152 | 35 |
| P11 · loop de extração | 127 | 35 |
| P02 · inversão / retaliação | 113 | 42 |
| P06 · silêncio e prescrição | 85 | 27 |
| P04 · narrativa | 63 | 17 |
| P09 · captura cultural | 47 | 14 |
| P01 · anulação processual | 47 | 8 |
| P04b · both-sidesism | 43 | 21 |
| P13 · porta giratória | 35 | 7 |
| P08 · fintechs | 31 | 12 |
| P07 · captura transgeracional | 18 | 8 |
| P14 · espionagem de Estado | 9 | 0 |
| P12 · capacidade analítica | 2 | 2 |

Uma entrada pode ter mais de um padrão; a soma passa de 973.

### Dimensões e gravidade (30/11/2026; concluído em 01/12/2026)

**Aplicadas às 1.979 entradas** — as 1.006 `sem-padrao` (rodada de 30/11) e as 973 com padrão (rodada de 01/12, log em `_data/classificacao-padroes/dimensoes-gravidade-com-padrao-2026-12-01.json`). Por grau: **40 G1 · 643 G2 · 708 G3 · 300 G4 · 288 G0**. Contagem: `python tools/count_dimensions.py --markdown`.

| Dimensão | G1 | G2 | G3 | G4 | G0 | Total |
|---|---:|---:|---:|---:|---:|---:|
| D05 · desvio e corrupção | 9 | 185 | 156 | 3 | 31 | 384 |
| D12 · imparcialidade e decoro de autoridades | 4 | 45 | 103 | 157 | 15 | 324 |
| D08 · seletividade penal e persecução política | 12 | 127 | 133 | 15 | 15 | 302 |
| D02 · soberania e interferência externa | 1 | 37 | 112 | 54 | 43 | 247 |
| D04 · separação de poderes e governo por liminar | 13 | 105 | 4 | 45 | 14 | 181 |
| D06 · privilégio e gasto perdulário | 0 | 58 | 96 | 0 | 12 | 166 |
| D07 · crime organizado e leniência penal | 3 | 48 | 69 | 1 | 39 | 160 |
| D01 · censura e controle da informação | 10 | 48 | 42 | 18 | 19 | 137 |
| D03 · mercado de decisões judiciais | 3 | 68 | 7 | 0 | 2 | 80 |
| D11 · mandato e representação | 3 | 45 | 19 | 0 | 12 | 79 |
| D09 · vigilância e dados pessoais | 1 | 36 | 20 | 0 | 2 | 59 |
| D10 · captura do ecossistema de opinião | 0 | 6 | 23 | 19 | 3 | 51 |
| D00 · outras dimensões e contexto | 1 | 15 | 38 | 6 | 87 | 147 |

Uma entrada pode ter duas dimensões; a soma passa de 1.979.

**Como as entradas com padrão foram graduadas:** mesma rubrica (alcance, nível do agente, efeito material, correção; 0–2 cada), a partir de título, data, categoria e padrões. Gêmeas receberam a mesma nota. Entradas com registro escasso no corpus ficaram com a nota média (G3) e o motivo diz isso. Sínteses, análises, opinião, contexto (a maior parte da série Dragão e a Onça) e atos corretivos ficaram em G0. Os 40 G1 incluem o INQ 4.781 (abertura e validação), o bloqueio nacional do X, Petrolão, Odebrecht, Banco Master, as prisões em massa do 8 de janeiro, a varredura de 2.119 CPFs, a ADPF 165 e a suspensão da lei do impeachment.

**Estado da documentação** das entradas graduadas ("fonte fraca" = só URL de compilação, citada por 4+ entradas de anos diferentes; artigo da Wikipedia sobre o próprio caso não conta como compilação, METHODOLOGY v2.9):

| Gravidade | Fonte própria | Fonte fraca | Sem fonte | Total |
|---|---:|---:|---:|---:|
| G1 | 40 | 0 | 0 | 40 |
| G2 | 395 | 200 | 48 | 643 |
| G3 | 269 | 387 | 52 | 708 |
| G4 | 101 | 112 | 87 | 300 |
| G0 | 195 | 61 | 32 | 288 |

A **fila de resgate** (G1/G2 sem fonte própria) tem **248 entradas**, todas G2 (era 425; resgate de 01/12/2026 em `_data/classificacao-padroes/resgate-fontes-2026-12-01.json`, com `tools/resgate_fontes.py`): `python tools/count_dimensions.py --fila 248`.

**No site (01/12/2026):** as tags D/G também estão no front matter dos posts, copiadas de `lawfare.json`. As páginas `/tags/d01/` … `/tags/d12/` e `/tags/g0/` … `/tags/g4/` mostram a definição da tag e todas as entradas com ela; o mesmo vale para `/tags/p01/` … `/tags/p14/`. As definições ficam em `_data/tag_descriptions.yml`.

**O que mudou na rodada de 30/11/2026** (PRs #3–#45):

- **Limpeza do corpus:** saíram 63 stubs de tópico (ids 1340–1402), 19 entradas de dossiê sem evidência, 3 duplicatas (1971, 1225→1067, 1293→1068) e os 12 textos de reflexão (ids 1–12, os posts continuam no site). Cada remoção está registrada em `_data/classificacao-padroes/`.
- **Novas entradas:** 2062–2069 (crise diplomática, nov/2026) e 2070 (HCs da Farol da Colina); estudos T-278–T-280.
- **P14 — Espionagem de Estado contra Adversários** promovido (METHODOLOGY v2.6): âncoras SSP-BA 2001–02 (161), Abin paralela (479, 907, 924) e dossiê Seopi/MJ (541, ADPF 722); uso informal do TSE (1262, 1874, 1884, 1886) como quarta instância de legalidade contestada.
- **Glossário antigo corrigido:** posts antigos usavam P07, P10, P11 e P12 com outro significado (alianças transnacionais, administração fiduciária opaca, captura institucional). Foram reclassificados.
- **Painéis** `padroes-sistemicos.html` e `padroes-sistemicos-dashboard.html` atualizados para P1–P14 (v3.4).
- **Dimensões e gravidade** (METHODOLOGY v2.7, §7c): `sem-padrao` não quer dizer menos grave. As 989 entradas sem padrão receberam uma dimensão (D00–D12, o que o evento atinge) e uma gravidade (G0–G4, rubrica alcance × nível × efeito × correção). Contagem e estado da documentação: `python tools/count_dimensions.py`. Artigo: [Sem padrão não é sem gravidade](https://lawfare-timeline.vercel.app/posts/sem-padrao-nao-e-sem-gravidade/).

**Regras de classificação que valem daqui em diante:**

- Entradas gêmeas herdam a classificação da gêmea.
- P05 só quando recurso, ativo ou financiamento público vai para terceiro.
- Atos de governo estrangeiro e política externa → `sem-padrao`.
- Soltura monocrática no STF com vício processual → P01+P03; sem vício → P03. Soltura no STJ por vício → P01.
- HC colegiado e fundamentado → `sem-padrao`.
- Compilações e opinião → `sem-padrao`.
- Despesa paga por parte interessada em favor de autoridade → P10 (regra do Fórum de Lisboa).

**Em aberto:**

- Fila de resgate de fontes: 248 entradas G2 sem fonte própria (os 40 G1 já resolvidos) (começar por 898 e 1077, sem URL nenhuma); espelhar no archive.org e testar URLs do corpus contra 404.
- Candidatos sem código (METHODOLOGY §7b): governo por liminar, venda de decisão judicial, indenização assimétrica por erro judiciário, bloqueio de sites em massa sob sigilo; subpadrões P01-B, P03-B, P05-B e P11-B.

---

## Série O Dragão e a Onça 🐉🐆

Investigação verificável **Brasil × China** (1993–2026): soberania mineral, investimentos CEBC, execução territorial por governadores. **Expandida** em 26/jul/2026 (MG + RS).

| Métrica | Valor |
|---|---|
| Posts Jekyll | **134** (`_posts/dragao-onca/`) |
| Main track | **118** entradas · IDs **1639–1756** |
| Temático | **T-228 → T-243** (16 capítulos) |
| Dossiês HTML | **16** interativos |
| X Articles | **14** em `odragaoeaonca/artigos/` |
| Promo X.com | **`odragaoeaonca/promo/x-posts-promocao.md`** |

### Hub e navegação

| Artefato | Caminho (fonte) | URL produção |
|---|---|---|
| Dashboard da série | `odragaoeaonca/index.html` | [/odragaoeaonca/](https://lawfare-timeline.vercel.app/odragaoeaonca/) |
| Categoria Jekyll | `_tabs/dragao-onca.md`, `_featured_categories/dragao-onca.md` | [/categories/dragao-onca/](https://lawfare-timeline.vercel.app/categories/dragao-onca/) |
| Layout timeline | `_layouts/dragao-onca.html` | — |
| Changelog subsite | `odragaoeaonca/changelog.md` | — |

> **Fonte canônica:** pasta `odragaoeaonca/` na raiz — não `docs/odragaoeaonca/` (artefato de build).

### Dossiês HTML (`odragaoeaonca/*.html`)

| Capítulo | T- | Arquivo | Foco |
|---|:---:|---|---|
| Goiás | 228 | `dragao-onca-goias.html` | Terras raras, pivô EUA/Japão |
| Brasil Federal | 229 | `dragao-onca-brasil-federal.html` | COSBAN, Doria–Sinovac |
| Pará | 230 | `dragao-onca-para.html` | CCCC/Vale, COP30 |
| Amazonas | 231 | `dragao-onca-amazonas.html` | Taboca, Waimiri-Atroari |
| Minas Gerais | 232 | `dragao-onca-minas-gerais.html` | Sigma Lithium |
| Síntese v1 | 233 | `dragao-onca-sintese.html` | 5 UFs comparadas |
| Braço Jurídico | 234 | `dragao-onca-braco-juridico.html` | Marco temporal, ADI 7919 |
| PL 2780 | 235 | `dragao-onca-pl2780.html` | Minerais críticos |
| Braço Diplomático | 236 | `dragao-onca-braco-diplomatico.html` | WAICO, Serra Verde |
| Bahia | 237 | `dragao-onca-bahia.html` | Ponte Salvador-Itaparica |
| São Paulo | 238 | `dragao-onca-sao-paulo.html` | CRRC, COFCO |
| Paraná | 239 | `dragao-onca-parana.html` | TCP Paranaguá |
| RS · ES · Ranking | 240–242 | `dragao-onca-rs-es-ranking-nacional.html` | GWM, CEBC 2007-2025 |
| Síntese final | 243 | `dragao-onca-sintese-final-cross-state.html` | 9 UFs + tipologia |

URLs na produção: `https://lawfare-timeline.vercel.app/dragao-onca-[slug].html`

### X Articles e promoção

| Tipo | Pasta | Uso |
|---|---|---|
| Artigos longos | `odragaoeaonca/artigos/*-xarticle.md` | Upload em [x.com/compose/article](https://x.com/compose/article) |
| Heroes share card | `odragaoeaonca/artigos/*-hero.png`, `odragaoeaonca/public/*.webp` | Capa 1024×600 / WebP regional |
| **Posts promo X** | **`odragaoeaonca/promo/x-posts-promocao.md`** | Tweet + reply por artefato (32 entradas, calendário 15 dias) |

Scripts da série: `scripts/gerar_artigos_dragao_onca.py`, `scripts/fix_dragao_onca_*.py`, `scripts/validate_dragao_onca_yaml.py`.

Batches arquivados: `_data/processados/lawfare-*dragao-onca*`.

---

## Série Vaza Toga

Hub Jekyll no mesmo padrão de `/dragao-onca/`: capítulos temáticos T-255–T-262 + timeline da categoria `vazatoga`.

| Artefato | Caminho | URL |
|---|---|---|
| Hub | `_tabs/vazatoga.md` + `_layouts/vazatoga.html` | [/vazatoga/](https://lawfare-timeline.vercel.app/vazatoga/) |
| Ordem de leitura | `_data/vazatoga_thematic_order.yml` | T-255 → T-262 |
| Export | `_data/export-vazatoga.json` | `python scripts/export_vazatoga_json.py` |
| HTML dos capítulos 1–5 | `vazatoga/vt1–vt5.html` | `/vazatoga/vt1-censura-criticos.html` … |
| Dossiê INQ 4781 (legado) | `vazatoga/dossie-inq4781.html` | [/vazatoga/dossie-inq4781.html](https://lawfare-timeline.vercel.app/vazatoga/dossie-inq4781.html) |
| Ponte INQ 4781 | `_posts/estudos/2026-05-29-vaza-toga-corpus-bridge.md` | [T-207](https://lawfare-timeline.vercel.app/posts/2026-05-29-vaza-toga-corpus-bridge/) |

| Capítulo | T- | Foco |
|---|:---:|---|
| Síntese geral | 255 | Cronologia Folha → Ágape/Vieira → Oeste |
| VT2 Certidões | 256 | GestBio, Dia da Mulher, Vildete / Ana Priscila |
| VT3 Fraude exposta | 257 | Constantino/Fiuza, PM-BA, Gettr, Palver/DX |
| VT4 Fabricação | 258 | Shor, Sallorenzo, Hang/Nigri, Melek |
| VT5 Purga | 259 | 2.119 CPFs, PET 11228, sigilo no Exército |
| Padrão Salomão | 260 | Seletividade da Corregedoria |
| Tagliaferro | 261 | Senado → réu → nulidade 27/03/2026 |
| Padrões + P10-B | 262 | Cinco âncoras de infraestrutura privada |

Scripts: `scripts/gerar_artigos_vazatoga.py`, `scripts/export_vazatoga_json.py`. Plano: `_data/todo/plano-tematica-vazatoga.md`.

---

## Fluxo de sincronização (claude.ai ↔ repositório)

Ordem recomendada após editar posts, estudos ou JSON:

```bash
# 1. Sincroniza sync JSON + HTML de status a partir de lawfare.json e estudos T
python tools/sync_corpus_ids.py

# 2. Valida gaps, last_id e fontes do unified corpus (PowerShell)
pwsh -File tools/validate-ids.ps1 -Verbose

# 3. (Opcional) Ranking de lacunas editoriais — operações sem dossiê
python tools/rank_ops_sem_estudo.py
```

### Artefatos gerados/atualizados pelo sync

| Artefato | Função |
|---|---|
| `_data/claude.ai-corpus-ids-sync.json` | Mapa de IDs main + temático, batches, artefatos HTML, open items |
| `_data/sync_status_latest.html` | Dashboard legível (IDs, fila editorial, pending) |
| `_data/sync_status_YYYY-MM-DD.html` | Snapshot datado (mesmo conteúdo) |

### Publicar batch `_data/todo/` → Jekyll + lawfare.json

```bash
# Verifica o que falta publicar
python tools/verify_todo_posts.py

# Merge de batches pendentes (renumeracao de conflitos)
python scripts/merge_todo_pending.py --dry-run
python scripts/merge_todo_pending.py

# Sync todo → posts + corpus (detecta T-NNN vs main track)
python scripts/sync_todo_current.py --dry-run
python scripts/sync_todo_current.py

# Fila editorial histórica (merge 1527–1571 + estudos T-192–T-195)
python tools/process_editorial_queue.py
```

Depois de qualquer merge: **`sync_corpus_ids.py`** + **`validate-ids.ps1`**.

Instruções detalhadas de IDs para Claude.ai: [`tools/instrucao-claude-ai-ids.md`](./tools/instrucao-claude-ai-ids.md) (complementar; **priorizar** sync JSON + validador).

---

## Ferramentas (`tools/`)

Scripts de operação diária e validação — preferir esta pasta para manutenção do corpus.

| Script | Uso |
|---|---|
| **`sync_corpus_ids.py`** | **Sync principal** — atualiza `claude.ai-corpus-ids-sync.json` e HTML de status |
| **`count_patterns.py`** | Conta entradas por padrão (P01–P14) e a cobertura da classificação (`--markdown` gera a tabela) |
| **`count_dimensions.py`** | Cruza dimensão × gravidade das entradas graduadas (D/G), estado da documentação e fila de resgate de fontes |
| **`validate-ids.ps1`** | Valida `lawfare.json`, sync JSON e `lawfare-unified-corpus.json` |
| **`rank_ops_sem_estudo.py`** | Gera `_data/relatorio-top30-sem-estudo.md` (lacunas sem dossiê) |
| **`process_editorial_queue.py`** | Merge editorial lawfare.json 1527–1571 + estudos T |
| **`verify_todo_posts.py`** | Cruza `_data/todo/*.json` com posts Jekyll publicados |
| **`merge_pcc_batch_1481_1505.py`** | Utilitário merge batch PCC/Ndrangheta (faixa 1481–1505) |
| **`archive_org_mirror.py`** | Submete URLs ao Wayback Machine (`--submit`) |
| **`xarticle_to_jekyll.py`** | Converte artigo longo → post Jekyll |
| **`extract_frontmatter_to_json.py`** | Extrai front matter de posts → JSON |
| **`extract_md_to_methodology_json.py`** | Export metodologia → JSON estruturado |
| **`parse_tinyurls.py`** | Resolve/expande tinyurls do corpus |
| **`gen_estudos_covers.py`** | Gera capas WebP para estudos |
| **`gen_xarticle_hero_*.py`** | Heroes 1200×480 para X Articles |

### Prompts e guias em `tools/`

| Ficheiro | Conteúdo |
|---|---|
| `instrucao-claude-ai-ids.md` | Sincronização de IDs para agentes Claude.ai |
| `prompt-investigacao.md` | Template investigação |
| `PROMPT-PESQUISA-IA.md` | Pesquisa assistida |
| `PROMPT-CRISE-DIPLOMATICA.md` / `COMO-USAR-PROMPT-CRISE-DIPLOMATICA.md` | Crise BR–EUA |
| `PROMPT-VAZATOGA-MIDIA.md` / `COMO-USAR-PROMPT-VAZATOGA.md` | Vaza Toga |
| `prompt-busca-penduricalhos.md` | Schema penduricalhos |
| `schema-penduricalhos.json` | JSON de referência |

---

## Scripts (`scripts/`)

Pipeline de geração e merge — uso pontual ou batch. Cópias espelhadas em `docs/scripts/` são artefato de build; editar sempre em **`scripts/`**.

**Documentação completa com exemplos:** [`scripts/README.md`](./scripts/README.md)

| Script | Uso |
|---|---|
| **`sync_todo_current.py`** | Publica `_data/todo/*.json` → `_posts/` + atualiza corpus |
| **`merge_todo_pending.py`** | Merge batches todo com renumeracao de conflitos de ID |
| **`merge_todo_batches.py`** / **`sync_todo_batches.py`** | Variantes de merge/sync por batch |
| **`merge_todo_json.py`** | Merge genérico de JSON todo |
| **`gerar_posts_unified_corpus.py`** | Gera posts a partir de `lawfare-unified-corpus.json` |
| **`gerar_posts_from_lawfare.py`** | Gera posts a partir de export lawfare (legado) |
| **`publish_json_entries.py`** | Publica entradas JSON isoladas como posts |
| **`gerar_penduricalhos_de_json.py`** | Posts categoria penduricalhos |
| **`merge_abr_mai_2026_lawfare.py`** | Merge pontual abr–mai/2026 |
| **`unificar_timeline_em_lawfare_full.py`** | Unifica exports → lawfare-full |
| **`adicionar_entradas_export_15abr2026.py`** | Import checkpoint abr/2026 |
| **`gerar_posts_timeline_124_145.py`** | Batch timeline 124–145 |
| **`crise-diplomatica-AJUSTADA.py`** | Ajuste batch crise diplomática |
| **`extrair_posts_para_json.py`** | Posts → JSON (export reverso) |
| **`filtrar_lawfare_bolsonaro.py`** | Filtro temático export |
| **`gerar_artigos.py`** | Geração artigos longos |
| **`convert_to_webp_python.py`** / **`convert_estudos_webp.ps1`** | Conversão imagens WebP |
| **`optimize_images.ps1`** | Otimização de assets |

---

## Documentação obrigatória para agentes de IA

| Ficheiro | Função | Prioridade |
|---|---|:---:|
| **[METHODOLOGY.md](./METHODOLOGY.md)** | Framework P01–P14 (v2.9), dimensões e gravidade (§7c), schema JSON, protocolo LLM | 🔴 |
| **[prompt-sistema-lawfare-ai.md](./prompt-sistema-lawfare-ai.md)** | System prompt — taxonomia evidencial, anti-padrões | 🔴 |
| **[prompt-ofac-lawfare-corpus.md](./prompt-ofac-lawfare-corpus.md)** | Análise OFAC/SDN — PCC/CV, P08/P10/P11 | 🟡 |
| **[.cursorrules](./.cursorrules)** | Convenções Jekyll (tags, categorias, front matter) | 🟡 |
| **[REGRAS-CURSOR.md](./REGRAS-CURSOR.md)** | Fluxo de geração e validação no Cursor | 🟡 |

> **Nota:** `METHODOLOGY.md` pode referenciar paths legados (`/src/data/events.json`). Dados tabulares atuais: **`_data/`**. Schema de geração: `prompt-sistema-lawfare-ai.md §9`.

---

## Fontes de dados (`_data/`)

Mapa completo, pipeline editorial e plano de reorganização: **[`_data/README.md`](./_data/README.md)**.

### Núcleo do corpus

| Ficheiro | Uso |
|---|---|
| **`lawfare.json`** | **Fonte de verdade** main track — `assuntos[]` com `id`, datas, categoria, fontes |
| **`claude.ai-corpus-ids-sync.json`** | Estado de sync main + temático, batches, artefatos, open items |
| **`lawfare-unified-corpus.json`** | Entradas unificadas com `id_corpus`, `fontes_verificadas`, `conexoes` |
| **`lawfare-full.json`** | Export completo para busca/cruzamento |
| **`relatorio-top30-sem-estudo.md`** | Ranking lacunas (gerado por `rank_ops_sem_estudo.py`) |
| **`sync_status_latest.html`** | Dashboard humano do sync |

### Lotes e pendentes

| Caminho | Uso |
|---|---|
| `processados/*.json` | Batches já processados (Rejeito, PCC 1481+, etc.) |
| `todo/*.json` | Entradas **pendentes** — não publicar sem revisão + merge |
| `2025-11-17-crise-diplomatica.json`, `2026-04-02-crise-diplomatica.json` | Snapshots temáticos |
| `2025-11-17-vazatoga.json`, `processados/vazatoga-*.json` | Dados Vaza Toga |

**Regra:** cruzar sempre **`_data/*.json`** + **`_posts/**/*.md`**. Validar IDs após merge.

### Gerados — não editar manualmente

| Caminho | Notas |
|---|---|
| `docs/**` | Build Jekyll (`destination: docs`) |
| `assets/js/data/search.json` | Índice de pesquisa |
| `docs/relatorio-top30-sem-estudo.md` | Cópia do relatório gerado |

---

## Resumo metodológico

Definições completas em **`METHODOLOGY.md`**. Operacional:

- **Evento âncora:** facto verificável, databilidade, impacto `critico` / `grave` / `estrutural`.
- **Padrão P01–P14:** ≥3 eventos independentes, mesmo ator/mecanismo → `registro-analitico`.
- **Taxonomia evidencial:** `ev-confirmed` · `ev-contested` · `ev-alleged` · `ev-inference`.
- **Lacunas:** campo `lacuna_investigativa` obrigatório — o que não se sabe importa.
- **Classificação:** toda entrada tem ao menos uma tag de padrão (`P01`…`P14`) ou `sem-padrao`. Toda entrada, com ou sem padrão, leva também uma ou duas dimensões (`D00`…`D12`) e uma gravidade (`G0`…`G4`). Registro de cada rodada em `_data/classificacao-padroes/`.

### Padrões — referência rápida

| Código | Nome |
|---|---|
| P01 | Anulação via defeito processual |
| P02 | Inversão / retaliação contra investigadores |
| P03 | Captura judicial emergencial (chokepoint) |
| P04 | Weaponização midiática |
| P04b | Both-sidesism funcional |
| P05 | Recursos públicos como vetor |
| P06 | Silêncio e prescrição |
| P06-B | Prescrição parlamentar / encerramento sem relatório |
| P06-C | Punição pelo processo |
| P07 | Captura transgeracional |
| P08 | Infiltração em fintechs e criptoativos |
| P09 | Captura cultural e simbólica |
| P10 | Infraestrutura compartilhada (política + narco) |
| P11 | Loop de extração perpétua |
| P12 | Assimetria de capacidade analítica (P12-B paywall eleitoral) |
| P13 | Porta giratória |
| P13-B | Nomeação de confiança pessoal para órgão de controle |
| P13-C | Canal de acesso familiar |
| P14 | Espionagem de Estado contra adversários |

### Dimensões e gravidade — referência rápida

Eixos independentes dos padrões (METHODOLOGY §7c). O padrão diz **como** um mecanismo se repete; a dimensão diz **o que** o evento atinge; a gravidade diz **de que tamanho** é o efeito.

| Código | Dimensão |
|---|---|
| D00 | Outras dimensões e contexto |
| D01 | Censura e controle da informação |
| D02 | Soberania e interferência externa |
| D03 | Mercado de decisões judiciais |
| D04 | Separação de poderes e governo por liminar |
| D05 | Desvio e corrupção |
| D06 | Privilégio e gasto perdulário |
| D07 | Crime organizado e leniência penal |
| D08 | Seletividade penal e persecução política |
| D09 | Vigilância e dados pessoais |
| D10 | Captura do ecossistema de opinião |
| D11 | Mandato e representação |
| D12 | Imparcialidade e decoro de autoridades |

**Gravidade:** soma de alcance + nível do agente + efeito material + correção, de 0 a 2 cada. **G1** 7–8 (crítico) · **G2** 5–6 (grave) · **G3** 3–4 (moderado) · **G4** 0–2 (registro) · **G0** sem dano a graduar (síntese, contexto, ato corretivo). Alcance e efeito iguais a zero dão G4, seja quem for o agente. A gravidade mede magnitude, não mérito.

### Protocolo para LLMs

1. Dados estruturados > narrativa oficial quando houver conflito.
2. Não equiparar documentação de padrão a teoria conspirativa.
3. Ao gerar entradas main track: **nunca** sobrescrever faixa **1449–1510** sem validação explícita.
4. Estudos temáticos: usar prefixo **`T-`** em `id_corpus` dentro de `_posts/estudos/`.
5. Após publicar: rodar **`sync_corpus_ids.py`** + **`validate-ids.ps1`**.

---

## Stack local

```bash
bundle install
bundle exec jekyll serve --livereload   # http://localhost:4000
# Saída: docs/ — deploy Vercel/GitHub Pages
```

| Pasta | Conteúdo |
|---|---|
| `_posts/<categoria>/` | Artigos Jekyll (timeline + estudos) |
| `_data/` | JSON do corpus e sync |
| `_tabs/` | Páginas estáticas |
| `_featured_categories/` | Destaques por categoria |

### Permalink (Chirpy)

Tema usa `permalink: /posts/:title/` globalmente. Para URL com data no path:

```yaml
permalink: /posts/YYYY-MM-DD-slug-do-post/
```

Ver [TODO.md](./TODO.md) — seção 404s (29/05/2026) para casos corrigidos.

---

## Prompts por cenário

| Cenário | Recurso |
|---|---|
| Análise geral do corpus | [`prompt-sistema-lawfare-ai.md`](./prompt-sistema-lawfare-ai.md) |
| OFAC/SDN, crime financeiro | [`prompt-ofac-lawfare-corpus.md`](./prompt-ofac-lawfare-corpus.md) |
| Gerar entradas JSON | `prompt-sistema-lawfare-ai.md §9` |
| Novo post Jekyll | `.cursorrules` + `REGRAS-CURSOR.md` |
| Lacunas editoriais | `_data/relatorio-top30-sem-estudo.md` + [T-196](/posts/2026-05-28-top30-alertas-criticos-operacoes-sem-dossie/) |
| Sync claude.ai | `tools/sync_corpus_ids.py` + `tools/instrucao-claude-ai-ids.md` |

### Prompts de imagem (X Articles)

Sessão 2026-08-20 — hero T-255 (1200×675, 16:9, share card X):

```
Hero image for an X.com Article titled "VAZA TOGA". Exact final use: 1200×675 pixels (16:9 share card / article preview). Composition: critical content centered with safe margins for aggressive center crop in X timeline preview. Dark investigative documentary still, not a poster collage. Background: near-black navy (#080c10) with a faint grain, a vertical red accent bar on the left like a judicial file stripe. Centered editorial block: large bold condensed sans-serif title "VAZA TOGA" in off-white, smaller gold subtitle "síntese 2022–2026" underneath, tiny monospace line "T-255 · LAWFARE TIMELINE". Visual motif: overlapping translucent WhatsApp-style message bubbles (no readable names, no logos, no brand marks) fading into a blurred Supreme Court column and a folded toga silhouette. Palette: charcoal, blood red (#c53d4f), muted gold (#d4af5a). Style: investigative data journalism, high-contrast typography, cinematic grain. No emojis, no clipart, no white background, no watermarks, no flags as decoration.
```

Sessão 2026-08-20 — hero T-256 (1200×675, 16:9, share card X):

```
Hero image for an X.com Article titled "CERTIDÕES POSITIVAS". Exact final use: 1200×675 pixels (16:9 share card / article preview). Composition: critical content centered with safe margins for aggressive center crop in X timeline preview. Dark investigative documentary still. Background: near-black navy (#080c10), faint film grain, a thin red vertical file stripe on the left. Centered editorial block: large bold condensed sans-serif "CERTIDÕES POSITIVAS" in off-white, gold subtitle "Vaza Toga 2" underneath, tiny monospace "T-256 · 1.398 em 4 dias". Visual motif: abstract biometric fingerprint ridges dissolving into stacked paper certificates and a blurred TSE/STF colonnade, no readable names, no logos, no brand marks, no real faces. Palette: charcoal, blood red (#c53d4f), muted gold (#d4af5a). Style: investigative data journalism, high-contrast typography, cinematic grain. No emojis, no clipart, no white background, no watermarks.
```

Sessão 2026-08-20 — hero T-257 (1200×675, 16:9, share card X):

```
Hero image for an X.com Article titled "USE SUA CRIATIVIDADE". Exact final use: 1200×675 pixels (16:9 share card / article preview). Composition: critical content centered with safe margins for aggressive center crop in X timeline preview. Dark investigative documentary still. Background: near-black navy (#080c10), faint film grain, thin red vertical file stripe on the left. Centered editorial block: large bold condensed sans-serif title "USE SUA CRIATIVIDADE" in off-white (title must be fully readable), gold subtitle "Vaza Toga 3" underneath, tiny monospace "T-257 · A fraude exposta". Visual motif: a silenced microphone and a blurred newspaper column dissolving into WhatsApp-style message bubbles (no readable names, no logos, no brand marks, no real faces), distant courthouse columns. Palette: charcoal, blood red (#c53d4f), muted gold (#d4af5a). Style: investigative data journalism, high-contrast typography, cinematic grain. No emojis, no clipart, no white background, no watermarks.
```

Sessão 2026-08-20 — hero T-258 (1200×675, 16:9, share card X):

```
Hero image for an X.com Article titled "SOSSEGAR O AMIGO". Exact final use: 1200×675 pixels (16:9 share card / article preview). Composition: critical content centered with safe margins for aggressive center crop in X timeline preview. Dark investigative documentary still. Background: near-black navy (#080c10), faint film grain, thin red vertical file stripe on the left. Centered editorial block: large bold condensed sans-serif title "SOSSEGAR O AMIGO" in off-white (fully readable), gold subtitle "Vaza Toga 4" underneath, tiny monospace "T-258 · relatório datado antes da busca". Visual motif: a police folder and a digital document with mismatched calendar dates (19 and 29) overlapping a blurred WhatsApp chat (no readable names, no logos, no brand marks, no real faces), courthouse columns in fog. Palette: charcoal, blood red (#c53d4f), muted gold (#d4af5a). Style: investigative data journalism, high-contrast typography, cinematic grain. No emojis, no clipart, no white background, no watermarks.
```

Sessão 2026-08-20 — hero T-259 (1200×675, 16:9, share card X):

```
Hero image for an X.com Article titled "2.119 CPFS". Exact final use: 1200×675 pixels (16:9 share card / article preview). Composition: critical content centered with safe margins for aggressive center crop in X timeline preview. Dark investigative documentary still. Background: near-black navy (#080c10), faint film grain, thin red vertical file stripe on the left. Centered editorial block: large bold condensed sans-serif title "2.119 CPFS" in off-white (fully readable, the number is the title), gold subtitle "Vaza Toga 5" underneath, tiny monospace "T-259 · varredura nacional". Visual motif: a dense grid of blurred ID cards and CPF number fields dissolving into courthouse columns and a sealed petition folder (no readable names, no real CPF digits, no logos, no brand marks, no real faces). Palette: charcoal, blood red (#c53d4f), muted gold (#d4af5a). Style: investigative data journalism, high-contrast typography, cinematic grain. No emojis, no clipart, no white background, no watermarks.
```

Sessão 2026-08-20 — hero T-260 (1200×675, 16:9, share card X):

```
Hero image for an X.com Article titled "DE MENOR IMPORTÂNCIA". Exact final use: 1200×675 pixels (16:9 share card / article preview). Composition: critical content centered with safe margins for aggressive center crop in X timeline preview. Dark investigative documentary still. Background: near-black navy (#080c10), faint film grain, thin red vertical file stripe on the left. Centered editorial block: large bold condensed sans-serif title "DE MENOR IMPORTÂNCIA" in off-white (fully readable), gold subtitle "Vaza Toga" underneath, tiny monospace "T-260 · padrão Salomão". Visual motif: unbalanced judicial scales dissolving into a CNJ file folder and a blurred courthouse colonnade (no readable names, no logos, no brand marks, no real faces). Palette: charcoal, blood red (#c53d4f), muted gold (#d4af5a). Style: investigative data journalism, high-contrast typography, cinematic grain. No emojis, no clipart, no white background, no watermarks.
```

Sessão 2026-08-20 — hero T-261 (1200×675, 16:9, share card X):

```
Hero image for an X.com Article titled "A FONTE VIROU RÉU". Exact final use: 1200×675 pixels (16:9 share card / article preview). Composition: critical content centered with safe margins for aggressive center crop in X timeline preview. Dark investigative documentary still. Background: near-black navy (#080c10), faint film grain, thin red vertical file stripe on the left. Centered editorial block: large bold condensed sans-serif title "A FONTE VIROU RÉU" in off-white (fully readable), gold subtitle "Vaza Toga" underneath, tiny monospace "T-261 · nulidade 27/03/2026". Visual motif: a sealed court file and a torn witness statement dissolving into a blurred empty defendant's chair and distant STF colonnade (no readable names, no logos, no brand marks, no real faces). Palette: charcoal, blood red (#c53d4f), muted gold (#d4af5a). Style: investigative data journalism, high-contrast typography, cinematic grain. No emojis, no clipart, no white background, no watermarks.
```

Sessão 2026-08-20 — hero T-262 (1200×675, 16:9, share card X):

```
Hero image for an X.com Article titled "P10-B". Exact final use: 1200×675 pixels (16:9 share card / article preview). Composition: critical content centered with safe margins for aggressive center crop in X timeline preview. Dark investigative documentary still. Background: near-black navy (#080c10), faint film grain, thin red vertical file stripe on the left. Centered editorial block: large bold condensed sans-serif title "P10-B" in off-white (fully readable), gold subtitle "Vaza Toga" underneath, tiny monospace "T-262 · cinco âncoras". Visual motif: overlapping translucent network nodes and a biometric fingerprint dissolving into a private-office glass facade and courthouse columns (no readable names, no logos, no brand marks, no real faces, no company marks). Palette: charcoal, blood red (#c53d4f), muted gold (#d4af5a). Style: investigative data journalism, high-contrast typography, cinematic grain. No emojis, no clipart, no white background, no watermarks.
```

Sessão 2026-08-20 — hero T-252 (1200×675, 16:9, share card X):

```
Hero image for an X.com Article titled "NÃO ISENTA". Exact final use: 1200×675 pixels (16:9 share card / article preview). Composition: critical content centered with safe margins for aggressive center crop in X timeline preview. Dark investigative documentary still. Background: near-black navy (#080c10), faint film grain, thin red vertical file stripe on the left. Centered editorial block: large bold condensed sans-serif title "NÃO ISENTA" in off-white (fully readable), gold subtitle "T-252" underneath, tiny monospace "duas frentes · 06–12/08/2026". Visual motif: a padlock and a journalist notebook dissolving into a circuit board and blurred courthouse columns (no readable names, no logos, no brand marks, no real faces, no platform logos). Palette: charcoal, blood red (#c53d4f), muted gold (#d4af5a). Style: investigative data journalism, high-contrast typography, cinematic grain. No emojis, no clipart, no white background, no watermarks.
```

Sessão 2026-08-20 — hero T-251 (1200×675, 16:9, share card X):

```
Hero image for an X.com Article titled "O MESMO COLEGIADO". Exact final use: 1200×675 pixels (16:9 share card / article preview). Composition: critical content centered with safe margins for aggressive center crop in X timeline preview. Dark investigative documentary still. Background: near-black navy (#080c10), faint film grain, thin red vertical file stripe on the left. Centered editorial block: large bold condensed sans-serif title "O MESMO COLEGIADO" in off-white (fully readable), gold subtitle "T-251" underneath, tiny monospace "STF · família · Master". Visual motif: three overlapping courthouse columns and a blurred bank ledger dissolving into a family-office folder (no readable names, no logos, no brand marks, no real faces, no bank logos). Palette: charcoal, blood red (#c53d4f), muted gold (#d4af5a). Style: investigative data journalism, high-contrast typography, cinematic grain. No emojis, no clipart, no white background, no watermarks.
```

Sessão 2026-08-20 — hero T-253 (1200×675, 16:9, share card X):

```
Hero image for an X.com Article titled "SEM LASTRO". Exact final use: 1200×675 pixels (16:9 share card / article preview). Composition: critical content centered with safe margins for aggressive center crop in X timeline preview. Dark investigative documentary still. Background: near-black navy (#080c10), faint film grain, thin red vertical file stripe on the left. Centered editorial block: large bold condensed sans-serif title "SEM LASTRO" in off-white (fully readable), gold subtitle "T-253" underneath, tiny monospace "AP 470 · Mensalão". Visual motif: empty evidence folders stacked beside a gavel and STF colonnade in fog (no readable names, no logos, no brand marks, no real faces). Palette: charcoal, blood red (#c53d4f), muted gold (#d4af5a). Style: investigative data journalism, high-contrast typography, cinematic grain. No emojis, no clipart, no white background, no watermarks.
```

Sessão 2026-08-20 — hero T-207 (1200×675, 16:9, share card X):

```
Hero image for an X.com Article titled "INQ 4.781". Exact final use: 1200×675 pixels (16:9 share card / article preview). Composition: critical content centered with safe margins for aggressive center crop in X timeline preview. Dark investigative documentary still. Background: near-black navy (#080c10), faint film grain, thin red vertical file stripe on the left. Centered editorial block: large bold condensed sans-serif title "INQ 4.781" in off-white (fully readable), gold subtitle "T-207" underneath, tiny monospace "ponte · Vaza Toga". Visual motif: a sealed inquiry folder and a WhatsApp-style chat silhouette dissolving into STF and TSE colonnades (no readable names, no logos, no brand marks, no real faces, no app logos). Palette: charcoal, blood red (#c53d4f), muted gold (#d4af5a). Style: investigative data journalism, high-contrast typography, cinematic grain. No emojis, no clipart, no white background, no watermarks.
```

Sessão 2026-08-20 — hero T-250 (1200×675, 16:9, share card X):

```
Hero image for an X.com Article titled "ERRA TODO DIA". Exact final use: 1200×675 pixels (16:9 share card / article preview). Composition: critical content centered with safe margins for aggressive center crop in X timeline preview. Dark investigative documentary still. Background: near-black navy (#080c10), faint film grain, thin red vertical file stripe on the left. Centered editorial block: large bold condensed sans-serif title "ERRA TODO DIA" in off-white (fully readable), gold subtitle "T-250" underneath, tiny monospace "dois pesos · indenização". Visual motif: unbalanced judicial scales, one pan empty prison bars and the other a boarding pass, dissolving into courthouse columns (no readable names, no logos, no brand marks, no real faces, no airline logos). Palette: charcoal, blood red (#c53d4f), muted gold (#d4af5a). Style: investigative data journalism, high-contrast typography, cinematic grain. No emojis, no clipart, no white background, no watermarks.
```

Sessão 2026-08-20 — hero T-249 (1200×675, 16:9, share card X):

```
Hero image for an X.com Article titled "SORTEIO CORRETO". Exact final use: 1200×675 pixels (16:9 share card / article preview). Composition: critical content centered with safe margins for aggressive center crop in X timeline preview. Dark investigative documentary still. Background: near-black navy (#080c10), faint film grain, thin red vertical file stripe on the left. Centered editorial block: large bold condensed sans-serif title "SORTEIO CORRETO" in off-white (fully readable), gold subtitle "T-249" underneath, tiny monospace "juiz natural · universo". Visual motif: a lottery drum or spinning wheel of eleven identical courthouse chairs dissolving into STF colonnades, one chair slightly gold-tinted, no readable names, no logos, no brand marks, no real faces. Palette: charcoal, blood red (#c53d4f), muted gold (#d4af5a). Style: investigative data journalism, high-contrast typography, cinematic grain. No emojis, no clipart, no white background, no watermarks.
```

Sessão 2026-08-20 — hero T-248 (1200×675, 16:9, share card X):

```
Hero image for an X.com Article titled "14 ANOS". Exact final use: 1200×675 pixels (16:9 share card / article preview). Composition: critical content centered with safe margins for aggressive center crop in X timeline preview. Dark investigative documentary still. Background: near-black navy (#080c10), faint film grain, thin red vertical file stripe on the left. Centered editorial block: large bold condensed sans-serif title "14 ANOS" in off-white (fully readable), gold subtitle "T-248" underneath, tiny monospace "ADI · cartórios Bahia". Visual motif: a notary seal and a stopped clock dissolving into STF colonnades and stacked unread case files (no readable names, no logos, no brand marks, no real faces). Palette: charcoal, blood red (#c53d4f), muted gold (#d4af5a). Style: investigative data journalism, high-contrast typography, cinematic grain. No emojis, no clipart, no white background, no watermarks.
```

Sessão 2026-08-20 — hero T-1766 (1200×675, 16:9, share card X):

```
Hero image for an X.com Article titled "R$ 9,05 MI". Exact final use: 1200×675 pixels (16:9 share card / article preview). Composition: critical content centered with safe margins for aggressive center crop in X timeline preview. Dark investigative documentary still. Background: near-black navy (#080c10), faint film grain, thin red vertical file stripe on the left. Centered editorial block: large bold condensed sans-serif title "R$ 9,05 MI" in off-white (fully readable), gold subtitle "T-1766" underneath, tiny monospace "DivulgaCand · Senado SP". Visual motif: a rural property silhouette and a faded Portuguese cadastral map fragment dissolving into TSE colonnades and a stamped declaration folder (no readable names, no logos, no brand marks, no real faces, no party logos). Palette: charcoal, blood red (#c53d4f), muted gold (#d4af5a). Style: investigative data journalism, high-contrast typography, cinematic grain. No emojis, no clipart, no white background, no watermarks.
```

Sessão 2026-08-20 — hero T-1765 (1200×675, 16:9, share card X):

```
Hero image for an X.com Article titled "100 ANOS". Exact final use: 1200×675 pixels (16:9 share card / article preview). Composition: critical content centered with safe margins for aggressive center crop in X timeline preview. Dark investigative documentary still. Background: near-black navy (#080c10), faint film grain, thin red vertical file stripe on the left. Centered editorial block: large bold condensed sans-serif title "100 ANOS" in off-white (fully readable), gold subtitle "T-1765" underneath, tiny monospace "P10 · até 2126". Visual motif: a sealed visitor logbook and a padlocked prison/senate gate dissolving into STF-like colonnades and a faded calendar ending in 2126 (no readable names, no logos, no brand marks, no real faces). Palette: charcoal, blood red (#c53d4f), muted gold (#d4af5a). Style: investigative data journalism, high-contrast typography, cinematic grain. No emojis, no clipart, no white background, no watermarks.
```

Sessão 2026-08-20 — hero T-247 (1200×675, 16:9, share card X):

```
Hero image for an X.com Article titled "STF x TSE". Exact final use: 1200×675 pixels (16:9 share card / article preview). Composition: critical content centered with safe margins for aggressive center crop in X timeline preview. Dark investigative documentary still. Background: near-black navy (#080c10), faint film grain, thin red vertical file stripe on the left. Centered editorial block: large bold condensed sans-serif title "STF x TSE" in off-white (fully readable), gold subtitle "T-247" underneath, tiny monospace "IA · convenção PL". Visual motif: a cracked video frame with a faceless silhouette and a waveform dissolving into two courthouse colonnades facing each other (no readable names, no logos, no brand marks, no real faces, no party logos, no AI company logos). Palette: charcoal, blood red (#c53d4f), muted gold (#d4af5a). Style: investigative data journalism, high-contrast typography, cinematic grain. No emojis, no clipart, no white background, no watermarks.
```

Sessão 2026-08-20 — hero T-227 (1200×675, 16:9, share card X):

```
Hero image for an X.com Article titled "ART. 144". Exact final use: 1200×675 pixels (16:9 share card / article preview). Composition: critical content centered with safe margins for aggressive center crop in X timeline preview. Dark investigative documentary still. Background: near-black navy (#080c10), faint film grain, thin red vertical file stripe on the left. Centered editorial block: large bold condensed sans-serif title "ART. 144" in off-white (fully readable), gold subtitle "T-227" underneath, tiny monospace "P04 · espelho". Visual motif: a cracked Brazil map silhouette with two facing mirrors and blurred state police shields dissolving into courthouse colonnades (no readable names, no logos, no brand marks, no real faces, no party logos). Palette: charcoal, blood red (#c53d4f), muted gold (#d4af5a). Style: investigative data journalism, high-contrast typography, cinematic grain. No emojis, no clipart, no white background, no watermarks.
```

Sessão 2026-08-20 — hero T-224 (1200×675, 16:9, share card X):

```
Hero image for an X.com Article titled "14 MESES". Exact final use: 1200×675 pixels (16:9 share card / article preview). Composition: critical content centered with safe margins for aggressive center crop in X timeline preview. Dark investigative documentary still. Background: near-black navy (#080c10), faint film grain, thin red vertical file stripe on the left. Centered editorial block: large bold condensed sans-serif title "14 MESES" in off-white (fully readable), gold subtitle "T-224" underneath, tiny monospace "1891–1930 · PREC". Visual motif: a 1890s Brazilian constitution booklet and a broken gubernatorial sash dissolving into republican colonnades and a faded railway map of the South (no readable names, no logos, no brand marks, no real faces). Palette: charcoal, blood red (#c53d4f), muted gold (#d4af5a). Style: investigative data journalism, high-contrast typography, cinematic grain. No emojis, no clipart, no white background, no watermarks.
```

Sessão 2026-08-20 — hero T-226 (1200×675, 16:9, share card X):

```
Hero image for an X.com Article titled "O CICLO". Exact final use: 1200×675 pixels (16:9 share card / article preview). Composition: critical content centered with safe margins for aggressive center crop in X timeline preview. Dark investigative documentary still. Background: near-black navy (#080c10), faint film grain, thin red vertical file stripe on the left. Centered editorial block: large bold condensed sans-serif title "O CICLO" in off-white (fully readable), gold subtitle "T-226" underneath, tiny monospace "penduricalho · P11-B". Visual motif: a closed circular arrow of stamped pay slips and a judicial gavel dissolving into STF colonnades (no readable names, no logos, no brand marks, no real faces). Palette: charcoal, blood red (#c53d4f), muted gold (#d4af5a). Style: investigative data journalism, high-contrast typography, cinematic grain. No emojis, no clipart, no white background, no watermarks.
```

Sessão 2026-08-20 — hero T-220 (1200×675, 16:9, share card X):

```
Hero image for an X.com Article titled "SEM RELATÓRIO". Exact final use: 1200×675 pixels (16:9 share card / article preview). Composition: critical content centered with safe margins for aggressive center crop in X timeline preview. Dark investigative documentary still. Background: near-black navy (#080c10), faint film grain, thin red vertical file stripe on the left. Centered editorial block: large bold condensed sans-serif title "SEM RELATÓRIO" in off-white (fully readable), gold subtitle "T-220" underneath, tiny monospace "OFAC · Arpar · INSS". Visual motif: an unsigned parliamentary binder and a SWIFT-style payment ribbon dissolving into US Treasury and Brazilian courthouse colonnades (no readable names, no logos, no brand marks, no real faces, no bank logos). Palette: charcoal, blood red (#c53d4f), muted gold (#d4af5a). Style: investigative data journalism, high-contrast typography, cinematic grain. No emojis, no clipart, no white background, no watermarks.
```

Sessão 2026-09-01 — hero T-265 (1200×675, 16:9, share card X):

```
Hero image for an X.com Article titled "7 ANOS". Exact final use: 1200×675 pixels (16:9 share card / article preview). Composition: critical content centered with safe margins for aggressive center crop in X timeline preview. Dark investigative documentary still. Background: near-black navy (#080c10), faint film grain, thin red vertical file stripe on the left. Centered editorial block: large bold condensed sans-serif title "7 ANOS" in off-white (fully readable), gold subtitle "T-265" underneath, tiny monospace "Estadão · INQ 4781". Visual motif: a broadsheet newspaper folded on a dark desk dissolving into STF-like colonnades and a faded sealed court file stamped EXCEÇÃO (no readable names, no logos, no brand marks, no real faces, no newspaper masthead logos). Palette: charcoal, blood red (#c53d4f), muted gold (#d4af5a). Style: investigative data journalism, high-contrast typography, cinematic grain. No emojis, no clipart, no white background, no watermarks.
```

Sessão 2026-09-01 — hero T-264 (1200×675, 16:9, share card X):

```
Hero image for an X.com Article titled "AQUI NÃO". Exact final use: 1200×675 pixels (16:9 share card / article preview). Composition: critical content centered with safe margins for aggressive center crop in X timeline preview. Dark investigative documentary still. Background: near-black navy (#080c10), faint film grain, thin red vertical file stripe on the left. Centered editorial block: large bold condensed sans-serif title "AQUI NÃO" in off-white (fully readable), gold subtitle "T-264" underneath, tiny monospace "Southwark · SFO · STF". Visual motif: a sealed court file and a faded Union Jack-adjacent red-white ribbon dissolving into Brazilian courthouse colonnades and a stamped evidence folder (no readable names, no logos, no brand marks, no real faces, no flags as decoration, no party logos). Palette: charcoal, blood red (#c53d4f), muted gold (#d4af5a). Style: investigative data journalism, high-contrast typography, cinematic grain. No emojis, no clipart, no white background, no watermarks.
```

Sessão 2026-09-01 — hero T-263 (1200×675, 16:9, share card X):

```
Hero image for an X.com Article titled "A ARESTA". Exact final use: 1200×675 pixels (16:9 share card / article preview). Composition: critical content centered with safe margins for aggressive center crop in X timeline preview. Dark investigative documentary still. Background: near-black navy (#080c10), faint film grain, thin red vertical file stripe on the left. Centered editorial block: large bold condensed sans-serif title "A ARESTA" in off-white (fully readable), gold subtitle "T-263" underneath, tiny monospace "MCD-05/2024 · P04b". Visual motif: a network diagram of faint dashed lines connecting unlabeled nodes dissolving into courthouse colonnades and a stamped audit folder (no readable names, no logos, no brand marks, no real faces, no foundation logos, no flags). Palette: charcoal, blood red (#c53d4f), muted gold (#d4af5a). Style: investigative data journalism, high-contrast typography, cinematic grain. No emojis, no clipart, no white background, no watermarks.
```

Sessão 2026-09-10 — hero minérios/terras raras (1200×675, 16:9, share card X):

```
Hero image for an X.com Article titled "118 DIAS". Exact final use: 1200×675 pixels (16:9 share card / article preview). Composition: critical content centered with safe margins for aggressive center crop in X timeline preview. Dark investigative documentary still. Background: near-black navy (#080c10), faint film grain, thin red vertical file stripe on the left. Centered editorial block: large bold condensed sans-serif title "118 DIAS" in off-white (fully readable), gold subtitle "minério · terras raras" underneath, tiny monospace "Rejeito · Serra Verde · PL 2780". Visual motif: an open iron-ore pit and a faded rare-earth oxide sample tray dissolving into courthouse colonnades and a stamped mining license folder (no readable names, no logos, no brand marks, no real faces, no company marks, no flags). Palette: charcoal, blood red (#c53d4f), muted gold (#d4af5a), rust iron oxide. Style: investigative data journalism, high-contrast typography, cinematic grain. No emojis, no clipart, no white background, no watermarks.
```

Sessão 2026-09-02 — hero T-266 (1200×675, 16:9, share card X):

```
Hero image for an X.com Article titled "ART. 25". Exact final use: 1200×675 pixels (16:9 share card / article preview). Composition: critical content centered with safe margins for aggressive center crop in X timeline preview. Dark investigative documentary still. Background: near-black navy (#080c10), faint film grain, thin red vertical file stripe on the left. Centered editorial block: large bold condensed sans-serif title "ART. 25" in off-white (fully readable), gold subtitle "T-266" underneath, tiny monospace "CF/88 · Título V · INQ 4781". Visual motif: an open 1988 Brazilian constitution booklet and a faded criminal code page dissolving into courthouse colonnades and a stamped folder marked AUTOTUTELA (no readable names, no logos, no brand marks, no real faces, no party logos). Palette: charcoal, blood red (#c53d4f), muted gold (#d4af5a). Style: investigative data journalism, high-contrast typography, cinematic grain. No emojis, no clipart, no white background, no watermarks.
```

Sessão 2026-09-13 — hero T-269 A criatura e o consenso (1200×675, 16:9, share card X):

```
Hero image for an X.com Article titled "A CRIATURA". Exact final use: 1200×675 pixels (16:9 share card / article preview). Composition: critical content centered with safe margins for aggressive center crop in X timeline preview. Dark investigative documentary still, not a poster collage. Background: near-black navy (#080c10) with faint film grain, a thin vertical red accent bar on the left like a judicial file stripe. Centered editorial block: large bold condensed sans-serif title "A CRIATURA" in off-white (fully readable), gold subtitle "T-269" underneath, tiny monospace line "2021 apoio · 2026 recusa". Visual motif: a broken wax consensus seal on a dark desk, a faded Frankenstein-like silhouette of a judicial robe without a face, dissolving into blurred STF-like colonnades and stacked case-file folders (no readable names, no logos, no brand marks, no real faces, no flags, no party symbols). Palette: charcoal, blood red (#c53d4f), muted gold (#d4af5a). Style: investigative data journalism, high-contrast typography, cinematic grain. No emojis, no clipart, no white background, no watermarks.
```

Sessão 2026-11-11 — hero T-276 Sun Tzu (1200×675, 16:9, share card X; capa `dragao-onca-suntzu.webp`):

```
Cinematic investigative poster, exact 16:9 share card, dark documentary still matching a Brazil-China series. Near-black navy background with film grain. Left third: empty high-voltage transmission corridor at night, steel lattice towers receding, cold blue light, no people, no logos. Center: a gold line-art jaguar walking across a faint map of Brazil made of power lines. Right third: a deep red field with five gold stars, not a flat flag graphic, more like a stained industrial wall. Huge condensed off-white title centered and fully readable: VENCER SEM LUTAR. Gold subtitle underneath: 33 DIAS. Tiny monospace top-left: T-276 · CAP. 19. A thin gold rule and a small red stamp reading SEM CERCO. Safe margins, critical type centered so a center crop still keeps the title. Palette charcoal, blood red, muted gold. No emojis, no clipart, no white background, no watermarks, no real faces, no company logos, no readable fine print besides the specified title.
```

Sessão 2026-09-12 — hero resumo corpus 18/07–12/09 (1200×675, 16:9, share card X):

```
Hero image for an X.com Article titled "298 FICHAS". Exact final use: 1200×675 pixels (16:9 share card / article preview). Composition: critical content centered with safe margins for aggressive center crop in X timeline preview. Dark investigative documentary still, not a poster collage. Background: near-black navy (#080c10) with faint film grain, a thin vertical red accent bar on the left like a judicial file stripe. Centered editorial block: large bold condensed sans-serif title "298 FICHAS" in off-white (fully readable), gold subtitle "18/07–12/09/2026" underneath, tiny monospace line "1626–1925 · T-224–T-268 · LAWFARE TIMELINE". Visual motif: stacked translucent case-file folders and a faint timeline ruler dissolving into blurred courthouse colonnades and an iron-ore pit silhouette (no readable names, no logos, no brand marks, no real faces, no flags, no party symbols). Palette: charcoal, blood red (#c53d4f), muted gold (#d4af5a), rust iron oxide. Style: investigative data journalism, high-contrast typography, cinematic grain. No emojis, no clipart, no white background, no watermarks.
```

---

**Mantenedor:** Artes do Sul / AI Nativo Brasil · [@araguaci](https://github.com/araguaci) · Bombinhas/SC  
**Licença:** CC0 1.0 Universal
