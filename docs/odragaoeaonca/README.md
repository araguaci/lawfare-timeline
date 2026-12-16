# O Dragão e a Onça

Investigação documental sobre captura econômico-eleitoral no federalismo brasileiro: como governadores negociam ativos estratégicos com capital estrangeiro (chinês, americano, europeu, japonês, sul-coreano) e convertem esses ativos em capital político pessoal — frequentemente sem que o benefício chegue à população das regiões afetadas.

**Licença:** CC0 1.0 — Domínio Público · série *lawfare-timeline*  
**Hub:** https://odragaoeaonca.vercel.app/ · **Corpus:** T-228 → T-285 · 27 UFs · status sincronizado 15/dez/2026

---

## Tese central

> **Nenhum vetor — chinês, americano, europeu ou sul-coreano — chega ao beneficiário final.**

A União negocia marcos amplos (tratados, MoUs, cúpulas). Quem assina o contrato específico, enfrenta a comunidade atingida e responde eleitoralmente é o **governador estadual** — com nuance (T-243–246): confirma-se em extração mineral com custo local e em P09 eleitoral (GO; MG variante; RJ/Castro em vigilância); enfraquece em mercado/continuidade (SP, PR; Açu/CMPort no RJ); contraria-se na Bahia (TIR↓), no RS/ES (CEEE-T ≠ GWM; logística > diplomacia), no Amapá (controle açaí + petróleo federal sem governador) e em Santa Catarina (cortejo legislativo Alesc×JMEV sem fábrica em SC nem no ES).

---

## Status do projeto

Inventário alinhado aos arquivos no disco (15/dez/2026).

