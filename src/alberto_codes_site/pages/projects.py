"""Projects page with card grid of key technical work."""

import reflex as rx

from alberto_codes_site.components.button_link import button_link
from alberto_codes_site.components.meta_label import meta_list
from alberto_codes_site.headings import SCROLL_MARGIN, fragment_link
from alberto_codes_site.layout import PAGE_COLUMN, PAGE_PADDING_Y

# This site is a static build with no runtime fetch, so the figures below
# cannot read themselves and will rot silently unless re-read. The open-source
# project figures are hand-copied from other repositories:
#
#   saucier counts   the "state this tag represents" census in the saucier
#                    release notes, which is what `uv run saucier parse` prints
#                    and what the saucier README leads with. The card names the
#                    tag it read, so that version moves on every saucier
#                    release, including one that leaves the figures untouched
#   vramfit points   the last "## The Nth data point" heading in vramfit's
#                    evidence ledger, docs/explanation/evaluating-packed-models.md
#   release counts   gh api /repos/Alberto-Codes/<repo>/releases --paginate
#   dependency count the [project] dependencies array in that repo's
#                    pyproject.toml, not its README, which lags
#   docvet rules     the "What It Checks" section of the docvet README
#
# Download counts have no agreed source and are not refreshed here; pypistats
# reports recent windows, not the lifetime totals these appear to be.
#
# Two figures do not come from a project's own repository:
#
#   pypi packages    the number of packages published under this author on
#                    PyPI, ten today: docvet, gepa-adk, adk-secure-sessions,
#                    saucier, vramfit, turboquant-vllm, typevet, judgevet,
#                    youtube-axi, and instagram-axi. Re-derive it by
#                    querying https://pypi.org/pypi/<name>/json for each and
#                    confirming a 200 with author "Alberto-Codes". Do not
#                    count the cards below: the grid is curated, and
#                    turboquant-vllm is published with no card here. The
#                    figure appears as "N PyPI Packages" on the home page,
#                    and the full list is spelled out on the About page and
#                    in the current-role bullet in pages/experience.py, so an
#                    eleventh package means editing those three, plus the
#                    count in words in the /about meta description in
#                    alberto_codes_site.py. The /projects
#                    meta description in alberto_codes_site.py names only a
#                    representative few and carries no count, so it stands
#                    whatever the list becomes.
#   published packs  the PUBLICATIONS entries with kind "Quantized model" in
#                    src/alberto_codes_site/pages/publications.py, three today,
#                    which is what the vramfit entry below counts.
#
# The four cards with no repository describe enterprise work with no public
# source, so their figures cannot be checked against anything. One is written
# by hand twice: "500K+ documents" on the OCR card is the same claim as the OCR
# bullet in the 2022-2025 role in pages/experience.py, so the two have to move
# together. The credential badges on the home page have their own note above
# them in pages/home.py; only the package count is sourced from here.
PROJECTS = [
    {
        "title": "saucier",
        "description": "Traces sauces in two printings of one cookbook back to their source lines.",
        "details": (
            "151 preparations in the 1909 witness, 57 that state a parent, 94 "
            "that state no base at all — the measured bar anything cleverer "
            "has to beat. Deterministic extraction behind four layers with "
            "no runtime dependencies, so a model can be added later without "
            "touching the provenance guarantees. Corpus committed, so a "
            "clone runs offline. Counts are the v0.7.0 README census. MIT."
        ),
        "tags": [
            "Python",
            "PyPI",
            "Architecture",
            "CLI",
            "Open Source",
        ],
        "link": "https://pypi.org/project/saucier/",
        "docs": "https://alberto-codes.github.io/saucier/",
        "github": "https://github.com/Alberto-Codes/saucier",
    },
    {
        "title": "vramfit",
        "description": "Fits large open models on one GPU by measuring which layers can shrink.",
        "details": (
            "Scans per-layer quantization damage, "
            "solves a mixed-precision recipe against a hard VRAM budget, "
            "then packs it. Three published packs, each measured against "
            "its baseline with the losing numbers printed: Nemotron Super "
            "49B on a 24 GiB card, Nemotron 3.5 Lightning 30B-A3B entirely "
            "on a 16 GiB card, and Gemma 4 31B solved for 86k tokens of "
            "context beside Google's own 4-bit build. Twenty recorded "
            "data points in the evidence ledger, losses included. MIT."
        ),
        "tags": [
            "Generative AI",
            "Quantization",
            "LLM",
            "Python",
            "PyPI",
            "Open Source",
        ],
        "link": "https://pypi.org/project/vramfit/",
        "github": "https://github.com/Alberto-Codes/vramfit",
        "model": "https://huggingface.co/Alberto-Codes",
    },
    {
        "title": "typevet",
        "description": (
            "Asks open models to answer yes or no, choose a label, or score text and images."
        ),
        "details": (
            "Each answer is read as a probability from the model's next-token distribution, "
            "never parsed from written text. Runs Gemma 4 31B on one 24 GiB "
            "card with llama.cpp, and the same code on vLLM. With a receipt "
            "photo attached it caught 6 of 6 swapped totals it had passed as "
            "text alone. 7 releases. MIT."
        ),
        "tags": ["Generative AI", "Multimodal", "LLM", "Python", "PyPI"],
        "link": "https://pypi.org/project/typevet/",
        "docs": "https://alberto-codes.github.io/typevet/",
        "github": "https://github.com/Alberto-Codes/typevet",
    },
    {
        "title": "judgevet",
        "description": "Gets scored answers from TypeSafe’s Jev through Python, a CLI or MCP.",
        "details": (
            "The typed client queries a hosted model for yes-or-no, pick-one and rubric "
            "questions with a probability for each answer. The client behind "
            "the Jev calibration study on public scam and bank-support "
            "messages. 19 releases. MIT."
        ),
        "tags": ["Generative AI", "Evaluation", "Python", "CLI", "PyPI"],
        "link": "https://pypi.org/project/judgevet/",
        "docs": "https://alberto-codes.github.io/judgevet/",
        "github": "https://github.com/Alberto-Codes/judgevet",
    },
    {
        "title": "gepa-adk",
        "description": "Evolves AI agent instructions automatically using genetic algorithms.",
        "details": (
            "Async-first engine built on Google ADK with "
            "hexagonal architecture and protocol-based interfaces. "
            "22 releases, ~4,900 downloads. Apache-2.0."
        ),
        "tags": ["Generative AI", "Google ADK", "Python", "PyPI"],
        "link": "https://pypi.org/project/gepa-adk/",
        "docs": "https://alberto-codes.github.io/gepa-adk/",
        "github": "https://github.com/Alberto-Codes/gepa-adk",
    },
    {
        "title": "adk-secure-sessions",
        "description": "Encrypts saved conversations and session state for Google ADK agents.",
        "details": (
            "Encrypted session storage in 5 minutes. Drop-in replacement that encrypts state "
            "and conversation history at rest using Fernet, closing the "
            "encryption gap for PHI, PII, and financial data. "
            "4 dependencies. Apache-2.0."
        ),
        "tags": ["Generative AI", "Google ADK", "Security", "Python", "PyPI"],
        "link": "https://pypi.org/project/adk-secure-sessions/",
        "github": "https://github.com/Alberto-Codes/adk-secure-sessions",
    },
    {
        "title": "docvet",
        "description": "Checks Python docstrings for gaps and flags stale documentation.",
        "details": (
            "32 rules across presence, enrichment, freshness, griffe, and "
            "mkdocs coverage \u2014 including git-based staleness detection via "
            "diff and blame. Production/Stable, ~3,300 downloads. MIT."
        ),
        "tags": ["Python", "CLI", "Code Quality", "PyPI", "Open Source"],
        "link": "https://pypi.org/project/docvet/",
        "docs": "https://alberto-codes.github.io/docvet/",
        "github": "https://github.com/Alberto-Codes/docvet",
    },
    {
        "title": "youtube-axi",
        "description": (
            "Lets an AI agent read a YouTube video in small steps instead of all at once."
        ),
        "details": (
            "The agent orients on the metadata and chapters, reads the "
            "transcript for one chapter or time range, finds the times of "
            "words, then looks at contact sheets of frames near a moment. "
            "Each output shows the cost of the next steps; the tool does "
            "not reason. No Python dependencies. MIT."
        ),
        "tags": ["AI Agents", "CLI", "Python", "PyPI", "Open Source"],
        "link": "https://pypi.org/project/youtube-axi/",
        "github": "https://github.com/Alberto-Codes/youtube-axi",
    },
    {
        "title": "instagram-axi",
        "description": (
            "Lets an AI agent read an Instagram post or Reel: caption, comments, "
            "slides and frames."
        ),
        "details": (
            "Applies the youtube-axi design to Instagram, where one post "
            "can mix images and videos and a video has no captions or "
            "chapters. Works without a login, shows carousel slides as a "
            "contact sheet, and transcribes a video's speech on your own "
            "machine. No Python dependencies. MIT."
        ),
        "tags": ["AI Agents", "CLI", "Python", "PyPI", "Open Source"],
        "link": "https://pypi.org/project/instagram-axi/",
        "github": "https://github.com/Alberto-Codes/instagram-axi",
    },
    {
        "title": "AI Agent Framework",
        "description": (
            "Designed and built an enterprise generative AI agent framework "
            "adopted by multiple teams. Standardized how LLM-powered agents "
            "are built, tested, and deployed with built-in guardrails, "
            "observability, and prompt management."
        ),
        "tags": ["Generative AI", "LLM", "Python", "Architecture"],
    },
    {
        "title": "OCR Document Pipeline",
        "description": (
            "Architected a scalable document processing pipeline that "
            "handled 500K+ documents. Automated classification, data "
            "extraction, and validation, replacing a manual review process "
            "and significantly reducing turnaround time."
        ),
        "tags": ["OCR", "ML", "Python", "Cloud"],
    },
    {
        "title": "Video Processing Pipeline",
        "description": (
            "Built an automated video processing system for analysis and "
            "content extraction at enterprise scale. Designed the end-to-end "
            "architecture from ingestion through output delivery."
        ),
        "tags": ["Computer Vision", "Python", "Automation"],
    },
    {
        "title": "CI/CD Workflow Design",
        "description": (
            "Designed end-to-end CI/CD pipelines for ML model deployment "
            "across multiple environments. Established testing, versioning, "
            "and monitoring standards that became the team's baseline for "
            "all new projects."
        ),
        "tags": ["DevOps", "CI/CD", "MLOps", "Cloud"],
    },
]


