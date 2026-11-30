# TODO — USAID Files × Brasil: o que provam e o que não provam

> Abertura: 30/11/2026 · Projeto: República Sequestrada / lawfare-timeline · Licença CC0 1.0
> Objetivo: produzir uma entrada à prova de refutação. O ponto forte é o **financiamento orientado por resultado eleitoral (P05)**, não a tese de inocência.

---

## FASE 0 — Triagem de IDs (antes de tudo)

- [ ] **0.1** Ler `claude.ai-corpus-ids-sync.json` e anotar o próximo ID livre do main track (referência: faixa 1570s).
- [ ] **0.2** Ler `instrucao-claude-ai-ids.md` e conferir se há reservas novas.
- [ ] **0.3** Confirmar que o ID escolhido **não** cai em 1449–1511 (reservado para o batch PCC/Ndrangheta).
- [ ] **0.4** Decidir se haverá entrada temática (T-1xx) e anotar o próximo T livre no sync file.

---

## FASE 1 — Coleta das fontes primárias (urgente: há pedido de remoção)

Os democratas pediram que arquivos fossem retirados do site. Arquivar **antes** de analisar.

- [ ] **1.1** Acessar usaid.gov (seção "USAID Files") e localizar os documentos do Brasil.
- [ ] **1.2** Baixar os PDFs:
  - [ ] "Democratic Openings FY23 Country List" (DevTech Systems; entregue em 22/11/2022; aprovado em 03/01/2023)
  - [ ] Avaliação **pré-eleitoral** do Brasil (previsão de derrota e de recusa em aceitar o resultado; golpe militar "pouco provável")
  - [ ] Memorando de Vera Zakem de 13/12/2022 (briefing da Alphabet ao Departamento de Estado em 07/12/2022; 76 canais)
  - [ ] Memorando da reunião com o YouTube de 20/04/2023
- [ ] **1.3** Baixar a fonte cruzada: Google TAG Bulletin Q4 2022 (a remoção dos 76 canais já era pública ali).
- [ ] **1.4** Para cada arquivo, registrar URL original, data e hora do acesso e hash SHA-256 (`sha256sum arquivo.pdf`).
- [ ] **1.5** Enviar cada URL ao Wayback Machine (web.archive.org/save) e guardar o link do snapshot.
- [ ] **1.6** Se possível, baixar o conjunto completo dos 248 arquivos (necessário para a busca da Fase 2.4).

---

## FASE 2 — Verificação contra o original

- [ ] **2.1** Conferir literalmente no PDF a frase sobre Bolsonaro ter concordado com a transição: página e contexto.
- [ ] **2.2** Conferir o disclaimer da capa ("conteúdo de responsabilidade dos autores"). Isso afeta se o documento pode ser atribuído à USAID ou só à DevTech.
- [ ] **2.3** Conferir a metodologia do ranking: 169 países → 28 analisados → 5 finalistas; Brasil em 1º; critério de "maiores retornos"; frase sobre Lula e a democracia liberal; índice de 0,79 (2015) → 0,51 (2021).
- [ ] **2.4** Buscar no conjunto completo os termos abaixo e registrar cada ocorrência (ou a ausência):
  `Brazil` · `Brasil` · `TSE` · `Superior Electoral` · `Barroso` · `Moraes` · `Fachin` · `STF` · `NetLab` · `Sleeping Giants` · `Lupa` · `Aos Fatos` · `Comprova` · `Bolsonaro` · `Lula`
  ```bash
  for f in *.pdf; do pdftotext "$f" - | grep -inE "TSE|Barroso|Moraes|NetLab|Brazil|Brasil" | sed "s|^|$f: |"; done > ocorrencias-brasil.txt
  ```
- [ ] **2.5** Identificar a data e o autor do documento pré-eleitoral (separar com clareza do relatório de 22/11).
- [ ] **2.6** Comparar o memorando Zakem com o TAG Bulletin: o que é **novo** (o reporte formal ao governo americano) e o que já era público (a remoção).
- [ ] **2.7** Verificar se algum documento mostra a USAID **pedindo ou dirigindo** remoções no Brasil, ou só recebendo relatório.

---

## FASE 3 — Cronologia de controle (contra a leitura de inocência)

Montar a linha do tempo lado a lado: **documentos USAID × autos da AP**.