| Camada | Estado | Artefatos |
|--------|--------|-----------|
| Dossiês HTML | Pronto | 22× `dragao-onca-*.html` + `index.html` + `odragaoeaonca.html` |
| X Articles (locais) | Pronto | 24× `artigos/*-xarticle.md` (0–23); arquivados: `amapa-xarticle-old.md`, `rj-xarticle-old.md` |
| Publicação no X | Aguardando API | Gap vs [@araguaci/articles](https://x.com/araguaci/articles): [`artigos/publication-status.md`](artigos/publication-status.md) — rodar `python scripts/fetch_x_articles.py` com token (ver [scripts/README-x-articles.md](scripts/README-x-articles.md)) |
| Capas webp | Pronto | 19 capas de capítulo em `public/dragao-onca*.webp` (+ extras: `espirito-santo`, `pr`, `ranking-cebc`, `soberania`, `rs-es`) |
| Hero PNG 1024×600 | Parcial | Só `artigos/santa-catarina-xarticle-hero.png`; demais capítulos usam capa `.webp` ou regenerar via [`CATALAGO.md`](CATALAGO.md) |
| Timelines | Pronto | `timeline/index.html` + 21× `timeline/timeline-*.html` |
| Favicon / PWA | Pronto | Fonte `public/Gemini_Generated_Transparent.png` → `favicon.ico` · `apple-touch-icon.png` · `public/icons/*` · `manifest.webmanifest` — links em 39 HTML |
| Pipeline | Pronto | `scripts/run_series_pipeline.py` (+ generate / series-nav / patch) |
| Promoção X | Pronto | planos neste README + `promo/x-posts-promocao.md` |
| Catálogo / changelog | Pronto | [`CATALAGO.md`](CATALAGO.md) · [`changelog.md`](changelog.md) |
| Qualidade | Pronto | `docs/qualidade-artefato-referencia.md` |

**Pendências operacionais:** opcional regenerar heroes PNG 1024×600 em `artigos/`; regenerar ícones com `python scripts/generate_pwa_icons.py` se a arte fonte mudar.

---

## Estrutura do repositório

```
odragaoeaonca/
├── artigos/                    # 24 X Articles canônicos (+ 2 *-old.md) · 1 hero PNG
├── artigos/publication-status.md  # Gap locais vs X publicados (fetch_x_articles.py)
├── public/                     # Capas webp (19+ extras) + relatórios MD estaduais
├── public/icons/               # Pack PWA (any + maskable) gerado do emblema Gemini
├── docs/                       # Dossiês-fonte, qualidade-artefato, notas
├── timeline/                   # Hub + 21 timelines condensadas
├── scripts/                    # Pipeline series-nav + timeline + fetch_x_articles.py
├── promo/                      # x-posts-promocao.md
├── CATALAGO.md                 # Índice + prompts hero por capítulo
├── changelog.md                # Histórico de fontes
├── dragao-onca-*.html          # 22 dossiês interativos
├── favicon.ico                 # Tab 16/32/48 (raiz) — emblema Gemini
├── apple-touch-icon.png        # iOS 180×180 (raiz)
├── manifest.webmanifest        # PWA (theme #080c10)
├── index.html                  # Hub / dashboard
├── odragaoeaonca.html          # Entrada espelho
└── vercel.json                 # Deploy estático (@vercel/static)
```

**Índice inteligente (âncoras):** [`timeline/`](timeline/) — ordem 0–23 e índice por UF; deep-links `timeline/#amapa`, `timeline/#rj`, `timeline/#santa-catarina`.  
**Timelines condensadas:** `timeline/timeline-{slug}.html` (geradas de `dragao-onca-*.html`).  
**Pipeline:** `python scripts/run_series_pipeline.py` → series-nav nos dossiês + regenera `timeline/` + patch do hub.  
**Ícones PWA:** `python scripts/generate_pwa_icons.py` ← `public/Gemini_Generated_Transparent.png` ([Ícones PWA](#ícones-pwa)).

---

## Ordem de importância / assunto

Publicar nesta sequência (≤2 posts/dia). **Eixos transversais primeiro** → **UFs** → **sínteses / fechamentos** → **casos-controle e compostos**.

| Ordem | Prioridade | Artefato | Assunto | T-ID |
|------:|------------|----------|---------|------|
| 0 | Hub | Índice da série | Mapa completo + tese | — |
| 1 | Crítico | Brasil (Federal) | Pano de fundo 1993–2026 | T-229 |
| 2 | Crítico | Braço Diplomático | WAICO + Serra Verde + alinhamento duplo | T-236 |
| 3 | Alto | São Paulo | Variante “mercado” — CRRC/COFCO | T-238 |
| 4 | Alto | Goiás | Pivô China→EUA/Japão, terras raras | T-228 |
| 5 | Alto | Minas Gerais | Sigma + China paralela (CRRC/Midea/BYD) | T-232 |
| 6 | Alto | Bahia | Caso de controle — TIR↓ | T-237 |
| 7 | Alto | Pará | Ferrovia + COP30 + 39 mortes | T-230 |
| 8 | Alto | Amazonas | Taboca/MPF/PF — mais grave | T-231 |
| 9 | Médio | Paraná | Coordenação estado–união (TCP) | T-239 |
| 10 | Médio | Rio Grande do Sul | CEEE-T + cortejo GWM sem captura | T-240 |
| 11 | Médio | RS · ES · Ranking | Par de controle + CEBC | T-240–242 |
| 12 | Consolidação | Síntese v1 | KPIs ~R$81bi · 9+ UFs | T-233 |
| 13 | Legislativo | PL 2.780/2024 | FGAM R$ 2 bi | T-235 |
| 14 | Transversal | Braço Jurídico | STF, marco temporal, ADI 7919 | T-234 |
| 15 | Fechamento | Síntese final | Tipologia confirma/enfraquece/contraria | T-243 |
| 16 | Controle | Amapá | Amazonbai + Chevron/CNPC federal | T-244 |
| 17 | Alto | Rio de Janeiro | Açu/CMPort + Castro/Hikvision | T-245 |
| 18 | Distintivo | Santa Catarina | JMEV cortejo duplo + ferrovias exploratórias | T-246 |
| 19 | Estratégia | Sun Tzu | Vencer sem lutar; quatro cenários | T-276 |
| 20 | Alto | Nordeste Atlântico | CE, RN, PB, MA e o eixo Camaçari | T-282 |
| 21 | Alto | Amazônia Legal | Belo Monte, bioceânica, COFCO, Taboca | T-283 |
| 22 | Crítico | Fechamento de arcos | Lei 15.506 × Serra Verde, Maricá, CCCC | T-284 |
| 23 | Fechamento do mapa | Os Sete de Fora | AL, PI, PE, MS, RR, SE e DF | T-285 |

**URL base dos dossiês:** `https://odragaoeaonca.vercel.app`  
**Catálogo + prompts hero:** [`CATALAGO.md`](CATALAGO.md)

---

## Índice completo — X Articles

| Ordem | Capítulo | Markdown | Hero (1024×600) | HTML |
|------:|----------|----------|-----------------|------|
| 0 | Índice | `artigos/odragaoeaonca-xarticle.md` | `public/dragao-onca.webp` | `index.html` |
| 1 | Federal | `artigos/brasil-federal-xarticle.md` | `public/dragao-onca-brasil-federal.webp` | `dragao-onca-brasil-federal.html` |
| 2 | Diplomático | `artigos/braco-diplomatico-xarticle.md` | `public/dragao-onca-braco-diplomatico.webp` | `dragao-onca-braco-diplomatico.html` |
| 3 | São Paulo | `artigos/sao-paulo-xarticle.md` | `public/dragao-onca-sao-paulo.webp` | `dragao-onca-sao-paulo.html` |
| 4 | Goiás | `artigos/goias-xarticle.md` | `public/dragao-onca-goias.webp` | `dragao-onca-goias.html` |
| 5 | Minas Gerais | `artigos/minas-gerais-xarticle.md` | `public/dragao-onca-minas-gerais.webp` | `dragao-onca-minas-gerais.html` |
| 6 | Bahia | `artigos/bahia-xarticle.md` | `public/dragao-onca-bahia.webp` | `dragao-onca-bahia.html` |
| 7 | Pará | `artigos/para-xarticle.md` | `public/dragao-onca-para.webp` | `dragao-onca-para.html` |
| 8 | Amazonas | `artigos/amazonas-xarticle.md` | `public/dragao-onca-amazonas.webp` | `dragao-onca-amazonas.html` |
| 9 | Paraná | `artigos/parana-xarticle.md` | `public/dragao-onca-parana.webp` | `dragao-onca-parana.html` |
| 10 | Rio Grande do Sul | `artigos/rio-grande-do-sul-xarticle.md` | `public/dragao-onca-rio-grande-do-sul.webp` | `dragao-onca-rio-grande-do-sul.html` |
| 11 | RS · ES · Ranking | `artigos/rs-es-ranking-xarticle.md` | `public/dragao-onca-rs-es.webp` | `dragao-onca-rs-es-ranking-nacional.html` |
| 12 | Síntese v1 | `artigos/sintese-xarticle.md` | `public/dragao-onca-sintese.webp` | `dragao-onca-sintese.html` |
| 13 | PL 2.780 | `artigos/pl2780-xarticle.md` | `public/dragao-onca-pl2780.webp` | `dragao-onca-pl2780.html` |
| 14 | Braço Jurídico | `artigos/braco-juridico-xarticle.md` | `public/dragao-onca-braco-juridico.webp` | `dragao-onca-braco-juridico.html` |
| 15 | Síntese final | `artigos/sintese-final-xarticle.md` | `public/dragao-onca-sintese-final.webp` | `dragao-onca-sintese-final-cross-state.html` |
| 16 | Amapá | `artigos/amapa-xarticle.md` | `public/dragao-onca-amapa.webp` | `dragao-onca-amapa.html` |
| 17 | Rio de Janeiro | `artigos/rj-xarticle.md` | `public/dragao-onca-rj.webp` | `dragao-onca-rj.html` |
| 18 | Santa Catarina | `artigos/santa-catarina-xarticle.md` | `public/dragao-onca-santa-catarina.webp` | `dragao-onca-santa-catarina.html` |
| 19 | Sun Tzu | `artigos/suntzu-xarticle.md` | `public/dragao-onca-suntzu.webp` | `dragao-onca-suntzu.html` |
| 20 | Nordeste Atlântico | `artigos/nordeste-atlantico-xarticle.md` | `public/dragao-onca-nordeste-atlantico.webp` | `dragao-onca-nordeste-atlantico.html` |
| 21 | Amazônia Legal | `artigos/amazonia-legal-xarticle.md` | `public/dragao-onca-amazonia-legal.webp` | `dragao-onca-amazonia-legal.html` |
| 22 | Fechamento de arcos | `artigos/fechamento-de-arcos-xarticle.md` | `public/dragao-onca-fechamento-de-arcos.webp` | `dragao-onca-fechamento-de-arcos.html` |
| 23 | Brasil · 27 UFs (T-282 → T-285) | `artigos/brasil-27-ufs-xarticle.md` | — | [capítulo T-285](https://lawfare-timeline.vercel.app/posts/t285-dragao-onca-sete-de-fora/) |

**Total:** 24 X Articles · 22 dossiês HTML (+ hub) · 23 capítulos

**Cobertura: 27 UFs**

- **Capítulo próprio (12):** AM · AP · BA · ES (com RS) · GO · MG · PA · PR · RJ · RS · SC · SP
- **Capítulo regional (11):** CE · MA · PB · RN (T-282) · MT (T-283) · AL · MS · PE · PI · RR · SE (T-285)
- **Corredor logístico (3):** AC · RO · TO (T-283)
- **Capítulos federais (1):** DF (T-229, T-236)

**Capas:** arquivo em `public/` conforme coluna Hero (cap. 11 = `dragao-onca-rs-es.webp`; extra CEBC = `dragao-onca-ranking-cebc.webp`).  
**Hero PNG X:** só SC em `artigos/*-xarticle-hero.png`; demais — usar webp ou regenerar ([`CATALAGO.md`](CATALAGO.md)).

Prompts completos de hero (base + capítulo): [`CATALAGO.md`](CATALAGO.md).

---

## Prompt base — hero image (1024×600)

Usar em todo artigo. Substituir `[TÍTULO]`, `[CONCEITO]` e `[CORES]`.

```
Hero image para artigo X.com "[TÍTULO]".
Dimensões exatas: 1024×600 pixels (share card / preview do artigo).
Composição wide 5:2: bloco editorial central com título "[TÍTULO]" em destaque;
conteúdo importante centrado, margens seguras para recorte em feed.
Tema visual: [CONCEITO]. Paleta: fundo #080c10, vermelho dragão #d4342c, dourado onça #e8b23d, acentos [CORES].
Estilo: documentário investigativo, data journalism, tipografia editorial bold.
Grain sutil, sem emojis, sem clipart, sem fundo branco flat.
```

Se o modelo não respeitar 1024×600, redimensionar antes do upload no X.

---

## Como publicar no X Articles

Requer conta **X Premium**.

1. Acesse **x.com/compose/article**
2. Cole o `.md` de `artigos/`
3. Upload da hero (**1024×600 px**, composição 5:2) como capa
4. Publique — link **interno** ao X; URLs externas no **primeiro reply**

---

## Regras de promoção v2.1 (X.com)

| Prioridade | Regra |
|------------|-------|
| **Crítico** | Primeiros **~30 min**: responder todos os replies; rebater comentários próprios |
| **Alto** | Artigo nativo + hero — não publicar só link seco |
| **Alto** | **URLs externas no primeiro reply**, nunca no tweet principal |
| **⚠️** | Máx. **~2 posts/dia** por conta |
| **⚠️** | CTAs específicos — evitar "O que você acha?" |

**Referência:** [xai-org/x-algorithm](https://github.com/xai-org/x-algorithm)

---

## Planos de promoção por artigo

Fluxo: **tweet de abertura** (sem URL externa) → **primeiro reply** (dossiê + fontes) → **janela 30 min**.

---

### 0. Índice da série

**Título:** *O Dragão e a Onça: oito capítulos sobre quem realmente negocia a soberania mineral do Brasil*

**Arquivos:** `artigos/odragaoeaonca-xarticle.md` · `public/dragao-onca.webp` · `index.html`

**Prompt hero:**
```
[TÍTULO] = O Dragão e a Onça
[CONCEITO] = mapa do Brasil fragmentado em estados, linhas geopolíticas Brasil×China, 19 artefatos (0–18)
[CORES] = roxo #b07aff para dados
```

**Tweet de abertura:**

> 22 dossiês. 27 UFs. 23 capítulos.
>
> Pequim assina MoUs. Brasília eleva a relação. Mas quem assina o contrato, enfrenta a comunidade e leva o crédito eleitoral é o governador estadual.
>
> *O Dragão e a Onça* — investigação verificável, CC0.
>
> Artigo completo abaixo.

**Primeiro reply:**

> Dashboard da série (18 dossiês + hub):
> https://odragaoeaonca.vercel.app/
>
> Ordem sugerida: Federal → Diplomático → SP → GO → … → Síntese → PL 2.780 → Jurídico → SC
>
> Qual capítulo priorizar — Taboca, ferrovia do Pará ou terras raras de Goiás?

**Janela 30 min:** explicar ordem CEBC vs. ordem de leitura; reforçar que Minas quebra tese “só China”.

---

### 1. Brasil (Federal)

**Título:** *Brasil-China desde 1993: não é escolha de um governo — é desenho institucional*

**Arquivos:** `artigos/brasil-federal-xarticle.md` · `public/dragao-onca-brasil-federal.webp` · `dragao-onca-brasil-federal.html`

**Prompt hero:**
```
[TÍTULO] = Brasil-China desde 1993
[CONCEITO] = timeline 1993–2026, US$ 171 bi comércio, parceria estratégica institucional
[CORES] = azul diplomático #4a9eff
```

**Tweet de abertura:**

> A Parceria Estratégica Brasil-China existe desde 1993 — antes de Lula.
>
> US$ 171 bi de comércio. US$ 6,1 bi de IED chinês em 2025. Maior destino global.
>
> Tratar isso como escolha de um presidente é erro estrutural.
>
> Capítulo 1. Artigo completo abaixo.

**Primeiro reply:**

> Dossiê interativo (CC0):
> https://odragaoeaonca.vercel.app/dragao-onca-brasil-federal.html
>
> Próximo: Braço Diplomático — WAICO jul/2026 e Serra Verde abr/2026 no mesmo semestre.
>
> Salve a série se quiser acompanhar capítulo a capítulo.

**Janela 30 min:** correção Doria-Sinovac (vacina jun/2020, não 2019); MoU de mineração sem salvaguardas sociais.

---

### 2. Braço Diplomático

**Título:** *Brasil assina governança de IA com a China e vende terras raras aos EUA — no mesmo semestre*

**Arquivos:** `artigos/braco-diplomatico-xarticle.md` · `public/dragao-onca-braco-diplomatico.webp` · `dragao-onca-braco-diplomatico.html`

**Prompt hero:**
```
[TÍTULO] = Alinhamento assimétrico duplo
[CONCEITO] = bifurcação Pequim (WAICO, IA) vs. Washington (Serra Verde, terras raras), sem estratégia nacional
[CORES] = teal #2ecfb0 + vermelho EUA implícito
```

**Tweet de abertura:**

> Jul/2026: Brasil entra na WAICO — governança de IA liderada pela China. 29 países. EUA fora.
>
> Abr/2026: USA Rare Earth compra Serra Verde por US$ 2,8 bi. Produção deixa de ir 100% para a China.
>
> Dois movimentos. Duas potências. Zero estratégia nacional de captura de valor.
>
> Artigo abaixo.

**Primeiro reply:**

> Dossiê interativo:
> https://odragaoeaonca.vercel.app/dragao-onca-braco-diplomatico.html
>
> Corpus lawfare-timeline: IDs 1713–1718
>
> WAICO ou minerais críticos: qual eixo federal você monitora em agosto/2026?

**Janela 30 min:** conectar PL 2.780 parado no Senado; explicar “alinhamento assimétrico duplo”.

---

### 3. São Paulo

**Título:** *São Paulo: leilão “neutro”, monopólio chinês no material rodante*

**Arquivos:** `artigos/sao-paulo-xarticle.md` · `public/dragao-onca-sao-paulo.webp` · `dragao-onca-sao-paulo.html`

**Prompt hero:**
```
[TÍTULO] = São Paulo: variante mercado
[CONCEITO] = trilhos de trem/metrô, CRRC, terminal COFCO Santos, leilão técnico sem diplomacia pessoal
[CORES] = cinza industrial + dourado onça
```

**Tweet de abertura:**

> Tarcísio não foi à China negociar trem.
>
> Mesmo assim a CRRC consolidou domínio no material rodante paulista. COFCO triplicou capacidade em Santos. R$ 22 bi+ rastreados.
>
> É a variante “mercado” do padrão — leilão neutro, vencedor com escala estatal.
>
> #1 no ranking CEBC (151 projetos). Artigo abaixo.

**Primeiro reply:**

> Dossiê interativo:
> https://odragaoeaonca.vercel.app/dragao-onca-sao-paulo.html
>
> Contraste: Bahia (diplomacia com Xi) vs. SP (leilão técnico). Mesmo país, mecanismos diferentes.
>
> CRRC ou COFCO: qual vetor você auditou em contratos públicos paulistas?

**Janela 30 min:** rebater “anti-China” — mecanismo é mercado/concessão; citar BNDES R$ 5 bi+.

---

### 4. Goiás

**Título:** *Goiás: de Pequim a Washington em 18 meses — e terras raras viram bandeira presidencial*

**Arquivos:** `artigos/goias-xarticle.md` · `public/dragao-onca-goias.webp` · `dragao-onca-goias.html`

**Prompt hero:**
```
[TÍTULO] = Goiás: pivô China → EUA
[CONCEITO] = mina Pela Ema, terras raras, seta Pequim→Washington, Caiado 2026
[CORES] = roxo campanha #b07aff
```

**Tweet de abertura:**

> Nov/2023: Caiado assina com a China em Xangai.
> Abr/2026: USA Rare Earth compra a Serra Verde por US$ 2,8 bi.
> 31/mar/2026: deixa o governo para disputar a Presidência.
>
> Termos do contrato de 15 anos com entidades dos EUA não são públicos.
>
> Capítulo 4. Artigo abaixo.

**Primeiro reply:**

> Dossiê interativo:
> https://odragaoeaonca.vercel.app/dragao-onca-goias.html
>
> Qual lacuna priorizar — incentivos fiscais de Itumbiara ou identidade da SPV dos EUA?

**Janela 30 min:** pivô carne 55% excedente vs. acordo mineral EUA.

---

### 5. Minas Gerais

**Título:** *Minas Gerais prova que o padrão não é a China — é o mecanismo*

**Arquivos:** `artigos/minas-gerais-xarticle.md` · `public/dragao-onca-minas-gerais.webp` · `dragao-onca-minas-gerais.html`

**Prompt hero:**
```
[TÍTULO] = Minas: Sigma + China paralela
[CONCEITO] = Sigma Lithium Nasdaq + CRRC/Midea/BYD paralelos, Vale do Lítio, Zema
[CORES] = azul ocidental #4a9eff + vermelho dragão
```

**Tweet de abertura:**

> Minas não é “sem China”.
>
> Sigma Lithium na Nasdaq. R$ 3 bi no Jequitinhonha. Mina parada 5 meses depois do lançamento.
> Em paralelo: CRRC, Midea, BYD — vitrine ocidental com presença chinesa.
>
> Artigo abaixo.

**Primeiro reply:**

> Dossiê interativo:
> https://odragaoeaonca.vercel.app/dragao-onca-minas-gerais.html
>
> Zema pivotou para o STF. Caiado manteve terras raras. Qual estratégia de descarte de ativo você monitora em 2026?

**Janela 30 min:** P09 + China paralela; rebater leituras “MG sem China”.

---

### 6. Bahia

**Título:** *Jerônimo negociou com Xi Jinping — e a TIR chinesa caiu de 13% para 10,88%*

**Arquivos:** `artigos/bahia-xarticle.md` · `public/dragao-onca-bahia.webp` · `dragao-onca-bahia.html`

**Prompt hero:**
```
[TÍTULO] = Bahia: caso de controle
[CONCEITO] = Ponte Salvador-Itaparica, Baía de Todos-os-Santos, Jerônimo × Xi, TIR 13%→10,88%
[CORES] = verde confirmação #3ecb6f (padrão falha com benefício)
```

**Tweet de abertura:**

> Caso de controle da série: aqui o padrão dominante **não se confirma**.
>
> Jerônimo negociou com Xi Jinping. PPP da ponte subiu para R$ 10,6 bi.
> Mas a TIR dos acionistas chineses **caiu** de 13% para 10,88%.
>
> Captura com benefício ao estado — raro na série. Artigo abaixo.

**Primeiro reply:**

> Dossiê interativo:
> https://odragaoeaonca.vercel.app/dragao-onca-bahia.html
>
> Contraste com Pará (exclusão comunitária) e SP (mercado). Bahia muda sua leitura da tese?

**Janela 30 min:** explicar “caso de controle” metodológico; Windey Camaçari + estaleiro São Roque.

---

### 7. Pará

**Título:** *Pará: ferrovia chinesa, COP30 e 39 mortes que ninguém menciona nos anúncios*

**Arquivos:** `artigos/para-xarticle.md` · `public/dragao-onca-para.webp` · `dragao-onca-para.html`

**Prompt hero:**
```
[TÍTULO] = Pará: ferrovia e COP30
[CONCEITO] = corredor mineral, ferrovia CCCC/Vale, COP30 Belém, 39 mortes T.I. Mãe Maria
[CORES] = verde floresta escuro + vermelho alerta
```

**Tweet de abertura:**

> 2019: protocolo com a CCCC. Traçado definido.
> 2023: MoU em Pequim — R$ 10 bi, Vale entra.
> 2026: audiências públicas começam. Sete anos depois.
>
> Na mesma região, trem da Vale matou 39 pessoas em 8 anos.
>
> Capítulo mais denso. Artigo abaixo.

**Primeiro reply:**

> Dossiê interativo:
> https://odragaoeaonca.vercel.app/dragao-onca-para.html
>
> COP30 + Ferrovia + Norsk Hydro — três vetores, mesmo padrão de exclusão comunitária.

**Janela 30 min:** timeline 2019→2026; Programa Estrutura (dívida Vale → obra pública).

---

### 8. Amazonas

**Título:** *Amazonas: estatal chinesa, rio contaminado e R$ 12,3 mi dois dias depois da desconfiança*

**Arquivos:** `artigos/amazonas-xarticle.md` · `public/dragao-onca-amazonas.webp` · `dragao-onca-amazonas.html`

**Prompt hero:**
```
[TÍTULO] = Amazonas: Taboca e Waimiri-Atroari
[CONCEITO] = rio Alalaú, estanho Taboca, China Nonferrous, 22 aldeias, investigação MPF/PF
[CORES] = vermelho crítico intenso #ff6b5f
```

**Tweet de abertura:**

> O capítulo mais grave da série.
>
> China Nonferrous controla a Taboca ao lado da TI Waimiri Atroari.
> MPF reabriu inquérito. PF abriu investigação criminal em jul/2026.
> R$ 12,3 mi à ACWA — 2 dias depois da desconfiança total da comunidade.
>
> 22 aldeias dependem do rio Alalaú. Artigo abaixo.

**Primeiro reply:**

> Dossiê interativo:
> https://odragaoeaonca.vercel.app/dragao-onca-amazonas.html
>
> Taboca ou ZFM: qual eixo merece investigação mais profunda na sua região?

**Janela 30 min:** prioridade máxima — datas FUNAI, MPF, PF.

---

### 9. Paraná

**Título:** *Paraná: acordos gêmeos na China — estado e união, dois dias de diferença*

**Arquivos:** `artigos/parana-xarticle.md` · `public/dragao-onca-parana.webp` · `dragao-onca-parana.html`

**Prompt hero:**
```
[TÍTULO] = Paraná: acordos gêmeos
[CONCEITO] = porto Paranaguá, CMPort 90%, calendário 3/nov vs 5/nov 2025 Shenzhen/Xangai
[CORES] = azul portuário + dourado
```

**Tweet de abertura:**

> 3/nov/2025: APPA assina com CMPort em Shenzhen.
> 5/nov/2025: Ministério de Portos assina R$ 1,5 bi em Xangai — mesmo terminal.
>
> Único capítulo da série com coordenação explícita estado + união com a **mesma** estatal chinesa.
>
> CMPort controla 90% do TCP desde 2018. Artigo abaixo.

**Primeiro reply:**

> Dossiê interativo:
> https://odragaoeaonca.vercel.app/dragao-onca-parana.html
>
> SP não mostra articulação equivalente na COFCO. Paraná mostra. Isso muda o desenho federal?

**Janela 30 min:** comparar com São Paulo (Cap. 3) — mercado vs. coordenação.

---

### 10. Rio Grande do Sul (T-240)

**Título:** *Rio Grande do Sul: vendeu a rede elétrica à China e perdeu a fábrica GWM*

**Arquivos:** `artigos/rio-grande-do-sul-xarticle.md` · `public/dragao-onca-rio-grande-do-sul.webp` · `dragao-onca-rio-grande-do-sul.html`

**Prompt hero:**
```
[TÍTULO] = RS: CEEE-T ≠ GWM
[CONCEITO] = torres State Grid/CPFL à esquerda; fábrica GWM perdida para Aracruz à direita; Leite Shenzhen
[CORES] = roxo controle #b07aff + vermelho derrota
```

**Tweet de abertura:**

> 2021: Leite vende 66% da CEEE-T à CPFL/State Grid — R$ 2,67 bi. Rede gaúcha sob cadeia chinesa.
>
> 2024–26: RS Day em Pequim, missão em Shenzhen, 230 ha para a GWM.
>
> A GWM escolheu Aracruz (ES). Captura energética ≠ vitória industrial.
>
> Artigo abaixo.

**Primeiro reply:**

> Dossiê dedicado:
> https://odragaoeaonca.vercel.app/dragao-onca-rio-grande-do-sul.html
>
> IDs 1735–1737, 1749 (GWM) · T-240
>
> Par composto com ES: Cap. 11 (ranking).

**Janela 30 min:** CEEE-T ≠ GWM; não reduzir RS a “diplomacia perdida”.

---

### 11. RS · ES · Ranking CEBC

**Título:** *RS perdeu, ES ganhou — e o ranking CEBC explica por que diplomacia não basta*

**Arquivos:** `artigos/rs-es-ranking-xarticle.md` · `public/dragao-onca-rs-es.webp` · `dragao-onca-rs-es-ranking-nacional.html`

**Prompt hero:**
```
[TÍTULO] = RS perdeu, ES ganhou
[CONCEITO] = mapa RS vs ES, fábrica GWM Aracruz, ranking CEBC tabela, BYD Shenzhen
[CORES] = teal ranking #2ecfb0
```

**Tweet de abertura:**

> Leite foi pessoalmente a Shenzhen. Reuniu-se com BYD. Imprensa gaúcha: "balde de água fria".
>
> A GWM escolheu o Espírito Santo — proximidade portuária de Aracruz, não cortejo mais intenso.
>
> RS: 6º no ranking CEBC (20 projetos). ES: 17º (3 projetos). Mesma disputa, desfechos opostos.
>
> Artigo abaixo.

**Primeiro reply:**

> Dossiê + ranking completo CEBC 2007-2025:
> https://odragaoeaonca.vercel.app/dragao-onca-rs-es-ranking-nacional.html
>
> US$ 85,5 bi · 355 projetos · SP líder com 151
>
> Dossiê RS (CEEE-T): Cap. 10 · RJ (Açu + Castro): Cap. 17

**Janela 30 min:** ranking histórico ≠ vitória pontual; par de controle metodológico.

---

### 12. Síntese v1

**Título:** *Soberania na conta do governador: onde a tese confirma, enfraquece e falha*

**Arquivos:** `artigos/sintese-xarticle.md` · `public/dragao-onca-sintese.webp` · `dragao-onca-sintese.html`

**Prompt hero:**
```
[TÍTULO] = Soberania na conta do governador
[CONCEITO] = mapa Brasil fragmentado 9+ UFs, confirma/enfraquece/falha, KPIs CEBC
[CORES] = roxo síntese #b07aff
```

**Tweet de abertura:**

> 9+ estados. ~R$ 81 bi rastreados. A tese da série sobrevive — com nuance.
>
> Confirma em PA, AM, GO. Enfraquece em SP e PR. Cai na Bahia (TIR↓) e no par RS/ES (CEEE-T ≠ GWM).
>
> Síntese v1. Artigo abaixo.

**Primeiro reply:**

> Dossiê interativo:
> https://odragaoeaonca.vercel.app/dragao-onca-sintese.html
>
> Tipologia completa (T-243):
> https://odragaoeaonca.vercel.app/dragao-onca-sintese-final-cross-state.html
>
> Qual caso muda mais a sua leitura — Bahia, São Paulo ou RS/ES?

**Janela 30 min:** reforçar confirma/enfraquece/contraria; apontar T-243; evitar CTA genérico.

---

### 13. PL 2.780/2024

**Título:** *PL 2.780/2024: R$ 2 bi para o investidor, zero para a comunidade — e o INESC confirma Goiás*

**Arquivos:** `artigos/pl2780-xarticle.md` · `public/dragao-onca-pl2780.webp` · `dragao-onca-pl2780.html`

**Prompt hero:**
```
[TÍTULO] = PL 2.780/2024
[CONCEITO] = FGAM R$ 2 bi, streaming mineral, Senado, INESC Serra Verde
[CORES] = roxo legislativo
```

**Tweet de abertura:**

> PL 2.780/2024: aprovado na Câmara (mai/2026). 21 → 51 artigos em dias.
>
> R$ 2 bi de fundo garantidor para investidores privados.
> Zero mecanismo equivalente para comunidades afetadas.
>
> INESC cita Serra Verde (Goiás) para explicar risco de streaming.
>
> Aguarda o Senado. Artigo abaixo.

**Primeiro reply:**

> Dossiê dedicado:
> https://odragaoeaonca.vercel.app/dragao-onca-pl2780.html
>
> Nota INESC: https://inesc.org.br/wp-content/uploads/2026/05/nt-substitutivo-pl-minerais-criticos.pdf
>
> Se sancionado, monitorar Taboca, Ferrovia do Pará ou Sigma Lithium?

**Janela 30 min:** FGAM vs. ausência de fundo comunitário; streaming + USA Rare Earth.

---

### 14. Braço Jurídico

**Título:** *Braço Jurídico: a arquitetura legal que viabiliza os capítulos estaduais*

**Arquivos:** `artigos/braco-juridico-xarticle.md` · `public/dragao-onca-braco-juridico.webp` · `dragao-onca-braco-juridico.html`

**Prompt hero:**
```
[TÍTULO] = Braço Jurídico
[CONCEITO] = balança STF, marco temporal 9×1, PL Devastação pós-COP30, ADI 7919
[CORES] = roxo jurídico + dourado
```

**Tweet de abertura:**

> Os capítulos estaduais documentam execução.
> Este documenta a arquitetura legal que viabiliza tudo.
>
> Marco temporal: STF 9×1, mas lei permanece em vigor.
> Vetos derrubados 6 dias após a COP30.
> Taboca/ACWA: R$ 12,3 mi sem mediação do MPF.
>
> Artigo abaixo.

**Primeiro reply:**

> Dossiê interativo:
> https://odragaoeaonca.vercel.app/dragao-onca-braco-juridico.html
>
> ADI 7919 em tramitação — ponte com lawfare-timeline.
>
> Execução (governadores) ou arquitetura (Congresso/STF): qual frente priorizar?

**Janela 30 min:** marco temporal → Taboca → Cinta Larga.

---

### 15. Síntese final (T-243)

**Título:** *Soberania na conta do governador — testada em 9 estados*

**Arquivos:** `artigos/sintese-final-xarticle.md` · `public/dragao-onca-sintese-final.webp` · `dragao-onca-sintese-final-cross-state.html`

**Prompt hero:**
```
[TÍTULO] = Soberania na conta do governador — 9 estados
[CONCEITO] = mapa fragmentado confirma/enfraquece/contraria, tipologias 0–7, fechamento T-243
[CORES] = roxo #b07aff + dragão #d4342c + onça #e8b23d
```

**Tweet de abertura:**

> 9 estados. ~R$ 81 bi. Oito mecanismos — não um script.
>
> MG não é “sem China”. RS vendeu a rede à State Grid e ainda perdeu a GWM.
> Bahia baixou a TIR chinesa. PA e AM ainda sangram no padrão original.
>
> Fechamento tipológico da série. Artigo abaixo.

**Primeiro reply:**

> Dossiê T-243:
> https://odragaoeaonca.vercel.app/dragao-onca-sintese-final-cross-state.html
>
> Espelho KPIs (síntese v1):
> https://odragaoeaonca.vercel.app/dragao-onca-sintese.html
>
> Controles posteriores: Amapá (Cap. 16) · RJ (Cap. 17) · SC (Cap. 18)

**Janela 30 min:** tipologias 6–7 (CEEE-T; vitrine+China); evitar “o que você acha?”.

---

### 16. Amapá (T-244)

**Título:** *No Amapá, a cooperativa vende o açaí — e Pequim licita petróleo sem o governador na mesa*

**Arquivos:** `artigos/amapa-xarticle.md` · `public/dragao-onca-amapa.webp` · `dragao-onca-amapa.html`

**Prompt hero:**
```
[TÍTULO] = Amapá: açaí e Margem Equatorial
[CONCEITO] = cooperativa Amazonbai vs. leilão ANP Chevron/CNPC, controle + federal
[CORES] = verde controle #3ecb6f + azul federal #4a9eff
```

**Tweet de abertura:**

> Cap. 16 não confirma a tese — de propósito.
>
> Amazonbai vende 15 mil t de açaí direto à China. Chevron/CNPC leva 9 blocos na Foz (R$582mi) sem o governador na mesa.
>
> Controle metodológico + captura federal. Artigo abaixo.

**Primeiro reply:**

> Dossiê interativo:
> https://odragaoeaonca.vercel.app/dragao-onca-amapa.html
>
> IDs 1757–1759 · T-244
>
> GACC do açaí ou licenciamento dos blocos CNPC: qual lacuna fechar primeiro?

**Janela 30 min:** diferenciar açaí (controle) de petróleo (federal); não confundir com FZA-M-59.

---

### 17. Rio de Janeiro (T-245)

**Título:** *Rio de Janeiro: o terminal estratégico de US$ 714 milhões e a vigilância sob sanção na conta do governador*

**Arquivos:** `artigos/rj-xarticle.md` · `public/dragao-onca-rj.webp` · `dragao-onca-rj.html`

**Prompt hero:**
```
[TÍTULO] = RJ: Açu + vigilância
[CONCEITO] = Porto do Açu / CMPort 70% US$714mi à esquerda; Hikvision / missão Castro Pequim à direita
[CORES] = azul portuário #4a9eff + vermelho alerta vigilância
```

**Tweet de abertura:**

> CMPort compra 70% do terminal de petróleo do Açu — US$ 714 mi. ~30% do petróleo exportado pelo Brasil.
>
> No mesmo ciclo, Castro assina Hikvision/Dahua em Pequim — vigilância sob sanção EUA para 92 municípios.
>
> Captura federal/mercado + soberania na conta do governador. Artigo abaixo.

**Primeiro reply:**

> Dossiê interativo:
> https://odragaoeaonca.vercel.app/dragao-onca-rj.html
>
> IDs 1760–1762 · T-245
>
> Açu/CMPort ou contratos Hikvision: qual frente abrir primeiro?

**Janela 30 min:** separar Açu (mercado/federal) de Castro/Hikvision (P09); ponte com PR (CMPort/TCP).

---

### 18. Santa Catarina (T-246)

**Título:** *Em Santa Catarina, deputados cortejaram a JMEV em Pequim — e a fábrica não veio para ninguém*

**Arquivos:** `artigos/santa-catarina-xarticle.md` · `public/dragao-onca-santa-catarina.webp` · `dragao-onca-santa-catarina.html` · capa web `public/dragao-onca-santa-catarina.webp`

**Prompt hero:**
```
[TÍTULO] = SANTA CATARINA / Cortejo Duplo Sem Captura
[CONCEITO] = Alesc×JMEV em Pequim vs. fábrica vazia; cortejo SC/ES sem planta confirmada
[CORES] = azul legislativo #4a9eff + vermelho dragão #d4342c + onça #e8b23d
```

**Tweet de abertura:**

> Alesc assinou termo com a JMEV em Pequim. O ES já tinha acordo um mês antes.
>
> Em mar/2026: zero fábrica — nem em SC, nem no “vencedor”.
>
> Cap. SC (T-246): cortejo legislativo, captura industrial nula. Artigo abaixo.

**Primeiro reply:**

> Dossiê interativo:
> https://odragaoeaonca.vercel.app/dragao-onca-santa-catarina.html
>
> IDs 1764–1770 · T-246
>
> Termo Alesc–JMEV ou status Jaguaré/ES: qual lacuna fechar primeiro?

**Janela 30 min:** contraste com RS/GWM (lá o ES ganhou de fato); frango/GACC = controle, não captura.

---

## Calendário sugerido (≤2 posts/dia · ~19 dias)

| Dia | Artigo | Motivo |
|----:|--------|--------|
| 0 | Índice | Porta de entrada da série |
| 1 | Federal | Contexto histórico |
| 2 | Braço Diplomático | Eixo federal atual (WAICO + terras raras) |
| 3 | São Paulo | #1 CEBC, variante mercado |
| 4 | Goiás | Pivô geopolítico + eleição 2026 |
| 5 | Minas Gerais | Sigma + China paralela |
| 6 | Bahia | Caso de controle (TIR↓) |
| 7 | Pará | Densidade máxima |
| 8 | Amazonas | Gravidade máxima (MPF/PF) |
| 9 | Paraná | Coordenação estado–união |
| 10 | Rio Grande do Sul | CEEE-T ≠ GWM |
| 11 | RS · ES · Ranking | Dados transversais CEBC |
| 12 | Síntese v1 | Consolidação parcial |
| 13 | PL 2.780 | Urgência legislativa |
| 14 | Braço Jurídico | Arquitetura legal |
| 15 | Síntese final | Tipologia T-243 |
| 16 | Amapá | Controle + captura federal |
| 17 | Rio de Janeiro | Açu + Castro/Hikvision |
| 18 | Santa Catarina | Cortejo legislativo JMEV · captura zero |

---

## Checklist pós-publicação

- [ ] Hero 1024×600 como capa do Article
- [ ] Tweet de abertura (sem URL externa)
- [ ] Primeiro reply com dossiê HTML + fontes
- [ ] Monitorar replies nos **primeiros 30 min**
- [ ] Conta dentro do limite **≤2 posts/dia**
- [ ] CTAs específicos — sem iscas genéricas

---

## Ícones PWA

**Status:** pack **gerado** a partir de [`public/Gemini_Generated_Transparent.png`](public/Gemini_Generated_Transparent.png) (emblema dragão×onça).  
Regenerar: `python scripts/generate_pwa_icons.py` · religar HTML: `python scripts/patch_pwa_icon_links.py`.

Fonte: ilustração circular vermelho/dourado (dragão × onça), composta em canvas `#080c10`. Maskable usa escala ~72% (safe zone). O prompt abaixo permanece como especificação alternativa se a arte for regenerada.

### Prompt master (gerar 1024×1024)

```
App icon / PWA brand mark for "O Dragão e a Onça" (investigative documentary series Brazil × China mineral sovereignty).

Exact canvas: 1024×1024 pixels, square, PNG with opaque background (no transparency for the master).

Concept: symbolic emblem — stylized silhouette of a Chinese dragon head on the LEFT in dragon red, stylized jaguar (onça) head on the RIGHT in jaguar gold; the two faces confront or interlock as a single circular seal / shield badge. High contrast, closed shapes, bold negative space. Must remain instantly readable when scaled down to 48×48 and 32×32.

Palette (strict):
- Background: #080c10 (near-black charcoal)
- Dragon: #d4342c primary, #ff6b5f highlight edges only
- Jaguar / onça: #e8b23d primary, #ffd270 highlight edges only
- Optional thin accent ring or split bar: gradient #e8b23d → #d4342c
- No purple, no blue, no green, no white fill fields

Style: flat-to-soft vector emblem, editorial / geopolitics brand mark, slight grain OK. Not photorealistic, not 3D render, not comic, not cute mascot, not clipart.
Composition: subject centered; generous outer margin so the emblem sits in the middle ~70–75% of the canvas (safe for later maskable crop). Circular or rounded-square badge OK; full-bleed background #080c10 to the edges.

Hard constraints:
- NO text, letters, numbers, watermarks, logos of countries, flags, maps, UI charts, emojis
- NO photographic dragon/jaguar faces from the hero cover
- NO busy detail that disappears at small sizes (no fine scales, no whiskers mesh, no tiny ornaments)
- Eyes/silhouettes must read as two opposing forces (China / Brazil) without needing labels

Output: one master PNG 1024×1024, centered emblem, dark #080c10 field edge-to-edge.
```

### Variante maskable (mesmo master ou re-export)

```
Same emblem as the O Dragão e a Onça PWA master, 1024×1024.
Maskable / adaptive icon rules: keep ALL critical silhouette detail inside the center 80% safe zone (inner ~820×820). Outer 10% on each side is only solid background #080c10 — no horns, ears, snout, or ring touching the crop edge. Android circular/squircle masks must not clip the dragon or jaguar faces.
```

### Pack de arquivos (após o master)

Gerar o master → exportar / redimensionar com nitidez (não upscale a partir de 48px). Destinos sugeridos:

| Arquivo | Tamanho | purpose / uso | Estado |
|---------|---------|----------------|--------|
| `favicon.ico` | 16 · 32 · 48 (multi) | aba do browser (raiz) | Pronto |
| `apple-touch-icon.png` | 180×180 | iOS home screen (raiz) | Pronto |
| `public/icons/icon-32.png` | 32×32 | `<link rel=icon type=png>` | Pronto |
| `public/icons/icon-72.png` … `icon-152.png` | 72–152 | any | Pronto |
| `public/icons/icon-192.png` / `icon-512.png` | 192 / 512 | `manifest` purpose `any` | Pronto |
| `public/icons/icon-*-maskable.png` | 192 / 512 | `manifest` purpose `maskable` | Pronto |
| `public/icons/icon-1024.png` | 1024 | master | Pronto |
| `manifest.webmanifest` | — | PWA install | Pronto |

**Manifest:** [`manifest.webmanifest`](manifest.webmanifest) — `theme_color` / `background_color` = `#080c10`.

**Checklist:** validar maskable em [maskable.app](https://maskable.app) · hard-refresh da aba se o `.ico` antigo estiver em cache.

---

## Corpus e metodologia

- **Dossiês HTML:** 22 (+ `index.html` hub + `odragaoeaonca.html`) · **X Articles:** 24 canônicos (índice 0–23)
- **Timelines:** 21 + `timeline/index.html`
- **Capas webp:** 19 capítulos cobertos em `public/` (cap. 11 → `dragao-onca-rs-es.webp`)
- **Hero PNG X:** 1/19 (`santa-catarina-xarticle-hero.png`)
- **Entradas:** IDs 1639–1770 · 2025–2031 · 2116–2165 · temáticas **T-228 → T-285**
- **CEBC abr/2026:** US$ 85,5 bi · 355 projetos · ranking por UF
- **Níveis de evidência:** `ev-confirmed` · `ev-alleged` · `ev-inference` · `lacuna_investigativa`
- **Padrões:** P05 · P09 · P10 · P04b · P11 (ranking/mercado)
- **Qualidade de artefato (benchmark Bahia):** `docs/qualidade-artefato-referencia.md` — checklist + prompts para capítulos ≥ T-237
- **Catálogo + prompts hero:** [`CATALAGO.md`](CATALAGO.md)
- **Ícones PWA:** emblema Gemini → [`public/icons/`](public/icons/) + [`manifest.webmanifest`](manifest.webmanifest) ([acima](#ícones-pwa))
- **X Articles publicados:** gap analysis via [`scripts/fetch_x_articles.py`](scripts/fetch_x_articles.py) → [`artigos/publication-status.md`](artigos/publication-status.md) ([setup](scripts/README-x-articles.md))
- **Status sync:** 15/dez/2026

---

## Contribuir / reutilizar

Conteúdo em **domínio público (CC0)**. Citar a série *O Dragão e a Onça* / *lawfare-timeline*.

Para novos X Articles: ler dossiê HTML → formatar `.md` → gerar hero 1024×600 ([`CATALAGO.md`](CATALAGO.md) ou prompt base acima) → salvar em `artigos/[slug]-xarticle.md` + hero → atualizar [Status do projeto](#status-do-projeto), o índice neste README e o catálogo.