def _project_links(
    link: str, docs: str, github: str, model: str = ""
) -> list[rx.Component]:
    """Build a list of link components for a project card.

    Args:
        link: URL to the project (e.g. PyPI). Empty string to omit.
        docs: URL to the documentation site. Empty string to omit.
        github: URL to the GitHub repository. Empty string to omit.
        model: URL to a published model or dataset on Hugging Face. Empty
            string to omit.

    Returns:
        A list containing an hstack of links, or an empty list.

    Examples:
        ```python
        _project_links(
            "https://pypi.org/project/gepa-adk/",
            "https://docs.example.com",
            "https://github.com/Alberto-Codes/gepa-adk",
        )
        ```
    """
    links = []
    if github:
        links.append(
            rx.link(
                rx.hstack(
                    rx.icon("github", size=14),
                    rx.text("GitHub", size="2"),
                    spacing="1",
                    align="center",
                ),
                href=github,
                is_external=True,
                color=rx.color("accent", 11),
                underline="hover",
            )
        )
    if link:
        links.append(
            rx.link(
                rx.hstack(
                    rx.icon("external-link", size=14),
                    rx.text("PyPI", size="2"),
                    spacing="1",
                    align="center",
                ),
                href=link,
                is_external=True,
                color=rx.color("accent", 11),
                underline="hover",
            )
        )
    if docs:
        links.append(
            rx.link(
                rx.hstack(
                    rx.icon("book-open", size=14),
                    rx.text("Docs", size="2"),
                    spacing="1",
                    align="center",
                ),
                href=docs,
                is_external=True,
                color=rx.color("accent", 11),
                underline="hover",
            )
        )
    if model:
        links.append(
            rx.link(
                rx.hstack(
                    rx.icon("box", size=14),
                    rx.text("Hugging Face", size="2"),
                    spacing="1",
                    align="center",
                ),
                href=model,
                is_external=True,
                color=rx.color("accent", 11),
                underline="hover",
            )
        )
    if links:
        return [rx.hstack(*links, spacing="4", wrap="wrap")]
    return []


