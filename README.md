# Fernando Silva da Luz · Portfolio

**Explore my engineering work in English, French or Brazilian Portuguese.** Start with [the voice system I built for CrimeTrip](https://www.beyondgames.biz/38370/prologue-xr-used-conversational-ai-tech-to-create-the-heist-of-the-century-game/), [my Hermes bug reproduction](https://github.com/NousResearch/hermes-agent/pull/165672#issuecomment-7533973578) or [the AgentFare demo](https://github.com/FernandoSLuz/agentfare#try-it-in-10-seconds). The site also covers computer vision, local inference and Unity projects.

**[Open the portfolio](https://fernandosluz.github.io/)** · [View projects](https://fernandosluz.github.io/#projects) · [Choose a résumé](https://fernandosluz.github.io/#resume)

[![The portfolio opens with an introduction, two links to projects and résumés, and a language switcher in the upper right.](.github/portfolio.png)](https://fernandosluz.github.io/)

## Download a résumé

**Applied AI engineer** · [English](assets/resumes/Fernando_Silva_da_Luz_SoftwareDev_EN.pdf) · [Français](assets/resumes/Fernando_Silva_da_Luz_SoftwareDev_FR.pdf) · [Português](assets/resumes/Fernando_Silva_da_Luz_SoftwareDev_PT-BR.pdf)

**Unity developer** · [English](assets/resumes/Fernando_Silva_da_Luz_UnityDev_EN.pdf) · [Français](assets/resumes/Fernando_Silva_da_Luz_UnityDev_FR.pdf) · [Português](assets/resumes/Fernando_Silva_da_Luz_UnityDev_PT-BR.pdf)

**Game developer** · [English](assets/resumes/Fernando_Silva_da_Luz_GameDev_EN.pdf) · [Français](assets/resumes/Fernando_Silva_da_Luz_GameDev_FR.pdf) · [Português](assets/resumes/Fernando_Silva_da_Luz_GameDev_PT-BR.pdf)

<a href="https://buymeacoffee.com/fernandosluz"><img src=".github/buy-me-a-coffee.png" alt="Buy Me a Coffee" width="154" align="middle"></a>

## Site files

The site runs directly from [index.html](index.html), including the styles, scripts and translations. [generate_resumes.py](generate_resumes.py) produces the nine [résumé PDFs](assets/resumes/). GitHub Pages serves the files as committed. Google Fonts has system font fallbacks.

## Run locally

```bash
python3 -m http.server 8080
```

Open `http://localhost:8080`. The language selector switches between English, French and Brazilian Portuguese, including the page title and description.

## Edit content

- `T.en`, `T.fr` and `T.ptbr` in `index.html` contain the page text and metadata.
- `EXP`, `PROJECTS`, `BARS`, `STACK`, `XR` and `AWARDS` contain the experience, project and skills content. `BARS` lists work areas and supporting technologies; it does not assign numerical proficiency scores.
- `RESUMES` defines the three download cards. `RESUME_LANG` maps the UI languages to the existing PDF filenames.
- `generate_resumes.py` is the source for the nine PDFs. Keep its facts consistent with the site, regenerate the files when the source changes, and inspect the generated documents before publishing.

Keep the existing résumé filenames when replacing a current download so that shared links continue to work. The website and generated PDFs are separate files; updating one does not update the other.

## Content boundaries

- The timeline covers 16 years in technology, including 12 in software development. Computer vision work began in 2020 and LLM work in 2023.
- The completed degree is the B.Sc. in Computer Science from FMU, completed in June 2024. Do not describe the unfinished Game Design studies as a completed degree.
- VEKARRA is in development. Its Steam page is the primary project link; cooperative play is still in development.
- AI-Pulse's current architecture uses local GGUF inference through llama.cpp. Cloud-provider fallback belongs to its earlier 1.x architecture and needs that historical qualification if discussed.
- AgentFare is a CLI for session-log cost analysis and rule-based routing recommendations. Its estimates do not demonstrate answer quality or realized cost savings.
- Describe registration scripts as evaluation work and segmentation as inference using models developed by others. Do not disclose internal product names or unreleased employer features.
- Add metrics, certifications or expertise claims only when they have supporting evidence.

## Publish

The existing site is served at `https://fernandosluz.github.io/` from the `main` branch of `FernandoSLuz/FernandoSLuz.github.io` using GitHub Pages. Its Pages build and deployment workflow is managed by GitHub rather than checked into this repository.

After an approved update reaches `main`, verify the Pages deployment result, the three language views, and all nine PDF URLs. The publishing process serves the committed PDFs; it does not execute `generate_resumes.py`.

## Interaction

The original visual layout, project cards, language selector and Konami-code interaction are retained.
