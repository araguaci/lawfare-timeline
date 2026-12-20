# Lawfare Timeline — plano de correção da paginação e da performance

Preparado em 19/12/2026 a partir da leitura pública de https://lawfare-timeline.vercel.app/
Nenhuma alteração foi feita no site. Este plano é para aplicar no repositório/deploy.

## Situação em 20/12/2026

| Parte | Situação |
|---|---|
| 1. Paginação e 10 posts por página | Feito (PR #79). A causa era `docs/page*/` no `.gitignore` e no `.vercelignore`, não o plugin. A home caiu de 310 KB para 56 KB, por causa do espaço em branco dos laços Liquid. |
| 2.1 Busca sob demanda | Feito (PR #82). Índice enxuto e Pagefind não foram feitos. |
| 2.2 Linha do tempo por ano | Feito (PR #83). A página de 2026 tem 348 KB de HTML, acima da meta de 300 KB. |
| 2.3 Scripts duplicados e Mermaid | Feito (PR #79). Os dois analytics continuam. |
| 2.4 CSS duplicado | Feito (PR #79). Fontes: aberto. |
| 2.5 Imagens da home | Aberto. |
| 2.6 Cache de assets | Aberto. |
| 2.7 Zoom no celular | Feito (PR #79). |

## Diagnóstico medido em 19/12/2026

| Item | Medido |
|---|---|
| URLs no sitemap | 2.646 (2.273 posts) |
| Home | 310.525 bytes de HTML, 23 imagens, 32 links de posts |
| Paginação da home | `/page2`, `/page3` e `/page104` retornam **404** |
| Linha do tempo (`/timeline/`) | 1.887.434 bytes de HTML, 2.385 links |
| Índice de busca (`/assets/js/data/search.json`) | 1.571.086 bytes |
| CSS principal Chirpy | 105.230 bytes, referenciado **duas vezes** na home |
| Scripts duplicados | Buy Me a Coffee carregado 2×; Google Analytics + stats.artesdosul.com ao mesmo tempo |
| Compressão | Brotli ativo na Vercel (home ~16,8 KB comprimida) — o problema não é banda, é parse/DOM e download do índice de busca |
| Cache | `max-age=0, must-revalidate` em tudo, inclusive assets estáticos |

Leitura: a Vercel já comprime bem. O custo real para o leitor é (1) paginação morta,
(2) baixar e parsear 1,57 MB de JSON para buscar, (3) renderizar 1,88 MB de HTML
com 2.385 links na linha do tempo, e (4) scripts de terceiros duplicados.

---

## Parte 1 — Paginação (prioridade máxima, defeito funcional)

### Sintoma
A home gera links `/page2`, `/page3`, …, `/page104`, mas nenhuma dessas rotas
existe no deploy (404 com e sem barra final). 104 páginas para 2.273 posts indica
`paginate` em torno de 22 posts por página — a configuração existe, a geração não.

### Causas prováveis, em ordem de probabilidade (Jekyll + Chirpy + Vercel)

1. **Plugin de paginação ausente ou incompatível.** O Chirpy usa `jekyll-paginate`
   (v1). Se o `Gemfile`/grupo `jekyll_plugins` perdeu o plugin, ou se a Vercel
   builda com Jekyll sem Bundler completo, os links do layout são gerados mas as
   páginas `/pageN` não.
2. **`paginate_path` divergente.** Se `_config.yml` tem algo como
   `paginate_path: "/page:num/"` mas o build gera em outro caminho (ou vice-versa),
   link e arquivo não se encontram.
3. **Página inicial não é `index.html` paginável.** O `jekyll-paginate` v1 só
   pagina a partir de um `index.html` na raiz (não `index.md`). Se a home virou
   Markdown ou foi movida, a paginação para silenciosamente.
4. **Saída do build incompleta no deploy.** Conferir se `_site/page2/index.html`
   existe após `bundle exec jekyll build` local. Se existe local e não na Vercel,
   o problema é o comando de build/output directory da Vercel (ex.: publicando
   a raiz do repo em vez de `_site`, ou build ignorando diretórios `page*`).

### Correção

```yaml
# _config.yml — conferir/ajustar
paginate: 10            # ver nota abaixo sobre reduzir de ~22 para 10
paginate_path: "/page:num/"
```

```ruby
# Gemfile — garantir no grupo de plugins
group :jekyll_plugins do
  gem "jekyll-paginate"
  # ... demais plugins do Chirpy
end
```

- Garantir `index.html` na raiz com `layout: home` (padrão Chirpy).
- Build na Vercel: comando `bundle exec jekyll build`, output `_site`.
  Se o deploy for via GitHub Actions, conferir se o artefato inclui `page*/`.
- Alternativa moderna: migrar para `jekyll-paginate-v2` (permite paginar
  categorias/tags também). Só vale se for mexer nisso de qualquer forma;
  para corrigir rápido, o v1 basta.

### Nota sobre posts por página
Com ~22 por página, a home já nasce com 310 KB e 23 imagens. Reduzir para
**10 por página** corta o HTML da home aproximadamente pela metade, melhora
o LCP e ainda deixa o arquivo navegável (227 páginas). É a maior alavanca
de performance da home sem tocar em tema.

### Teste de aceite
```bash
for p in page2 page3 page50 page104; do
  curl -s -o /dev/null -w "$p %{http_code}\n" https://lawfare-timeline.vercel.app/$p/
done
# esperado: 200 em todas (ajustar o último número ao novo total de páginas)
```
E clicar em "próxima página" na home em janela anônima, desktop e celular.

---

## Parte 2 — Performance

### 2.1 Busca: parar de baixar 1,57 MB para buscar
Hoje o Simple Jekyll Search baixa o `search.json` inteiro (1,57 MB; ~316 KB
comprimido) e busca no navegador. Com 2.273 posts, isso só cresce.

Opções, da mais simples à melhor:
1. **Carregar sob demanda:** só buscar o JSON no primeiro clique/foco no campo
   de busca, não no carregamento da página. Ganho imediato para quem não busca.
2. **Índice enxuto:** gerar o JSON só com título, URL, categoria e data
   (sem excerpt/conteúdo). Deve cair para ~200–300 KB.
3. **Busca por ano/categoria:** fragmentar o índice (`search-2026.json` etc.)
   e carregar o fragmento conforme o filtro.
4. **Pagefind** (recomendado a médio prazo): índice fragmentado gerado no build,
   busca rápida sem baixar o corpus inteiro, feito exatamente para site estático
   grande. Integração: rodar `pagefind --site _site` pós-build e trocar o
   componente de busca.

### 2.2 Linha do tempo: 1,88 MB e 2.385 links numa página só
- Paginar por ano (`/timeline/2026/`, `/timeline/2025/`, …) ou por período,
  com a página atual virando índice de anos com contagem.
- Ou renderização progressiva: HTML inicial com os 100 itens mais recentes e
  carregamento dos demais via JSON fragmentado ao rolar/clicar.
- Meta: nenhuma página acima de ~300 KB de HTML.

### 2.3 Scripts de terceiros duplicados
- Remover uma das duas cargas do Buy Me a Coffee.
- Decidir um analytics só: Google Analytics **ou** stats.artesdosul.com
  (o próprio, coerente com soberania digital). Manter os dois custa
  requisições e privacidade sem ganho.
- Mermaid (biblioteca grande) só carregar em páginas que têm diagrama:
  condicionar o `<script>` a `page.mermaid` no front matter/layout.

### 2.4 CSS e fontes
- Remover a referência duplicada a `jekyll-theme-chirpy.css`.
- Fontes: Lato + Source Sans Pro em vários pesos via Google Fonts.
  Reduzir pesos usados e adicionar `font-display: swap` (o `display=swap`
  já está na URL; conferir se todos os pesos são realmente usados).
  Avaliar self-host das fontes no próprio domínio.

### 2.5 Imagens da home
- 23 imagens na home: garantir `loading="lazy"` em todas abaixo da dobra,
  dimensões (`width`/`height`) para evitar salto de layout, e thumbs
  redimensionadas para o tamanho do card (não a imagem cheia do post).
- Com paginação de 10, caem para ~10 imagens por página.

### 2.6 Cache de assets na Vercel
HTML pode continuar `must-revalidate`, mas CSS/JS/imagens versionados devem
ter cache longo. Exemplo de `vercel.json`:

```json
{
  "headers": [
    {
      "source": "/assets/(.*)",
      "headers": [
        { "key": "Cache-Control", "value": "public, max-age=31536000, immutable" }
      ]
    }
  ]
}
```

Cuidado: `immutable` só é seguro se o nome do arquivo muda quando o conteúdo
muda (hash no nome) ou se você aceita que CSS/JS antigo fique em cache até
1 ano. Sem hash, usar `max-age=86400` (1 dia) como compromisso.

### 2.7 Acessibilidade (rápido, junto no mesmo deploy)
- Trocar `user-scalable=no` do viewport por
  `width=device-width, initial-scale=1, viewport-fit=cover`
  para permitir ampliação no celular.

---

## Ordem de execução sugerida

1. **Paginação** (Parte 1) + reduzir para 10 posts/página. Um deploy.
2. **Limpeza de scripts/CSS duplicados** + Mermaid condicional + viewport. Mesmo deploy ou o seguinte.
3. **Busca sob demanda + índice enxuto.** Deploy pequeno.
4. **Linha do tempo por ano.** Mudança maior de navegação; fazer com calma.
5. **Pagefind + cache de assets.** Quando for mexer no pipeline de build.

## Metas de aceite (medir antes/depois no PageSpeed Insights, mobile)

- Home: HTML < 160 KB; LCP < 2,5 s em 4G simulado; nenhuma requisição de busca antes do clique.
- `/timeline/`: nenhuma página > 300 KB de HTML.
- Paginação: `/page2/` até a última página retornando 200.
- Zero script duplicado no código-fonte da home.

## Fora deste plano (registrado na investigação)
Domínio próprio no lugar do subdomínio `vercel.app`, conferência de fonte
primária linkada nos posts de maior alcance e auditoria completa de
links/SEO/acessibilidade — cada um merece uma passada própria.
