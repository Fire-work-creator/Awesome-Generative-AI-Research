[![GenAI Atlas](cover.svg)](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/)

[中文](README.md) · [Open the atlas](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/) · [Browse the catalog](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/#library) · [Reproduction checklist](guides/reproduce.md)

**GenAI Atlas** connects generative AI papers, conference sessions, researchers and labs. The collection focuses on medical image synthesis, longitudinal radiology reports, diffusion models and flow matching. The interface and reading notes are in Chinese. You can search in English by paper title, author, institution or dataset.

<!-- counts -->
| [Papers](guides/papers.md) | [Conference events](guides/events.md) | [Researchers](guides/people.md) | [Labs and teams](guides/labs.md) |
| :---: | :---: | :---: | :---: |
| **571** | **356** | **1,260** | **89** |
<!-- /counts -->

## Start with a question

| Research question | Reading path |
|---|---|
| Does a synthesized MRI sequence preserve small lesions? | [Regression baseline](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/#record/403) → [DiffM4RI](https://github.com/27yw/DiffM4RI) → [D2Diff](https://github.com/sanuwanihewa/D2Diff) |
| Does a report describe real changes or copy prior findings? | [RIHA](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/#record/83) → [STRIVE](https://arxiv.org/abs/2608.24237) → [RACE](https://arxiv.org/abs/2612.19564) |
| How do fewer sampling steps affect reconstruction error? | [DDIM](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/#record/409) → [Flow Matching](https://arxiv.org/abs/2210.02747) → [LIST](https://github.com/Dugehude/LIST) |
| How can video editing preserve identity through cuts? | [ControlNet](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/#record/245) → [FadeMem](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/#record/915) → [MoviEdit](https://fire-work-creator.github.io/Awesome-Generative-AI-Research/#record/922) |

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
