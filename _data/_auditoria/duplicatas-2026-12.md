# Fase 5: duplicatas (auditoria Candeia, 2026-12)

Gerado em 2026-12-12. Base: `duplicatas_provaveis` do relatório Candeia (faixas "quase exatos" ≥ 0,98 e "fortes" 0,96–0,98), mais os pares encaminhados pelas fases 3 e 4 (sem cosseno).

**Aplicado em 2026-12-12**, após aprovação: 36 duplicatas marcadas com `meta.duplicata_de` e 7 pares ligados por `connections`. As pendências ficaram sem alteração. O registro está em `fase5-duplicatas-2026-12-12.json`. No site, `_plugins/duplicatas.rb` tira a duplicata das listagens e redireciona a página dela para a original. Os scripts `tools/count_*.py` não contam duplicatas.

## Resumo

| Classificação | Pares |
|---|---|
| duplicata | 36 |
| mesmo evento, ângulos diferentes | 7 |
| eventos distintos | 14 |
| pendência | 4 |

Fichas protegidas (1449–1511) envolvidas: 0.

Regra aplicada: o ID maior recebe `meta.duplicata_de: <ID menor>` e nota em `meta.observacao`. Fontes, padrões e pessoas que só existem no ID maior passam para o menor. Dimensão, gravidade e evidência não se copiam.

## Tabela

