[![GenAI Atlas](cover.svg)](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/)

[中文](README.md) · [Open the atlas](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/) · [Browse the catalog](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/#library) · [Reproduction checklist](guides/reproduce.md)

**GenAI Atlas** connects generative AI papers, conference sessions, researchers and labs. The collection focuses on medical image synthesis, longitudinal radiology reports, diffusion models and flow matching. The interface and reading notes are in Chinese. You can search in English by paper title, author, institution or dataset.

<!-- counts -->
<p align="center"><a href="guides/papers.md"><strong>571</strong> Papers</a>　 · 　<a href="guides/events.md"><strong>356</strong> Conference events</a>　 · 　<a href="guides/people.md"><strong>1,260</strong> Researchers</a>　 · 　<a href="guides/labs.md"><strong>89</strong> Labs and teams</a></p>
<!-- /counts -->

[Explore all seven figures ↗](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/#stats?chart=routes)

## Start with a question

![Reading paths for MRI, longitudinal reports, flow matching and video generation](figures/routes.svg)

**Does a synthesized MRI sequence preserve small lesions?**<br>
[Regression baseline](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/#record/403) → [DiffM4RI](https://github.com/27yw/DiffM4RI) → [D2Diff](https://github.com/sanuwanihewa/D2Diff)

**Does a report describe real changes or copy prior findings?**<br>
[RIHA](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/#record/83) → [STRIVE](https://arxiv.org/abs/2608.24237) → [RACE](https://arxiv.org/abs/2612.19564)

**How do fewer sampling steps affect reconstruction error?**<br>
[DDIM](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/#record/409) → [Flow Matching](https://arxiv.org/abs/2210.02747) → [LIST](https://github.com/Dugehude/LIST)

**How can video editing preserve identity through cuts?**<br>
[ControlNet](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/#record/245) → [FadeMem](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/#record/915) → [MoviEdit](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/#record/922)

## Find code and data

<!-- resources -->
145 papers have a code or project link, 126 link to data, and **81 include both**.
<!-- /resources -->

[Open the filtered catalog](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/#library?type=papers&code=1&dataLink=1) or [browse the resource table](guides/resources.md). A project page may contain only a demo or an announcement. Check the implementation, weights, license and data use agreement before running experiments.

Press **/** to search, or enter a record ID such as `#79`. The CSV export includes all matches in the selected order. Bookmarks stay in the current browser. To search offline, download the repository and open `docs/index.html`.

## Coverage

![Papers and conference events by year](figures/years.svg)

![Papers on the left and conference events on the right for ten conference series](figures/venues.svg)

The survey was compiled on 21 December 2026. Coverage of 2027 is selective. Counts describe this collection only. Conference records include talks, tutorials, workshops, challenges and some agenda summaries. Check names, affiliations and publication details against the original sources.

Please [report corrections](https://github.com/Fire-work-creator/Awesome-Generative-AI-Research/issues) with a record ID and a public source. The repository excludes the original workbook, full-text articles and patient data.
