#!/usr/bin/env python3
"""Generate nine two-page public resumes from one multilingual factual source.

Run with Python 3 and ReportLab. Output names remain stable for existing links.
Historical application-specific resumes are maintained outside this repository.
"""

from html import escape
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    HRFlowable, KeepTogether, PageBreak, Paragraph, SimpleDocTemplate, Spacer,
)


ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "assets" / "resumes"
ROLES = ("GameDev", "UnityDev", "SoftwareDev")
LANGS = {"EN": "en", "FR": "fr", "PT-BR": "ptbr"}
NAME = "Fernando Silva da Luz"
BLUE = colors.HexColor("#2c5aa0")
INK = colors.HexColor("#1a1a1a")
MUTED = colors.HexColor("#555555")

# Keep specialized tenure separate from total years in technology.
TITLES = {
    "GameDev": {
        "en": "Senior Software Engineer | Game Development",
        "fr": "Développeur logiciel senior | Développement de jeux",
        "ptbr": "Desenvolvedor de Software Sênior | Jogos"
    },
    "UnityDev": {
        "en": "Senior Software Engineer | Unity & Interactive Applications",
        "fr": "Développeur logiciel senior | Unity et applications interactives",
        "ptbr": "Desenvolvedor de Software Sênior | Unity e Aplicações Interativas"
    },
    "SoftwareDev": {
        "en": "Senior Applied AI Engineer | LLM Infrastructure and Agent Orchestration",
        "fr": "Développeur senior en IA appliquée | Infrastructure de LLM et orchestration",
        "ptbr": "Engenheiro Sênior de IA Aplicada | Infraestrutura de LLMs e Orquestração"
    }
}

PROFILES = {
    "GameDev": {
        "en": "I took CrimeTrip from prototype to release on iOS and Android. I built the voice interactions that let players question characters in real time. I also build branching narratives, turn-based combat systems and tools in Unity. I have 16 years in technology, 12 as a software developer.",
        "fr": "J’ai mené CrimeTrip du prototype au lancement sur iOS et Android. J’ai développé le système vocal qui permet aux joueurs d’interroger les personnages en temps réel. Je crée aussi des récits à embranchements, des combats au tour par tour et des outils sous Unity. Je travaille en technologie depuis 16 ans, dont 12 en développement logiciel.",
        "ptbr": "Levei o CrimeTrip do protótipo ao lançamento para iOS e Android. Desenvolvi as interações de voz que permitem interrogar personagens em tempo real. Também crio narrativas ramificadas, sistemas de combate por turnos e ferramentas em Unity. Tenho 16 anos em tecnologia, 12 como desenvolvedor de software."
    },
    "UnityDev": {
        "en": "I build Unity applications that connect C# clients to Python services. I shipped CrimeTrip on iOS and Android, built interactive experiences for events and developed a Unity bridge for a React Native capture application. I have 16 years in technology, 12 as a software developer.",
        "fr": "Je développe des applications Unity qui relient des clients C# à des services Python. J’ai lancé CrimeTrip sur iOS et Android, créé des expériences interactives pour des événements et intégré Unity à une application de capture React Native. Je travaille en technologie depuis 16 ans, dont 12 en développement logiciel.",
        "ptbr": "Desenvolvo aplicações em Unity que conectam clientes C# a serviços em Python. Lancei o CrimeTrip para iOS e Android, criei experiências interativas para eventos e integrei o Unity a um aplicativo de captura em React Native. Tenho 16 anos em tecnologia, 12 como desenvolvedor de software."
    },
    "SoftwareDev": {
        "en": "I operate 16 scheduled agents with human review checkpoints and serve local models with vLLM on NVIDIA GB10. I built an MCP server with 15 tools and a Python CLI for estimating agent costs. I have 16 years in technology, 12 as a software developer.",
        "fr": "Je gère 16 agents à exécution planifiée avec validation humaine et je déploie des modèles en local avec vLLM sur NVIDIA GB10. J’ai créé un serveur MCP avec 15 outils et un outil Python pour estimer le coût des agents. Je travaille en technologie depuis 16 ans, dont 12 en développement logiciel.",
        "ptbr": "Mantenho 16 agentes com execução agendada e revisão humana e sirvo modelos locais com vLLM em uma NVIDIA GB10. Criei um servidor MCP com 15 ferramentas e uma CLI em Python para estimar o custo dos agentes. Tenho 16 anos em tecnologia, 12 deles como desenvolvedor de software."
    }
}

