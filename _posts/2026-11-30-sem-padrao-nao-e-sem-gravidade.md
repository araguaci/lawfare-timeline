---
title: "Sem padrão não é sem gravidade: 989 fatos que não repetem um mecanismo, e o que eles atingem"
description: "Metade do corpus não aciona nenhum dos 14 padrões sistêmicos. Isso não diz nada sobre o tamanho do dano. A metodologia ganha dois eixos: a dimensão atingida (D00–D12) e a gravidade (G0–G4), e passa a medir quais fatos graves estão com a prova mais frágil."
date: 2026-11-30T12:00:00.000Z
image:
  path: "/assets/img/og-sem-padrao-gravidade.webp"
  alt: "Matriz dimensão × gravidade das 989 entradas sem padrão: 10 críticas (G1), 216 graves (G2) e 147 na fila de resgate de fontes"
tags: [metodologia, sem-padrao, gravidade, censura, soberania, venda-de-sentencas, governo-por-liminar, impunidade, crime-organizado, vigilancia, fontes, preservacao-de-evidencias]
categories: estudos
mermaid: false
pin: false
---

- &nbsp;
{:toc .large-only}

O catálogo de [padrões sistêmicos](/posts/padroes-sistemicos/) responde a uma pergunta: que mecanismo se repete? Anulação por defeito processual, investigador que vira alvo, liminar monocrática em plantão, porta giratória, espionagem de Estado. São catorze, e cada um exige três casos independentes com o mesmo mecanismo antes de ganhar código.

Quando uma entrada não repete nenhum deles, ela recebe a tag `sem-padrao`. Em 30/11/2026 eram **989 das 1.934 entradas**, pouco mais da metade do corpus.

O rótulo foi criado para separar "examinada e sem padrão" de "ainda não examinada". Mas ele passou a ser lido de outro jeito, como se fosse uma categoria de fatos menores. Não é. Estão ali a venda de sentenças em pelo menos catorze tribunais, os cerca de 46 mil sites bloqueados na internet brasileira, a maior parte sob sigilo, a decisão do STF que mudou a responsabilidade das redes pelo que circula nelas, a tarifa de 50% dos Estados Unidos sobre produtos brasileiros e a soltura de chefes do PCC. Nenhum desses fatos repete um mecanismo catalogado, e todos atingem alguma coisa.

Faltava dizer o quê, e quanto.