def project_card(project: dict) -> rx.Component:
    """Render a project card with title, description, and tags.

    Args:
        project: Dict with "title", "description", "tags", and optional
            "details", "link", "docs", "github" and "model".

    Returns:
        A card component displaying the project.

    Examples:
        ```python
        project_card(
            {"title": "My Project", "description": "Details", "tags": ["Python"]}
        )
        ```
    """
    title_el = rx.heading(project["title"], as_="h3", size="4", weight="bold")
    details = []
    if project.get("details"):
        details.append(
            rx.el.details(
                rx.el.summary(
                    "Technical details",
                    cursor="pointer",
                    aria_label=f"Technical details for {project['title']}",
                ),
                rx.text(
                    project["details"],
                    size="2",
                    line_height="1.7",
                    color=rx.color("gray", 11),
                    margin_top="var(--space-2)",
                ),
                font_size="var(--font-size-2)",
                width="100%",
            )
        )
    return rx.card(
        rx.vstack(
            title_el,
            rx.text(
                project["description"],
                size="2",
                color=rx.color("gray", 11),
                line_height="1.7",
            ),
            *_project_links(
                project.get("link", ""),
                project.get("docs", ""),
                project.get("github", ""),
                project.get("model", ""),
            ),
            meta_list(project["tags"]),
            *details,
            spacing="3",
        ),
        width="100%",
    )