LABELS = {
    "en": {
        "profile": "PROFILE",
        "experience": "PROFESSIONAL EXPERIENCE",
        "projects": "SELECTED PROJECTS",
        "skills": "TECHNICAL SKILLS",
        "additional": "ADDITIONAL EXPERIENCE",
        "education": "EDUCATION",
        "languages": "LANGUAGES",
        "continued": "Selected work and technical profile",
        "earlier": "Earlier roles"
    },
    "fr": {
        "profile": "PROFIL",
        "experience": "EXPÉRIENCE PROFESSIONNELLE",
        "projects": "PROJETS SÉLECTIONNÉS",
        "skills": "COMPÉTENCES TECHNIQUES",
        "additional": "AUTRES EXPÉRIENCES",
        "education": "FORMATION",
        "languages": "LANGUES",
        "continued": "Projets et profil technique",
        "earlier": "Postes antérieurs"
    },
    "ptbr": {
        "profile": "PERFIL",
        "experience": "EXPERIÊNCIA PROFISSIONAL",
        "projects": "PROJETOS SELECIONADOS",
        "skills": "COMPETÊNCIAS TÉCNICAS",
        "additional": "EXPERIÊNCIA ADICIONAL",
        "education": "FORMAÇÃO",
        "languages": "IDIOMAS",
        "continued": "Projetos e perfil técnico",
        "earlier": "Cargos anteriores"
    }
}