> **O que este texto acrescenta à metodologia.** A versão 2.7 do [METHODOLOGY.md](https://github.com/araguaci/lawfare-timeline/blob/main/METHODOLOGY.md) (§7c) cria dois eixos independentes dos padrões, a **dimensão** e a **gravidade**, e uma medida do **estado da documentação** de cada entrada. A primeira rodada cobriu as 989 entradas `sem-padrao`. Cada decisão, com a nota de cada critério e o motivo, está em `_data/classificacao-padroes/sem-padrao-dimensoes-2026-11-30.json`.

---

## Quatro perguntas diferentes

Uma entrada do corpus agora pode ser lida por quatro eixos:

| Eixo | Pergunta | Exemplo |
|---|---|---|
| **Padrão** (P01–P14) | Que mecanismo se repete? | P03: liminar monocrática que bloqueia investigação |
| **Dimensão** (D00–D12) | Que bem institucional o fato atinge? | D03: a integridade da própria decisão judicial |
| **Gravidade** (G0–G4) | De que tamanho é o efeito? | G1: atinge o país inteiro e segue sem correção |
| **Documentação** | Com que prova o fato está registrado? | Fonte própria, fonte fraca ou nenhuma fonte |

Os eixos não se substituem. Um fato pode ser gravíssimo e não repetir mecanismo nenhum. Outro pode repetir um padrão e ter efeito pequeno. E um fato grave registrado só com o link de uma lista de escândalos está a um 404 de desaparecer.

---

## As treze dimensões

A lista partiu do que aparece nas próprias entradas sem padrão e do que motivou o catálogo: censura, soberania, venda de sentenças, desvio, governo por liminar, financiamento externo de ONGs, favorecimento de criminosos, captura de influenciadores e artistas, promessas descumpridas, vigilância, punição seletiva.

| Código | Dimensão | Entradas | Exemplos no corpus |
|---|---|---|---|
| D01 | Censura e controle da informação | 40 | ~46 mil sites bloqueados (1590–1593); responsabilidade das redes no STF (1156); censura de documentário (1181) |
| D02 | Soberania e interferência externa | 163 | Tarifa de 50% (1232); controle chinês de portos e minerais (1731, 1750); USAID e ONGs nas eleições (1092) |
| D03 | Mercado de decisões judiciais | 54 | Rede no STJ (898); Sisamnes (1077); Faroeste (432); Hurricane (270) |
| D04 | Separação de poderes e governo por liminar | 107 | STF suspende atos do Executivo (2019–2021); abuso de medidas provisórias (82); recado do comandante do Exército ao STF (1974) |
| D05 | Desvio e corrupção | 106 | Escândalos de 1981 a 2025; Carne Fraca (392); Patmos (399) |
| D06 | Privilégio e gasto perdulário | 60 | Lagostas e vinhos no STF (448, 449); jatos da FAB (1318); R$ 1,7 bilhão em viagens (1237) |
| D07 | Crime organizado e leniência penal | 81 | 18 mil habeas corpus no STJ em 2024 (1017); ADPF 635 no Rio (930); soltura de chefes do PCC (883) |
| D08 | Seletividade penal e persecução política | 98 | Medidas do 8 de janeiro; AP 2668 (1977); inocentes sem indenização (1512, 1836) |
| D09 | Vigilância e dados pessoais | 19 | Monitoramento do Pix (768); "ronda virtual" (1851); videomonitoramento chinês no Rio (1761) |
| D10 | Captura do ecossistema de opinião | 18 | Influenciadores, artistas e ONGs nas campanhas de 2022 (732, 735, 741) |
| D11 | Mandato e representação | 13 | Compra de votos da reeleição (93); taxa das blusinhas (1081) |
| D12 | Imparcialidade e decoro de autoridades | 171 | Falas partidárias de ministros do STF; jantares com partes |
| D00 | Outras dimensões e contexto | 116 | Operação Contenção, com 121 mortos (1314); garimpo; sínteses e análises |

Uma entrada recebe até duas dimensões; a soma passa de 989 por isso.

**D08 não é veredito.** A dimensão reúne toda medida penal ou investigativa contra ator político, de qualquer campo, e os casos em que o sistema trata pessoas em situação igual de forma diferente. A busca contra um opositor entra em D08 sem que a entrada afirme que a busca foi injusta. A seletividade, quando existe, aparece no conjunto: quem é alvo, quem é solto, quem é indenizado. O caso Biazucci mostra o contraste. O inocente preso 210 dias teve a indenização negada pelo STJ e o Estado cobrou dele R$ 478,9 mil em honorários (1512). Duas juízas que foram ao aeroporto errado e perderam um voo de lazer receberam R$ 74 mil da companhia aérea (1835).

---

## A régua da gravidade

A nota soma quatro critérios, de 0 a 2 cada:

| Critério | 0 | 1 | 2 |
|---|---|---|---|
| **Alcance** | Uma pessoa, ou ato simbólico | Grupo, setor, uma instituição ou um estado | O país inteiro, ou direito de uma coletividade |
| **Nível do agente** | Particular, facção, agente local | Órgão estadual, tribunal de segunda instância, Forças Armadas | Presidência, ministros, STF e tribunais superiores, cúpula do Congresso, governo estrangeiro |
| **Efeito material** | Nenhum (fala, encontro) | Limitado ou reversível | Prisão, mortes, perda pública relevante, sanção ao país, direito suprimido em massa |
| **Correção** | Corrigido | Em curso ou sem informação | Consolidado sem correção, ou vetor bloqueado |

Soma de 7 ou 8 é **G1 (crítico)**; 5 ou 6, **G2 (grave)**; 3 ou 4, **G3 (moderado)**; até 2, **G4 (registro)**. **G0** marca o que não é dano a graduar: sínteses, opinião de terceiros, atos que corrigem.

Três regras evitam que a régua engane:

1. **Ato simbólico é registro.** Alcance zero e efeito zero dão G4, seja quem for o autor. Uma fala do presidente ou de um ministro, sozinha, não pesa como uma prisão. O peso de cem falas aparece na contagem da dimensão.
2. **Gravidade é magnitude, não mérito.** A condenação de um ex-presidente e de generais na AP 2668 é G1 pelo tamanho do efeito institucional. A nota não diz se a condenação é justa.
3. **Correção baixa a nota.** A venda de sentença que terminou em condenação fica abaixo da que segue sem desfecho. O eixo mede o que o sistema deixou de corrigir.

---

## O que a primeira rodada mostra

| Dimensão | G1 | G2 | G3 | G4 | G0 |
|---|---|---|---|---|---|
| D01 · censura | 3 | 6 | 14 | 9 | 8 |
| D02 · soberania | 1 | 32 | 81 | 39 | 10 |
| D03 · mercado de decisões | 2 | 50 | 2 | 0 | 0 |
| D04 · governo por liminar | 3 | 51 | 3 | 45 | 5 |
| D05 · desvio e corrupção | 0 | 22 | 77 | 0 | 7 |
| D06 · privilégio e gasto | 0 | 6 | 50 | 0 | 4 |
| D07 · crime organizado | 1 | 22 | 29 | 0 | 29 |
| D08 · seletividade e persecução | 1 | 24 | 62 | 3 | 8 |
| D09 · vigilância | 0 | 7 | 11 | 0 | 1 |
| D10 · ecossistema de opinião | 0 | 0 | 14 | 4 | 0 |
| D11 · mandato | 1 | 6 | 4 | 0 | 2 |
| D12 · imparcialidade e decoro | 0 | 1 | 49 | 121 | 0 |
| D00 · outras e contexto | 0 | 7 | 25 | 4 | 80 |

No total, por entrada: **10 G1, 216 G2, 385 G3, 225 G4 e 153 G0.**

### Os dez fatos críticos

- A rede de venda de sentenças nos gabinetes do STJ (898) e a Operação Sisamnes (1077).
- O estudo dos cerca de 46 mil sites bloqueados, a maioria sob sigilo (1590), e o dano colateral potencial a 250 milhões de domínios (1591).
- A decisão do STF sobre a responsabilidade das redes sociais, que redefine o que pode circular no país (1156).
- A tarifa de 50% dos Estados Unidos sobre produtos brasileiros (1232).
- A compra de votos para a emenda da reeleição, em 1997, sem punição (93).
- O crescimento do crime organizado no Rio após a ADPF 635 (930).
- O recado do comandante do Exército ao STF na véspera do habeas corpus de Lula, em 2018, sem consequência (1974).
- A condenação de um ex-presidente, três generais e um almirante na AP 2668 (1977).

### Venda de sentença: quase nada fecha

Das 54 entradas de D03, 52 são G1 ou G2. Só duas registram condenação. Na maioria, o desfecho não aparece na entrada ou é a aposentadoria compulsória, a punição máxima da magistratura, que mantém os vencimentos (1004, 1176, 1008). O mercado aparece, entre outros, no TJ-BA, no TJ-CE, no TJ-MS, no TJ-MT, no TJ-SP, no TJ-MA, na Justiça da Paraíba, no TRF-3, no TRF-5 e no STJ, com advogados, lobistas e filhos de magistrados como intermediários. A metodologia já lista "venda de decisão judicial" como candidato a padrão sem código. D03 é onde procurar as três âncoras.

### Governo por liminar: o peso está no volume

D04 tem 107 entradas. Das 104 em que é a dimensão principal, 95 são de 2019 a 2021. Há dois grupos bem separados. Cinquenta e uma são G2: o STF suspende medida provisória, decreto ou veto, transfere competência aos estados, manda instalar CPI, autoriza estado a parar de pagar a dívida com a União. Outras 45 são G4: o ministro dá prazo de cinco dias para o presidente explicar uma fala. Cada prazo, sozinho, é registro. Quarenta e cinco em três anos são outra coisa, e é por isso que a régua trata o ato isolado como G4 e deixa o volume para a contagem.

A concentração em 2019–2021 tem uma causa conhecida: o corpus incorporou uma compilação das decisões do STF sobre o governo daquele período. Não há compilação equivalente para outros governos. O número mostra o que foi registrado, não que o fenômeno só existiu nesses anos.

### A maior dimensão é a menos grave

D12 é a maior, com 171 entradas, e 121 delas são G4: falas, entrevistas, palestras. O que a tira do registro é o conteúdo partidário na boca de quem julga ("nós derrotamos o bolsonarismo", 849) e o encontro reservado de ministro com as partes (933, 1203, 1545). Esses são G3. Contar falas é fácil, por isso a dimensão é grande. Medir o efeito delas é outra coisa.

### Onde o corpus é fraco, e não o fenômeno

D09 (vigilância), D10 (ecossistema de opinião) e D11 (mandato) somam 50 entradas. Nenhuma entrada do corpus trata de uso da base biométrica. As de influenciadores e artistas registram mobilização em campanha, não pagamento documentado; o contrato de publicidade ligado à Secom (1773) está entre as entradas com padrão. Nenhuma registra uma promessa de campanha e o seu descumprimento, os dois com fonte. As dimensões existem. O que falta é registro com prova. Esses são os vazios que a próxima varredura precisa cobrir. Sem fonte, não entram.

---

## A fila de resgate

Esta é a parte que mais importa para quem acompanha o catálogo há anos. Notícias saem do ar, páginas oficiais mudam de endereço, operações somem dos arquivos dos jornais. Uma entrada que guardou só o link, e não o conteúdo, perde a prova quando o link morre.

O estado da documentação agora é medido, não presumido. A ferramenta `tools/count_dimensions.py` separa três situações:

- **Fonte própria:** ao menos uma URL específica do fato e uma descrição que se sustenta sozinha.
- **Fonte fraca:** só links de compilação (listas de escândalos, linhas do tempo citadas por dezenas de entradas) ou descrição curta, às vezes só o nome do arquivo de origem.
- **Sem fonte:** nenhuma URL.

| Gravidade | Fonte própria | Fonte fraca | Sem fonte |
|---|---|---|---|
| G1 | 6 | 2 | 2 |
| G2 | 73 | 106 | 37 |
| G3 | 107 | 244 | 34 |
| G4 | 54 | 101 | 70 |
| G0 | 75 | 52 | 26 |

**147 entradas G1 ou G2 estão sem fonte própria.** É a fila de resgate: os fatos mais graves com a prova mais frágil. Ela começa pela venda de sentenças no STJ (898) e pela Operação Sisamnes (1077), que não têm nenhuma URL registrada, e segue pela liquidação do Econômico e do Nacional, pelo caso Bamerindus, por magistrados acusados de cobrar por decisões, pela Faroeste e pelo bunker de R$ 51 milhões.

Uma única reportagem que lista "13 escândalos do PT no poder" é citada como fonte por 144 entradas do corpus, datadas de 2001 a 2012, inclusive fatos anteriores ao governo do PT. Uma matéria de 2010 sobre carros do TST serve de fonte para doze gastos de luxo de órgãos diferentes, de 2000 a 2010. Essas entradas não são falsas, mas a prova delas é uma lista, e listas não demonstram o fato.

O trabalho de resgate é este, por ordem da fila:

1. achar a fonte primária (decisão, denúncia, nota oficial) ou a reportagem original;
2. arquivar a página (Wayback Machine, archive.today) e registrar o link arquivado ao lado do original;
3. reescrever a descrição para que ela se sustente sem o link;
4. rodar de novo a contagem.

Quando um fato tiver existido mas não houver mais como prová-lo, a entrada diz isso. Não se completa com suposição.

---

## O que vem depois

- **Aplicar dimensão e gravidade às 945 entradas com padrão.** Só então dá para comparar, por exemplo, quanto da censura do corpus repete um mecanismo e quanto não.
- **Trabalhar a fila de resgate**, começando pelos 10 G1 e pelas 37 entradas G2 sem nenhuma fonte.
- **Procurar âncoras em D03 e D04.** São os dois candidatos sem código mais próximos de virar padrão.
- **Medir o 404.** Testar as URLs do corpus e registrar quantas já não respondem. Hoje sabemos quantas entradas dependem de lista; não sabemos quantas já perderam a fonte.

---

*Registro da rodada: `_data/classificacao-padroes/sem-padrao-dimensoes-2026-11-30.json` (dimensão, grau, nota de cada critério e motivo de cada uma das 989 entradas).*  
*Contagem: `python tools/count_dimensions.py --markdown`; fila de resgate: `--fila N`.*  
*Referência canônica: [METHODOLOGY.md](https://github.com/araguaci/lawfare-timeline/blob/main/METHODOLOGY.md) v2.7, §7c. CC0 1.0 Universal — Domínio Público.*