| # | Par | cos | Classificação | Títulos | Motivo e ação |
|---|---|---|---|---|---|
| 1 | 1827 / 1970 | 1.000 | duplicata | 1827: Coronel PM descrito por PF como amigo de operadores financeiros do PCC…<br>1970: Coronel PM descrito por PF como amigo de operadores financeiros do PCC… | Fichas idênticas; um único post (id_corpus 1970) serve às duas. Post passa a apontar para 1827. |
| 2 | 456 / 457 | 0.997 | duplicata | 456: Em 12 de junho de 2019, após ação do PT, o STF formou maioria e cancel…<br>457: Em 12 de junho de 2019, após ação do PT, o STF formou maioria e cancel… | Mesmo post exportado em lawfare/ e stf/; mesma fonte. |
| 3 | 426 / 427 | 0.996 | duplicata | 426: Fux revoga auxílio-moradia para juízes após sanção de reajuste para ST…<br>427: Fux revoga auxílio-moradia para juízes após sanção de reajuste para ST… | Idem (lawfare/stf). |
| 4 | 436 / 437 | 0.996 | duplicata | 436: Em 14 de março de 2019, o ministro Dias Toffoli abriu o Inquérito das …<br>437: Em 14 de março de 2019, o ministro Dias Toffoli abriu o Inquérito das … | Idem (lawfare/stf). |
| 5 | 149 / 150 | 0.991 | duplicata | 149: Abuso de Medidas Provisórias no Governo Lula entre 2003 e 2004<br>150: Abuso de Medidas Provisórias no Governo Lula | Mesmo título, descrição e fonte; 149 traz o período. |
| 6 | 526 / 536 | 0.995 | eventos distintos | 526: Determinação de bloqueio de contas de redes sociais de investigados no…<br>536: Determinação de bloqueio internacional de contas de redes sociais de i… | Bloqueio de contas (jul/2020) e bloqueio internacional (30/07/2020) são decisões distintas; fonte compartilhada é matéria-resumo. |
| 7 | 558 / 560 | 0.990 | duplicata | 558: Polícia Procura 21 Criminosos Soltos Por Marco Aurélio<br>560: Polícia Procura 21 Criminosos Soltos Por Decisões De Marco Aurélio | Mesma reportagem (Estadão/Metrópoles 16/10/2020). Data de 558 (14/10) não bate com a URL da fonte (16/10): proposta de corrigir 558 para 2020-10-16. |
| 8 | 824 / 825 | 0.990 | duplicata | 824: The semiconductor crisis could have cost Brazil its democracy. The Bra…<br>825: The semiconductor crisis could have cost Brazil its democracy. The Bra… | Idem (lawfare/stf). |
| 9 | 443 / 444 | 0.989 | duplicata | 443: Em 16 de abril de 2019, o ministro Alexandre de Moraes contrariou Raqu…<br>444: Em 16 de abril de 2019, o ministro Alexandre de Moraes contrariou Raqu… | Idem (lawfare/stf). |
| 10 | 412 / 413 | 0.986 | duplicata | 412: Raquel Dodge entra com ação no STF contra voto impresso em 2018 / VEJA<br>413: Raquel Dodge entra com ação no STF contra voto impresso em 2018 / VEJA | Idem (lawfare/stf). |
| 11 | 569 / 576 | 0.986 | eventos distintos | 569: Em 27 de novembro de 2020, o STF prorrogou por mais 60 dias o inquérit…<br>576: Em 15 de dezembro de 2020, o STF prorrogou por mais 90 dias a ação sob… | Prorrogações diferentes (60 dias em 27/11/2020; 90 dias em 15/12/2020), fontes diferentes. |
| 12 | 846 / 847 | 0.980 | duplicata | 846: Em 04 de julho de 2023, Lula indica Lewandowski, ex-ministro do STF, p…<br>847: Em 04 de julho de 2023, Lula indica Lewandowski, ex-ministro do STF, p… | Idem (lawfare/stf). |
| 13 | 863 / 864 | 0.975 | duplicata | 863: Vaias a Barroso fortalecem o fascismo? A esquerda pequeno burguesa se …<br>864: Vaias a Barroso fortalecem o fascismo? A esquerda pequeno burguesa se … | Idem (lawfare/stf). |
| 14 | 586 / 587 | 0.974 | duplicata | 586: Recebimento de financiamento da Open Society para Instituto Vero<br>587: Recebimento de US$250 mil da Open Society para Instituto Vero | Mesma doação (US$ 250 mil, Open Society ao Instituto Vero, 2021). 586 só tem páginas genéricas de doadores; as fontes da Gazeta do Povo de 587 passam para 586. |
| 15 | 1028 / 1035 | 0.974 | eventos distintos | 1028: Pl Dos Supersalários<br>1035: Supersalários Nos Tces | PL dos supersalários e levantamento sobre TCEs: objetos diferentes. |
| 16 | 536 / 544 | 0.973 | eventos distintos | 536: Determinação de bloqueio internacional de contas de redes sociais de i…<br>544: Remoção de perfis de redes sociais de investigados no inquérito fake n… | Bloqueio internacional (30/07) e remoção de perfis (12/08): decisões distintas. |
| 17 | 415 / 416 | 0.973 | duplicata | 415: FBI expõe ao TSE sua experiência no combate às fake news<br>416: FBI expõe ao TSE sua experiência no combate às fake news | Idem (lawfare/stf). |
| 18 | 448 / 449 | 0.972 | mesmo evento, ângulos diferentes | 448: Stf Licita Lagostas<br>449: Stf Licita Vinhos Premiados | Mesma licitação do STF (abr/2019), um item cada (lagostas, vinhos). Manter e ligar por connections. |
| 19 | 1029 / 1031 | 0.971 | mesmo evento, ângulos diferentes | 1029: Supersalários Acima De R$1 Milhão (28 Casos)<br>1031: Supersalários Entre R$500 Mil E R$1 Milhão (127 Casos) | Faixas diferentes do mesmo levantamento Poder360. Manter e ligar. |
| 20 | 418 / 419 | 0.971 | duplicata | 418: “Enfia essa pergunta na bunda”, diz Gilmar Mendes a repórter. O repórt…<br>419: “Enfia essa pergunta na bunda”, diz Gilmar Mendes a repórter. O repórt… | Idem (lawfare/stf). |
| 21 | 1267 / 1268 | 0.970 | mesmo evento, ângulos diferentes | 1267: Vazatoga2 - Resumo Executivo Crise Institucional e Judicial<br>1268: Vazatoga2 - Resumo Geral Crise Institucional e Judicial | Resumos diferentes do mesmo vazamento (Vazatoga2); textos distintos. Manter e ligar. |
| 22 | 1035 / 1036 | 0.970 | eventos distintos | 1035: Supersalários Nos Tces<br>1036: Supersalários Nos Trfs | TCEs × TRFs, fontes diferentes. |
| 23 | 1637 / 1822 | 0.970 | duplicata | 1637: Flávio Bolsonaro protocola notícia-crime contra Lula no STF por incita…<br>1822: Flávio Bolsonaro protocola notícia-crime contra Lula no STF por ameaça… | Mesma notícia-crime de Flávio Bolsonaro (11/06/2026). Fontes diferentes, todas passam para 1637; P04 de 1822 vai para 1637. |
| 24 | 453 / 454 | 0.969 | duplicata | 453: Em 10 de maio de 2019, a ministra Rosa Weber deu cinco dias para Bolso…<br>454: Em 10 de maio de 2019, a ministra Rosa Weber deu cinco dias para Bolso… | Idem (lawfare/stf). |
| 25 | 861 / 862 | 0.968 | duplicata | 861: Que o STF nos proteja do STF se o caso dos ataques a Moraes virar jogo…<br>862: Que o STF nos proteja do STF se o caso dos ataques a Moraes virar jogo… | Idem (lawfare/stf). |
| 26 | 767 / 777 | 0.968 | eventos distintos | 767: Auxílio-Creche Para Magistrados Tj-Rj<br>777: Auxílio-Alimentação Para Magistrados Tj-Rj | Auxílio-creche × auxílio-alimentação. |
| 27 | 466 / 467 | 0.967 | pendência | 466: Programa de entrevistas UOL e Folha<br>467: Entrevista a Folha e UOL | Gilmar em programa UOL/Folha, 14 e 15/09/2019, sem fonte. Pode ser a mesma entrevista; sem fonte não dá para decidir. |
| 28 | 829 / 830 | 0.967 | duplicata | 829: Moraes manda PF colher depoimento de Monark / Rádio BandNews FM.<br>830: Moraes manda PF colher depoimento de Monark / Rádio BandNews FM. | Idem (lawfare/stf). |
| 29 | 1849 / 1856 | 0.967 | duplicata | 1849: Moraes autoriza busca e apreensão contra fonte de jornalista que inves…<br>1856: Moraes autoriza busca e apreensão contra fonte de jornalista que inves… | Mesma busca contra Raimundo Cutrim (11/08/2026). Fontes diferentes, todas passam para 1849; P02 de 1856 vai para 1849. |
| 30 | 1041 / 1042 | 0.966 | eventos distintos | 1041: Penduricalho Para Alte Esq Celso Luiz Nazareth<br>1042: Penduricalho Para Alte Esq Claudio Portugal Viveiros | Pessoas diferentes (STM). |
| 31 | 1046 / 1047 | 0.965 | eventos distintos | 1046: Penduricalho Para Jose Barroso Filho<br>1047: Penduricalho Para Jose Coelho Ferreira | Pessoas diferentes (STM). |
| 32 | 458 / 459 | 0.965 | duplicata | 458: Em 24 de junho de 2019, o ministro Barroso suspendeu MP de Bolsonaro q…<br>459: Em 24 de junho de 2019, Barroso suspende MP de Bolsonaro sobre demarca… | Mesmo fato e fonte; títulos com redação diferente (lawfare/stf). |
| 33 | 1040 / 1042 | 0.965 | eventos distintos | 1040: Penduricalho Para Artur Vidigal De Oliveira<br>1042: Penduricalho Para Alte Esq Claudio Portugal Viveiros | Pessoas diferentes (STM). |
| 34 | 1265 / 1268 | 0.964 | mesmo evento, ângulos diferentes | 1265: Pontos Centrais Vazatoga2 - Crise Institucional e Judicial<br>1268: Vazatoga2 - Resumo Geral Crise Institucional e Judicial | Resumos diferentes do mesmo vazamento (Vazatoga2). Manter e ligar. |
| 35 | 1042 / 1043 | 0.964 | eventos distintos | 1042: Penduricalho Para Alte Esq Claudio Portugal Viveiros<br>1043: Penduricalho Para Alte Esq Leonardo Puntel | Pessoas diferentes (STM). |
| 36 | 1031 / 1056 | 0.964 | mesmo evento, ângulos diferentes | 1031: Supersalários Entre R$500 Mil E R$1 Milhão (127 Casos)<br>1056: Supersalários Acima De R$100 Mil (63.816 Casos) | Faixas diferentes do mesmo levantamento Poder360. Manter e ligar. |
| 37 | 826 / 827 | 0.963 | duplicata | 826: Em 15 de junho de 2023, Barroso, do STF, extingue pena do ex-deputado …<br>827: Em 15 de junho de 2023, Barroso, do STF, extingue pena do ex-deputado … | Idem (lawfare/stf). A descrição escrita na fase 3 está em 827 e passa para 826. |
| 38 | 839 / 840 | 0.963 | duplicata | 839: STF anula condenação da Petrobras em ação trabalhista bilionária.<br>840: STF anula condenação da Petrobras em ação trabalhista bilionária. | Idem (lawfare/stf). |
| 39 | 1040 / 1047 | 0.962 | eventos distintos | 1040: Penduricalho Para Artur Vidigal De Oliveira<br>1047: Penduricalho Para Jose Coelho Ferreira | Pessoas diferentes (STM). |
| 40 | 1050 / 1051 | 0.962 | eventos distintos | 1050: Penduricalho Para Ten Brig Ar Carlos Augusto Amaral Oliveira<br>1051: Penduricalho Para Ten Brig Ar Carlos Vuyk De Aquino | Pessoas diferentes (STM). |
| 41 | 1050 / 1052 | 0.961 | eventos distintos | 1050: Penduricalho Para Ten Brig Ar Carlos Augusto Amaral Oliveira<br>1052: Penduricalho Para Ten Brig Ar Francisco Joseli Parente Camelo | Pessoas diferentes (STM). |
| 42 | 1638 / 1823 | 0.961 | duplicata | 1638: Lula repete referência a enforcamento de 'traidores' mirando Flávio Bo…<br>1823: Lula repete fala sobre "traidor era enforcado" na convenção do PDT, mi… | Mesma fala de Lula na convenção do PDT (20/07/2026). Fontes únicas e P04 passam para 1638. D10/G4 de 1823 × D12/G3 de 1638: dimensão e gravidade não se copiam (pendência). |
| 43 | 887 / 888 | 0.961 | mesmo evento, ângulos diferentes | 887: Governo Compra Cama De Luxo Para Alvorada<br>888: Governo Compra Sofá De Luxo Para Alvorada | Mesma compra (cama e sofá do Alvorada, mesma matéria da CNN). Manter e ligar. |
| 44 | 708 / 709 | 0.961 | duplicata | 708: Diretor da CIA teria alertado governo Bolsonaro a não questionar eleiç…<br>709: Diretor da CIA teria alertado governo Bolsonaro a não questionar eleiç… | Idem (lawfare/stf). A descrição escrita na fase 3 está em 709 e passa para 708. |
| 45 | 259 / 261 | 0.961 | pendência | 259: CPI da Crise Aérea<br>261: CPI do Apagão Aéreo | CPI da Crise Aérea × CPI do Apagão Aéreo (2007). Houve CPIs na Câmara e no Senado; a única fonte é compilação e não distingue. Para revisar. |
| 46 | 836 / 837 | 0.961 | duplicata | 836: PCC investe na formação de candidatos de concursos para juízes e promo…<br>837: PCC investe na formação de candidatos de concursos para juízes e promo… | Idem (lawfare/stf). |
| 47 | 1206 / 1207 | 0.960 | duplicata | 1206: Alexandre de Moraes - Aplicar sanções dos EUA aqui é ilegal; bancos po…<br>1207: Alexandre de Moraes - Bancos que acatarem sanções dos EUA arriscam pun… | Mesma declaração de Moraes sobre bancos e sanções (CBN, ago/2025). Fonte DW de 1207 passa para 1206. A data 2025-08-01 diverge da fonte (20/08): pendência. |
| 48 | 765 / 878 | — | duplicata | 765: Busca contra Carlos Bolsonaro na Operação Vigilância Aproximada (Abin …<br>878: Busca contra Carlos Bolsonaro por Abin paralela | Decidido na fase 4: mesma busca contra Carlos Bolsonaro (29/01/2024). A data de 878 (18/10/2023) não tem fonte. |
| 49 | 765 / 904 | — | duplicata | 765: Busca contra Carlos Bolsonaro na Operação Vigilância Aproximada (Abin …<br>904: Busca contra Carlos Bolsonaro por Abin paralela | Idem (data de 904, 18/01/2024, sem fonte). |
| 50 | 815 / 906 | — | duplicata | 815: Busca contra o general Augusto Heleno na Operação Tempus Veritatis (tr…<br>906: Busca contra general Augusto Heleno por Abin paralela | Decidido na fase 4: mesma busca contra Heleno (08/02/2024). |
| 51 | 815 / 882 | — | mesmo evento, ângulos diferentes | 815: Busca contra o general Augusto Heleno na Operação Tempus Veritatis (tr…<br>882: Busca contra militares na Operação Tempus Veritatis (trama golpista) | Mesma operação (Tempus Veritatis): Heleno × grupo de militares. Manter e ligar (fase 4). |
| 52 | 882 / 1095 | — | pendência | 882: Busca contra militares na Operação Tempus Veritatis (trama golpista)<br>1095: Busca contra militares por suposta trama golpista | 1095 (06/02/2025, sem fonte) pode ser 882 com data errada. Sem fonte, não se marca (fase 4). |
| 53 | 84 / 87 | — | duplicata | 84: Escândalo do Proer<br>87: Escândalo do Proer | Proer. 87 traz a data de nov/1995, que a descrição de 84 confirma ('implementado em novembro de 1995'); proposta de corrigir 84 para 1995-11-01. A fonte conversaafiada de 87 passa para 84. |
| 54 | 146 / 158 | — | duplicata | 146: Escândalo do Proprinoduto<br>158: Escândalo do Proprinoduto | Propinoduto (descoberto em 2002, segundo a própria descrição); a data 2003 de 158 está errada. |
| 55 | 230 / 262 | — | duplicata | 230: Crise no Setor Aéreo<br>262: Crise no Setor Aéreo Brasileiro | Apagão aéreo de 2006; mesmas fontes. |
| 56 | 357 / 370 | — | duplicata | 357: Operação Zelotes<br>370: Operação Zelotes | Operação Zelotes, deflagrada em 2015 (descrição); a data 2016 de 370 não tem apoio. |
| 57 | 183 / 314 | — | pendência | 183: Escândalo do Ministério do Trabalho<br>314: Escândalo do Ministério do Trabalho | Mesmo título e descrição genérica, anos 2004 × 2011; fonte de compilação. Sem fonte não se sabe se são dois escândalos. Para revisar. |
| 58 | 411 / 429 | — | eventos distintos | 411: Gastos Com Mercado Gourmet La Palma Temer<br>429: Gastos Com Mercado Gourmet La Palma | Valores e governos diferentes (Temer, R$ 492 mil × Bolsonaro, R$ 680 mil, segundo os corpos dos posts). |
| 59 | 283 / 284 | 0.936 | duplicata | 283: Escândalo dos Grampos na Abin<br>284: Escândalo dos Grampos | Mesmo fato e mesmas fontes (fase 3). |
| 60 | 849 / 850 | 0.948 | duplicata | 849: Em 12 de julho de 2023, Nós derrotamos o bolsonarismo, diz Barroso em …<br>850: Em 12 de julho de 2023, Nós derrotamos o bolsonarismo, diz Barroso em … | Idem (lawfare/stf). |
| 61 | 445 / 446 | — | duplicata | 445: Ministro do STF manda bloquear redes sociais de general e outros inves…<br>446: Ministro do STF manda bloquear redes sociais de general e outros inves… | Idem (lawfare/stf). |

## Faixa "para revisar" (0,93–0,96)

O relatório Candeia lista 208 pares nessa faixa. Ficam fora desta fase, por instrução, e não foram classificados.