# The new details below are supplied by the user. No accuracy, scale or impact
# metrics are inferred. Medical work is described without confidential features.
EXPERIENCE = {
    "en": [
        {"company": "Zimmer Biomet / Orthosoft", "title": "Senior Software Developer", "dates": "Aug 2023 - Present", "bullets": [
            "Develop C++17/Qt medical applications for robotic-assisted surgery, contributing to medical image processing and reconstruction workflows.",
            "Evaluate spatial registration methods through custom scripts and established libraries; work with VTK, ITK, Python, CMake and Conan.",
            "Contribute to backend integration of segmentation-model inference using models developed by other specialists; implement GitLab CI automation for inference runs and validation-data collection.",
            "Previously developed mixed-reality prototypes with Unity and HoloLens 2.",
        ]},
        {"company": "Prologue AI", "title": "Senior Software / Unity Developer", "dates": "Jun 2022 - Jul 2023", "bullets": [
            "Took CrimeTrip from prototype to release on Android and iOS. The app reached 10,000+ installs.",
            "Built and shipped a voice-based character interrogation feature integrating speech recognition, OpenAI API responses and ElevenLabs speech synthesis.",
            "Configured 15 voice profiles. Added output checks, retry limits and cost monitoring after a spike in token use.",
            "Built backend services with FastAPI, Azure Functions and PlayFab, integrated with a modular, event-driven Unity client using HTTP and WebSocket communication.",
        ]},
        {"company": "BairesDev", "title": "Software Engineer, Computer Vision", "dates": "Aug 2020 - Dec 2021", "bullets": [
            "Built production Python computer-vision workflows for annotation, augmentation, model training, retraining and inference, using Detectron2, OpenCV and TensorFlow.",
            "Combined 2D detections, 3D point-cloud data and camera geometry to estimate window dimensions and area from building-facade captures.",
            "Implemented capture-quality checks and coordinated image collection with the client and external contributors; built capture/detection interfaces and a Unity-React Native bridge.",
        ]},
    ],
    "fr": [
        {"company": "Zimmer Biomet / Orthosoft", "title": "Développeur logiciel senior", "dates": "août 2023 - Présent", "bullets": [
            "Développement d'applications médicales C++17/Qt pour la chirurgie assistée par robot, avec contribution au traitement et à la reconstruction d'images médicales.",
            "Évaluation de méthodes de recalage spatial à l'aide de scripts et de bibliothèques existantes; utilisation de VTK, ITK, Python, CMake et Conan.",
            "Contribution à l'intégration backend de l'inférence de modèles de segmentation développés par d'autres spécialistes; automatisation GitLab CI des inférences et de la collecte de données de validation.",
            "Développement antérieur de prototypes de réalité mixte avec Unity et HoloLens 2.",
        ]},
        {"company": "Prologue AI", "title": "Développeur logiciel / Unity senior", "dates": "juin 2022 - juil. 2023", "bullets": [
            "J’ai mené CrimeTrip du prototype au lancement sur Android et iOS. L’application a dépassé 10 000 installations.",
            "Création et livraison d'interrogatoires vocaux de personnages intégrant reconnaissance vocale, réponses de l'API OpenAI et synthèse vocale ElevenLabs.",
            "J’ai configuré 15 profils vocaux. Après un pic de consommation de jetons, j’ai limité les tentatives, vérifié les réponses et mis en place un suivi des coûts.",
            "Création de services backend avec FastAPI, Azure Functions et PlayFab, intégrés à un client Unity modulaire et événementiel via HTTP et WebSocket.",
        ]},
        {"company": "BairesDev", "title": "Développeur logiciel, vision par ordinateur", "dates": "août 2020 - déc. 2021", "bullets": [
            "Création de pipelines Python de vision en production : annotation, augmentation, entraînement, réentraînement et inférence avec Detectron2, OpenCV et TensorFlow.",
            "Combinaison de détections 2D, de nuages de points 3D et de géométrie de caméra pour estimer les dimensions et la surface de fenêtres sur des façades.",
            "Contrôles de qualité des prises de vue, coordination de la collecte avec le client et des contributeurs externes, interfaces de capture/détection et passerelle Unity-React Native.",
        ]},
    ],
    "ptbr": [
        {"company": "Zimmer Biomet / Orthosoft", "title": "Desenvolvedor de Software Sênior", "dates": "ago 2023 - Atual", "bullets": [
            "Desenvolvimento de aplicações médicas C++17/Qt para cirurgia assistida por robôs, contribuindo para processamento e reconstrução de imagens médicas.",
            "Avaliação de métodos de registro espacial com scripts próprios e bibliotecas existentes; uso de VTK, ITK, Python, CMake e Conan.",
            "Contribuição à integração backend de inferência de modelos de segmentação desenvolvidos por outros especialistas; automação GitLab CI de inferências e coleta de dados de validação.",
            "Desenvolvimento anterior de protótipos de realidade mista com Unity e HoloLens 2.",
        ]},
        {"company": "Prologue AI", "title": "Desenvolvedor de Software / Unity Sênior", "dates": "jun 2022 - jul 2023", "bullets": [
            "Levei o CrimeTrip do protótipo ao lançamento para Android e iOS. O aplicativo passou de 10 mil instalações.",
            "Criação e lançamento de interrogatórios de personagens por voz, integrando reconhecimento de fala, respostas da API OpenAI e síntese de voz ElevenLabs.",
            "Configurei 15 perfis de voz. Após um pico no consumo de tokens, incluí validação das respostas, limites de tentativas e monitoramento de custos.",
            "Criação de serviços backend com FastAPI, Azure Functions e PlayFab, integrados a um cliente Unity modular e orientado a eventos via HTTP e WebSocket.",
        ]},
        {"company": "BairesDev", "title": "Desenvolvedor de Software, Visão Computacional", "dates": "ago 2020 - dez 2021", "bullets": [
            "Criação de fluxos Python de visão computacional em produção: anotação, aumento de dados, treinamento, retreinamento e inferência com Detectron2, OpenCV e TensorFlow.",
            "Combinação de detecções 2D, nuvens de pontos 3D e geometria de câmera para estimar dimensões e área de janelas em imagens de fachadas.",
            "Verificações de qualidade da captura, coordenação da coleta com o cliente e colaboradores externos, interfaces de captura/detecção e ponte Unity-React Native.",
        ]},
    ],
}