- [ ] **3.1** 30/10/2022: 2º turno.
- [ ] **3.2** 01/11/2022: reunião sobre alternativa jurídica, seguida da autorização da transição (anúncio de Ciro Nogueira).
- [ ] **3.3** 02/11/2022: vídeo pedindo desbloqueio das estradas.
- [ ] **3.4** **22/11/2022**: entrega do "Democratic Openings" **e**, no mesmo dia, o pedido do PL ao TSE para anular cerca de 250 mil urnas.
- [ ] **3.5** **07/12/2022**: briefing da Alphabet ao Departamento de Estado **e**, no mesmo dia, a reunião da minuta com os comandantes. Registrar a coincidência de data, sem inferir causalidade.
- [ ] **3.6** 13/12/2022: memorando Zakem.
- [ ] **3.7** 03/01/2023: aprovação formal do relatório pela USAID.
- [ ] **3.8** 08/01/2023, depois 20/04/2023: memorando do YouTube ("não conseguiu prever o nível de violência").
- [ ] **3.9** Inserir as declarações de Barroso (maio de 2025, Brazil Week/Lide, Nova York) como evento separado.
- [ ] **3.10** Conclusão da fase: nenhum documento USAID trata de eventos posteriores a 22/11. Deixar isso explícito.

---

## FASE 4 — Classificação evidencial

| Item | Classe | Padrão |
|---|---|---|
| Ranking que põe o Brasil em 1º para financiamento de "democracia" após a vitória de Lula | `ev-confirmed` (após 2.3) | P05 |
| Critério de alocação vinculado a resultado eleitoral | `ev-inference` → campo `analise` | P05 / P11 |
| Briefing da Alphabet com a USAID presente (76 canais) | `ev-confirmed` (após 2.6) | P08 / P10 |
| USAID dirigindo as remoções | sem prova até agora → `lacuna_investigativa` | — |
| Pedido de apoio dos EUA feito por Barroso quando presidia o TSE | `ev-confirmed` (declaração pública dele) | P02 / P03 |
| Vínculo documental entre os USAID Files e o TSE ou Barroso | ausente até agora → `lacuna_investigativa` | — |
| US$ 90 milhões para parceiros no Brasil (Mike Benz) | `ev-alleged` | — |
| Curadoria da divulgação por um ex-funcionário ligado a Benz | `ev-alleged` | — |
| "Os documentos inocentam Bolsonaro" | **não usar** (refutado pela cronologia da Fase 3) | — |

- [ ] **4.1** Atualizar a tabela com o resultado das Fases 2 e 3.
- [ ] **4.2** Definir o `ponto_de_inflexao`: financiamento orientado por resultado eleitoral.

---

## FASE 5 — Produção da entrada JSON

- [ ] **5.1** Abrir `prompt-sistema-lawfare-ai.md` e copiar o schema completo.
- [ ] **5.2** `summary`: apenas fatos `ev-confirmed`, sem adjetivação.
- [ ] **5.3** `analise`: inferências (P05, critério eleitoral, cadeia de reporte), sempre como `ev-inference`.
- [ ] **5.4** Incluir uma seção "O que os documentos NÃO provam" (pré-refutação): inocência, direção das remoções, vínculo com o TSE.
- [ ] **5.5** Preencher `lacuna_investigativa`: TSE/Barroso; direção das remoções; os demais arquivos não divulgados.
- [ ] **5.6** Fontes: PDF primário + no mínimo 2 fontes independentes (o evento tem menos de 90 dias). Sugestão: Gazeta do Povo, Aos Fatos, Brasil Paralelo e Metrópoles, que cobrem espectros diferentes.
- [ ] **5.7** Aplicar as formulações corretas do glossário do projeto. Nenhuma das formulações proibidas.
- [ ] **5.8** Salvar em `_data/todo/` (batch novo).

---

## FASE 6 — Revisão anti-viés

- [ ] **6.1** Teste do espelho: se o mesmo documento favorecesse o outro lado, a classificação seria a mesma?
- [ ] **6.2** Conferir que nenhum `ev-confirmed` saiu de memória do modelo ou de matéria sem lastro primário.
- [ ] **6.3** Conferir que nada foi descartado só por causa do domínio da fonte (vale para Aos Fatos **e** para Brasil Paralelo).
- [ ] **6.4** Releitura final: `summary` e `analise` estão separados?

---

## FASE 7 — Integração e distribuição

- [ ] **7.1** Rodar `merge_todo_pending.py`.
- [ ] **7.2** Atualizar `claude.ai-corpus-ids-sync.json` com o ID usado.
- [ ] **7.3** (Opcional) Artefato HTML na raiz do projeto, no design system de `banco-master-compliance-zero.html`, com a cronologia dupla da Fase 3 como peça central.
- [ ] **7.4** (Opcional) Thread no X: gancho no ranking "Brasil em 1º", seguido da cronologia e da lacuna do TSE, terminando com o link para o corpus.
- [ ] **7.5** Ligar a entrada aos nós existentes: USAID → ONGs → NetLab → TSE.

---

### Pendências de input do Araguaci
- [ ] PDFs da Fase 1.2, anexados na conversa, para que o Claude verifique o texto (Fase 2) e redija o JSON (Fase 5).
