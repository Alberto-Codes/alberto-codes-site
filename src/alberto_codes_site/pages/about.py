"""About page with a professional summary."""

import reflex as rx

from alberto_codes_site.layout import PAGE_COLUMN, PAGE_PADDING_Y
from alberto_codes_site.tenure import years_at_wells_fargo


def about_page() -> rx.Component:
    """Render the about page with a headshot and professional summary."""
    return rx.container(
        rx.vstack(
            rx.heading("About Me", as_="h1", size="8", weight="bold"),
            rx.separator(size="4", color_scheme="gray"),
            rx.hstack(
                rx.image(
                    src="/headshot.jpg",
                    alt="Alberto Nieto",
                    border_radius="var(--radius-3)",
                    width="12em",
                    height="12em",
                    object_fit="cover",
                    flex_shrink="0",
                    box_shadow="0 4px 12px rgba(0,0,0,0.15)",
                    display=rx.breakpoints(initial="none", md="block"),
                ),
                rx.vstack(
                    rx.heading(
                        "From banking operations to engineering", as_="h2", size="5"
                    ),
                    rx.text(
                        "I'm Alberto Nieto, a Generative AI Principal Engineer at "
                        f"Wells Fargo with {years_at_wells_fargo()} years at the "
                        "company. I started in customer service and banking operations "
                        "and now lead enterprise AI initiatives.",
                        size="3",
                        color=rx.color("gray", 11),
                        line_height="1.8",
                    ),
                    rx.text(
                        "I hold a Bachelor of Science in Accounting Information "
                        "Systems from DeVry University, which gives me a perspective "
                        "that bridges business and technology. I'm a co-inventor on "
                        "three pending patent applications, I'm a "
                        "two-time Top Performer award recipient, and I'm bilingual "
                        "in English and Spanish.",
                        size="3",
                        color=rx.color("gray", 11),
                        line_height="1.8",
                    ),
                    rx.link("See my career timeline →", href="/experience", size="2"),
                    rx.heading(
                        "The open-source tools I build",
                        as_="h2",
                        size="5",
                        margin_top="var(--space-4)",
                    ),
                    rx.text(
                        "Outside of my enterprise work, I build and publish open "
                        "source Python tools \u2014 including docvet for docstring "
                        "quality, adk-secure-sessions for encrypted AI agent "
                        "storage, gepa-adk for evolutionary prompt optimization, "
                        "saucier for provenance-traced recipe extraction, "
                        "vramfit for fitting large models onto one GPU, "
                        "turboquant-vllm for KV cache compression, typevet "
                        "for typed answers from open models, judgevet "
                        "for TypeSafe's Jev, youtube-axi for agents reading "
                        "YouTube videos, and instagram-axi for agents reading "
                        "Instagram posts. All ten are on PyPI.",
                        size="3",
                        color=rx.color("gray", 11),
                        line_height="1.8",
                    ),
                    rx.link("Explore my projects →", href="/projects", size="2"),
                    spacing="3",
                ),
                spacing="6",
                align="start",
                width="100%",
            ),
            spacing="4",
            **PAGE_COLUMN,
        ),
        size="3",
        padding_y=PAGE_PADDING_Y,
    )