def projects_page() -> rx.Component:
    """Render the projects directory with links to both collections."""
    groups = (
        ("open-source", "Open source", [p for p in PROJECTS if p.get("github")]),
        ("enterprise", "Enterprise work", [p for p in PROJECTS if not p.get("github")]),
    )
    return rx.container(
        rx.vstack(
            rx.box(height="4em"),
            rx.heading("Projects", as_="h1", size="8", weight="bold"),
            rx.separator(size="4", color_scheme="gray"),
            rx.el.nav(
                *[
                    fragment_link(
                        label,
                        href=f"#{anchor}",
                        # The router handles the hash and scroll; move the tab
                        # starting point to the heading for same-tab activation.
                        custom_attrs={
                            "onClick": rx.Var(
                                "(event) => {"
                                " if (event.button !== 0 || event.ctrlKey || event.metaKey"
                                " || event.shiftKey || event.altKey) return;"
                                " document.getElementById(event.currentTarget.hash.slice(1))"
                                "?.focus({preventScroll: true}); }"
                            )
                        },
                        color=rx.color("accent", 11),
                        text_decoration="underline",
                        text_underline_offset="0.2em",
                    )
                    for anchor, label, _ in groups
                ],
                aria_label="Project sections",
                display="flex",
                flex_wrap="wrap",
                gap="var(--space-4)",
            ),
            *[
                rx.vstack(
                    rx.heading(
                        label,
                        as_="h2",
                        id=anchor,
                        tab_index=-1,
                        scroll_margin_top=SCROLL_MARGIN,
                        size="6",
                    ),
                    rx.grid(
                        *[project_card(project) for project in projects],
                        columns=rx.breakpoints(initial="1", md="2"),
                        spacing="4",
                        width="100%",
                    ),
                    spacing="4",
                    padding_top="var(--space-5)",
                    width="100%",
                )
                for anchor, label, projects in groups
            ],
            rx.box(height="1em"),
            rx.card(
                rx.hstack(
                    rx.vstack(
                        rx.heading(
                            "Want to collaborate?",
                            as_="h2",
                            size="4",
                            weight="bold",
                        ),
                        rx.text(
                            "Check out my GitHub for more projects, or get in touch.",
                            size="2",
                            color=rx.color("gray", 11),
                        ),
                        spacing="1",
                    ),
                    rx.spacer(),
                    rx.hstack(
                        button_link(
                            rx.icon("github", size=16),
                            "GitHub",
                            href="https://github.com/Alberto-Codes",
                            is_external=True,
                            size="2",
                            variant="outline",
                        ),
                        button_link("Contact Me", href="/contact", size="2"),
                        spacing="3",
                    ),
                    width="100%",
                    align="center",
                    flex_direction=["column", "column", "row", "row", "row"],
                    gap="4",
                ),
                width="100%",
            ),
            spacing="4",
            **PAGE_COLUMN,
        ),
        size="3",
        padding_y=PAGE_PADDING_Y,
    )