PROJECTS = {
    "VEKARRA": {
        "tech": "Unity / C#",
        "url": "https://store.steampowered.com/app/5009280/",
        "label": "Steam",
        "desc": {
            "en": "Solo tactical roguelite in development: seeded maps, active-time combat, skill drafting, saves and run-based permadeath. Upcoming on Steam.",
            "fr": "Roguelite tactique développé en solo : cartes générées à partir de graines, combat en temps actif, sélection de compétences, sauvegardes et mort permanente par partie. À venir sur Steam.",
            "ptbr": "Roguelite tático solo em desenvolvimento: mapas com sementes, combate em tempo ativo, seleção de habilidades, salvamento e morte permanente por partida. Futuro lançamento no Steam."
        }
    },
    "AI-Pulse": {
        "tech": "TypeScript / Node.js / Electron",
        "url": "https://github.com/FernandoSLuz/ai-pulse/blob/main/docs/RELIABILITY.md",
        "label": "github.com/FernandoSLuz/ai-pulse · RELIABILITY.md",
        "desc": {
            "en": "I built a desktop app to compare model benchmarks. Its checks distinguish missing scores from measured zeros and exclude incomplete rows from primary rankings. It also runs local GGUF models with llama.cpp.",
            "fr": "J’ai créé une application de bureau qui compare les modèles sur des tests communs. Elle distingue les résultats manquants des zéros mesurés, écarte les lignes incomplètes du classement principal et exécute des modèles GGUF avec llama.cpp.",
            "ptbr": "Criei um aplicativo de desktop para comparar modelos nos mesmos testes. Ele distingue dados ausentes de zeros medidos, exclui linhas incompletas do ranking principal e executa modelos GGUF locais com llama.cpp."
        }
    },
    "AgentFare": {
        "tech": "Python CLI",
        "url": "https://github.com/FernandoSLuz/agentfare#try-it-in-10-seconds",
        "label": "github.com/FernandoSLuz/agentfare",
        "desc": {
            "en": "I built a CLI to estimate coding costs from local session logs. It applies the prices effective on the date of each session so historical estimates survive a change in rates. The demo uses synthetic data.",
            "fr": "J’ai créé un outil en ligne de commande pour estimer les coûts à partir des journaux locaux. Il applique les tarifs en vigueur à la date de chaque session pour préserver les estimations historiques. La démo utilise des données fictives.",
            "ptbr": "Criei uma ferramenta de linha de comando para estimar custos a partir de logs locais. Os cálculos usam a tarifa em vigor na data de cada sessão para preservar as estimativas históricas. A demonstração usa dados fictícios."
        }
    },
    "Hermes Agent": {
        "tech": "Python / llama-swap",
        "url": "https://github.com/NousResearch/hermes-agent/pull/165672#issuecomment-7533973578",
        "label": "github.com/NousResearch/hermes-agent/pull/165672 · Reproduction",
        "desc": {
            "en": "I reproduced a bug where a metadata lookup could silently replace the active language model. I proposed a regression test. The pull request author fixed the lookup order and added a test.",
            "fr": "J’ai reproduit un bogue où une requête de métadonnées pouvait remplacer le modèle actif sans avertissement. J’ai proposé un test de régression. L’auteur de la modification a corrigé l’ordre de recherche et ajouté un test.",
            "ptbr": "Reproduzi uma falha em que uma consulta de metadados podia trocar o modelo ativo sem aviso. Propus um teste de regressão. O autor do PR corrigiu a ordem de busca e acrescentou o teste."
        }
    },
    "NVIDIA GB10": {
        "tech": "Linux / Omarchy",
        "url": "https://github.com/omacom/omarchy-pkgs/pull/2090",
        "label": "github.com/omacom/omarchy-pkgs/pull/2090",
        "desc": {
            "en": "I reproduced a stability issue on seven consecutive boots, traced it to a kernel write and contributed the fix to the Omarchy kernel package.",
            "fr": "J’ai reproduit un problème de stabilité lors de sept démarrages consécutifs et isolé une écriture du noyau. Omarchy a intégré mon correctif.",
            "ptbr": "Reproduzi uma falha de estabilidade em sete inicializações consecutivas, isolei uma escrita do kernel e contribuí com a correção incorporada pelo Omarchy."
        }
    }
}

