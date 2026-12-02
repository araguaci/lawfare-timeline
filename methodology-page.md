---
layout: page
title: Metodologia
description: "Framework analítico do Lawfare Timeline: padrões P01–P14, dimensões D00–D12, gravidade G0–G4, schema JSON e protocolo de classificação."
permalink: /methodology.html
---

{% comment %}
Rendered from METHODOLOGY.md on every build, so the page never drifts from the
source. The raw file is still served at /METHODOLOGY.md for tools and LLMs.
{% endcomment %}
{% capture methodology %}{% include_relative METHODOLOGY.md %}{% endcapture %}
{{ methodology | markdownify }}
