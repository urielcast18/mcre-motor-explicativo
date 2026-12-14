#!/usr/bin/env python3
"""MCRE educational worksheet. Does not infer, score, or verify any explanation."""
import argparse
from pathlib import Path

STAGES = [
    ("observe", "Observe", "What is actually happening?", "Observar", "¿Qué está ocurriendo realmente?"),
    ("decompose", "Decompose", "Which elements and variables are involved?", "Descomponer", "¿Qué elementos y variables intervienen?"),
    ("contextualize", "Contextualize", "Under what circumstances does it happen?", "Contextualizar", "¿En qué circunstancias ocurre?"),
    ("relate", "Relate", "Which relationships are visible, and which are merely assumed?", "Relacionar", "¿Qué relaciones están observadas y cuáles se presuponen?"),
    ("tensions", "Detect tensions", "Which gaps or discrepancies remain?", "Detectar tensiones", "¿Qué vacíos o discrepancias permanecen?"),
    ("mechanisms", "Hypothesize mechanisms", "What could explain it? What competing explanations exist?", "Hipotetizar mecanismos", "¿Qué podría explicarlo? ¿Qué alternativas compiten?"),
    ("integrate", "Integrate", "What provisional explanation fits the available evidence?", "Integrar", "¿Qué explicación provisional concuerda con la evidencia disponible?"),
    ("evidence", "Test against evidence", "What evidence supports or challenges it?", "Contrastar con evidencia", "¿Qué evidencia la respalda o la cuestiona?"),
    ("recalibrate", "Recalibrate", "What should change? What information is needed next?", "Recalibrar", "¿Qué debe cambiar y qué información falta?"),
]

def make_worksheet(topic, lang="en", answers=None):
    if lang not in {"en", "es"}:
        raise ValueError("Unsupported language")
    answers = answers or {}
    return [(key, name_en if lang == "en" else name_es, question_en if lang == "en" else question_es, str(answers.get(key, "")).strip())
            for key, name_en, question_en, name_es, question_es in STAGES]

def render_markdown(topic, lang="en", answers=None):
    title = "MCRE educational worksheet" if lang == "en" else "Hoja de trabajo educativa MCRE"
    notice = ("The text below records user-provided answers, not verified findings." if lang == "en"
              else "El texto registra respuestas del usuario, no conclusiones verificadas.")
    rows = [f"# {title}", "", f"**Topic / Tema:** {topic}", "", f"> {notice}", ""]
    for idx, (key, name, question, answer) in enumerate(make_worksheet(topic, lang, answers), 1):
        rows.extend((f"## {idx}. {name}", "", f"*{question}*", "", answer or ("_No response provided_" if lang == "en" else "_Sin respuesta_"), ""))
    return "\n".join(rows).rstrip() + "\n"

def main(argv=None):
    parser = argparse.ArgumentParser(description="MCRE guided worksheet (not an autonomous reasoning engine)")
    parser.add_argument("--lang", choices=("en", "es"), default="en")
    parser.add_argument("--topic", required=True)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--blank", action="store_true", help="Generate an empty worksheet without prompting")
    args = parser.parse_args(argv)
    answers = {}
    if not args.blank:
        for key, name, question, _ in make_worksheet(args.topic, args.lang):
            print(f"\n{name}: {question}")
            answers[key] = input("> ").strip()
    rendered = render_markdown(args.topic, args.lang, answers)
    if args.output:
        args.output.write_text(rendered, encoding="utf-8")
        print(f"Saved: {args.output}")
    else:
        print(rendered)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