SKILLS = {
    "en": [
        ("Languages", "C++17, C#, Python, TypeScript"),
        ("Applications", "Qt 5/6, Unity, Electron; Android/iOS delivery, AR, HoloLens 2"),
        ("AI and vision", "Detectron2, OpenCV, TensorFlow, OpenAI API, ElevenLabs, VTK, ITK"),
        ("Services and data", "FastAPI, Azure Functions, PlayFab, REST, WebSocket, SQLite"),
        ("Engineering", "Git, GitLab CI, CMake, Conan; modular and event-driven software"),
    ],
    "fr": [
        ("Langages", "C++17, C#, Python, TypeScript"),
        ("Applications", "Qt 5/6, Unity, Electron; livraison Android/iOS, RA, HoloLens 2"),
        ("IA et vision", "Detectron2, OpenCV, TensorFlow, API OpenAI, ElevenLabs, VTK, ITK"),
        ("Services et données", "FastAPI, Azure Functions, PlayFab, REST, WebSocket, SQLite"),
        ("Développement", "Git, GitLab CI, CMake, Conan; logiciels modulaires et événementiels"),
    ],
    "ptbr": [
        ("Linguagens", "C++17, C#, Python, TypeScript"),
        ("Aplicações", "Qt 5/6, Unity, Electron; entrega Android/iOS, RA, HoloLens 2"),
        ("IA e visão", "Detectron2, OpenCV, TensorFlow, API OpenAI, ElevenLabs, VTK, ITK"),
        ("Serviços e dados", "FastAPI, Azure Functions, PlayFab, REST, WebSocket, SQLite"),
        ("Engenharia", "Git, GitLab CI, CMake, Conan; software modular e orientado a eventos"),
    ],
}

LEADERSHIP = {
    "en": ("Technical Lead & Developer", "Mar 2018 - Nov 2019", "Led teams of two to three engineers delivering mobile applications and interactive software for enterprise events."),
    "fr": ("Responsable technique et développeur", "mars 2018 - nov. 2019", "J’ai dirigé des équipes de deux à trois développeurs pour créer des applications mobiles et des logiciels interactifs destinés aux événements d’entreprise."),
    "ptbr": ("Líder técnico e desenvolvedor", "mar 2018 - nov 2019", "Liderei equipes de dois a três desenvolvedores na entrega de aplicativos móveis e software interativo para eventos corporativos."),
}

EARLIER_ROLES = {
    "en": "Unity at Expansão (2016–2017), software development at ArtIT / TeleIDEA (2014–2016) and technical support at HP / DXC (2010–2014).",
    "fr": "Développement Unity chez Expansão (2016–2017), développement logiciel chez ArtIT / TeleIDEA (2014–2016) et soutien technique chez HP / DXC (2010–2014).",
    "ptbr": "Unity na Expansão (2016–2017), desenvolvimento na ArtIT / TeleIDEA (2014–2016) e suporte técnico na HP / DXC (2010–2014).",
}

INDEPENDENT_GAME = {
    "en": "Down Below (2021–2022) · Independent Unity project. I designed and built turn-based combat, party management and character progression.",
    "fr": "Down Below (2021–2022) · Projet indépendant sous Unity. J’ai conçu et développé le combat au tour par tour, la gestion du groupe et la progression des personnages.",
    "ptbr": "Down Below (2021–2022) · Projeto independente em Unity. Criei o combate por turnos, a gestão do grupo e a progressão dos personagens.",
}

EDUCATION = {
    "en": ["Bachelor's degree in Computer Science | FMU | Completed June 2024", "Game Design studies | Universidade Anhembi Morumbi | Degree not completed"],
    "fr": ["Baccalauréat en informatique | FMU | Obtenu en juin 2024", "Études en game design | Universidade Anhembi Morumbi | Diplôme non obtenu"],
    "ptbr": ["Bacharelado em Ciência da Computação | FMU | Concluído em junho de 2024", "Estudos em Game Design | Universidade Anhembi Morumbi | Graduação não concluída"],
}
LANGUAGES = {
    "en": "Portuguese: native | English: fluent | French: intermediate",
    "fr": "Portugais : langue maternelle | Anglais : courant | Français : intermédiaire",
    "ptbr": "Português: nativo | Inglês: fluente | Francês: intermediário",
}


def register_fonts():
    """Use embedded fonts for consistent Portuguese/French glyphs."""
    roots = [Path("/usr/share/fonts/truetype/dejavu"), Path("/usr/share/fonts/TTF")]
    fonts = next((root for root in roots if (root / "DejaVuSans.ttf").is_file()), roots[0])
    if (fonts / "DejaVuSans.ttf").exists():
        pdfmetrics.registerFont(TTFont("Resume", str(fonts / "DejaVuSans.ttf")))
        pdfmetrics.registerFont(TTFont("Resume-Bold", str(fonts / "DejaVuSans-Bold.ttf")))
        pdfmetrics.registerFontFamily("Resume", normal="Resume", bold="Resume-Bold", italic="Resume", boldItalic="Resume-Bold")
        return "Resume", "Resume-Bold"
    return "Helvetica", "Helvetica-Bold"


def make_styles(normal, bold):
    base = dict(fontName=normal, textColor=INK, fontSize=9.7, leading=13.2, spaceAfter=4.5)
    return {
        "body": ParagraphStyle("body", **base),
        "bullet": ParagraphStyle("bullet", **base, leftIndent=11, firstLineIndent=0, bulletIndent=0),
        "small": ParagraphStyle("small", fontName=normal, textColor=MUTED, fontSize=8.8, leading=12.0, spaceAfter=4),
        "name": ParagraphStyle("name", fontName=bold, fontSize=21, leading=25, alignment=TA_CENTER, textColor=INK, spaceAfter=4),
        "title": ParagraphStyle("title", fontName=normal, fontSize=10.5, leading=14, alignment=TA_CENTER, textColor=BLUE, spaceAfter=6),
        "contact": ParagraphStyle("contact", fontName=normal, fontSize=8.1, leading=11, alignment=TA_CENTER, textColor=MUTED, spaceAfter=8),
        "section": ParagraphStyle("section", fontName=bold, fontSize=10.3, leading=13, textColor=BLUE, spaceBefore=10, spaceAfter=6, keepWithNext=True),
        "job": ParagraphStyle("job", fontName=bold, fontSize=10, leading=13, textColor=INK, spaceAfter=2, keepWithNext=True),
        "company": ParagraphStyle("company", fontName=normal, fontSize=9, leading=12, textColor=BLUE, spaceAfter=5, keepWithNext=True),
        "continuation": ParagraphStyle("continuation", fontName=bold, fontSize=15, leading=19, textColor=INK, spaceAfter=3),
    }


def para(text, style):
    return Paragraph(escape(text), style)


def section(text, styles):
    return Paragraph(escape(text), styles["section"])


def build_story(role, lang, styles):
    labels = LABELS[lang]
    story = [para(NAME, styles["name"]), para(TITLES[role][lang], styles["title"])]
    contact = 'Montréal, Canada | <link href="mailto:fernandosilvadaluz@gmail.com" color="#2c5aa0">fernandosilvadaluz@gmail.com</link><br/><link href="https://www.linkedin.com/in/fernandosilvadaluz" color="#2c5aa0">linkedin.com/in/fernandosilvadaluz</link> | <link href="https://github.com/FernandoSLuz" color="#2c5aa0">github.com/FernandoSLuz</link> | <link href="https://fernandosluz.github.io" color="#2c5aa0">fernandosluz.github.io</link>'
    if role == "SoftwareDev":
        contact += ' | <link href="https://github.com/NousResearch/hermes-agent/pull/165672#issuecomment-7533973578" color="#2c5aa0">Hermes Agent</link>'
    else:
        contact += ' | <link href="https://www.beyondgames.biz/38370/prologue-xr-used-conversational-ai-tech-to-create-the-heist-of-the-century-game/" color="#2c5aa0">CrimeTrip · BeyondGames</link>'
    story += [Paragraph(contact, styles["contact"]), HRFlowable(width="100%", thickness=1.2, color=BLUE), section(labels["profile"], styles), para(PROFILES[role][lang], styles["body"]), section(labels["experience"], styles)]
    for item in EXPERIENCE[lang]:
        block = [para(item["company"], styles["job"]), para(f'{item["title"]} | {item["dates"]}', styles["company"])]
        for bullet in item["bullets"]:
            content = escape(bullet)
            if role == "SoftwareDev" and "CrimeTrip" in bullet:
                content = content.replace("CrimeTrip", '<link href="https://www.beyondgames.biz/38370/prologue-xr-used-conversational-ai-tech-to-create-the-heist-of-the-century-game/" color="#2c5aa0">CrimeTrip</link>')
            block.append(Paragraph(content, styles["bullet"], bulletText="•"))
        story += [KeepTogether(block), Spacer(1, 5)]

    story += [PageBreak(), para(NAME, styles["continuation"]), para(labels["continued"], styles["small"]), HRFlowable(width="100%", thickness=0.8, color=BLUE), section(labels["projects"], styles)]
    order = ("Hermes Agent", "AgentFare", "AI-Pulse", "NVIDIA GB10") if role == "SoftwareDev" else ("VEKARRA", "AI-Pulse", "AgentFare")
    for name in order:
        project = PROJECTS[name]
        block = [para(f'{name} | {project["tech"]}', styles["job"]), para(project["desc"][lang], styles["body"]), Paragraph(f'<link href="{project["url"]}" color="#2c5aa0">{escape(project["label"])}</link>', styles["small"])]
        story += [KeepTogether(block), Spacer(1, 3)]

    story += [section(labels["skills"], styles)]
    order_skills = (0, 2, 3, 1, 4) if role == "SoftwareDev" else (1, 0, 3, 2, 4)
    for idx in order_skills:
        label, value = SKILLS[lang][idx]
        if role == "SoftwareDev" and idx == 2:
            value = "MCP, vLLM, llama.cpp, " + value
        story.append(Paragraph(f'<b>{escape(label)}:</b> {escape(value)}', styles["body"]))

    if role != "SoftwareDev":
        story.append(para(INDEPENDENT_GAME[lang], styles["body"]))
    title, dates, description = LEADERSHIP[lang]
    earlier = EARLIER_ROLES[lang]
    story += [section(labels["additional"], styles), para(f"RSTcom | {title} | {dates}", styles["job"]), para(description, styles["body"]), para(f'{labels["earlier"]}: {earlier}', styles["small"]), section(labels["education"], styles)]
    story += [para(line, styles["body"]) for line in EDUCATION[lang]]
    story += [section(labels["languages"], styles), para(LANGUAGES[lang], styles["body"])]
    return story


def generate_pdf(role, code, lang, styles, font):
    output = OUTPUT / f"Fernando_Silva_da_Luz_{role}_{code}.pdf"
    document = SimpleDocTemplate(str(output), pagesize=letter, rightMargin=42, leftMargin=42, topMargin=32, bottomMargin=35, title=f"{NAME} - {TITLES[role][lang]}", author=NAME, subject="Professional resume", pageCompression=1, invariant=1)

    def footer(canvas, doc):
        canvas.saveState()
        canvas.setStrokeColor(colors.HexColor("#dddddd"))
        canvas.setLineWidth(0.5)
        canvas.line(42, 28, letter[0] - 42, 28)
        canvas.setFont(font, 7.3)
        canvas.setFillColor(MUTED)
        canvas.drawString(42, 17, NAME)
        canvas.drawRightString(letter[0] - 42, 17, f"{doc.page}/2")
        canvas.restoreState()

    document.build(build_story(role, lang, styles), onFirstPage=footer, onLaterPages=footer)
    if document.page != 2:
        raise ValueError(f"{role} {code} rendered {document.page} pages instead of two")
    return output


def main():
    normal, bold = register_fonts()
    styles = make_styles(normal, bold)
    OUTPUT.mkdir(parents=True, exist_ok=True)
    for role in ROLES:
        for code, lang in LANGS.items():
            output = generate_pdf(role, code, lang, styles, normal)
            print(output.relative_to(ROOT))


if __name__ == "__main__":
    main()
