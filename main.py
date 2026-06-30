from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.progress import track
from rich import box
from rich.progress_bar import ProgressBar
import time
import re

CATEGORY_COLORS = {
    "Coding": "green",
    "Writing": "magenta",
    "Marketing": "yellow",
    "Research": "cyan",
    "General": "white",
}
console = Console()

console.print(
    Panel.fit(
        "[bold cyan]🧬 PromptLens[/bold cyan]\n\n"
        "[white]Analyze, score and improve AI prompts like a Prompt Engineer.[/white]",
        border_style="cyan",
    )
)

for step in track(
    [
        "Loading Prompt Engine",
        "Initializing Prompt Scanner",
        "Preparing AI Analyzer",
        "Launching PromptLens",
    ]
):
    time.sleep(0.4)

console.print("\n[bold green]✓ PromptLens Ready[/bold green]\n")

prompt = console.input("[bold yellow]Paste your prompt below:[/bold yellow]\n\n")


# --------------------------
# Prompt Type
# --------------------------

def detect_type(text):

    t = text.lower()

    if any(x in t for x in ["python","java","javascript","code","program","function","bug"]):
        return "Coding"

    if any(x in t for x in ["essay","story","poem","blog"]):
        return "Writing"

    if any(x in t for x in ["marketing","instagram","linkedin","seo","brand"]):
        return "Marketing"

    if any(x in t for x in ["research","paper","study"]):
        return "Research"

    return "General"


# --------------------------
# Estimated Tokens
# --------------------------

def estimate_tokens(text):

    words = len(text.split())

    return int(words * 1.3)


# --------------------------
# Component Detection
# --------------------------

def stars(x):

    return "★"*x + "☆"*(5-x)


def component_scores(text):

    t = text.lower()

    scores = {}

    scores["Context"] = 5 if len(text)>180 else 3

    scores["Constraints"] = 5 if any(
        k in t
        for k in [
            "only",
            "must",
            "don't",
            "do not",
            "without",
            "strictly",
        ]
    ) else 2

    scores["Examples"] = 5 if "example" in t else 1

    scores["Output Format"] = 5 if any(
        k in t
        for k in [
            "table",
            "json",
            "markdown",
            "bullet",
            "csv",
        ]
    ) else 1

    scores["Audience"] = 5 if any(
        k in t
        for k in [
            "beginner",
            "expert",
            "student",
            "recruiter",
            "developer",
        ]
    ) else 2

    return scores


# --------------------------
# Hallucination Risk
# --------------------------

def hallucination(text):

    t=text.lower()

    risk=0

    if len(text)<80:
        risk+=2

    if "latest" in t:
        risk+=2

    if "predict" in t:
        risk+=2

    if "guess" in t:
        risk+=2

    if risk>=5:
        return "🔴 High"

    if risk>=3:
        return "🟡 Medium"

    return "🟢 Low"


components=component_scores(prompt)

score=sum(components.values())*4
confidence = min(99, score + 5)

ptype=detect_type(prompt)

tokens=estimate_tokens(prompt)

risk=hallucination(prompt)

table=Table(
    title="🧬 PromptLens Report",
    box=box.ROUNDED,
)

table.add_column("Metric",style="cyan")
table.add_column("Value",style="green")
complexity = "Simple"

if len(prompt.split()) > 80:
    complexity = "Advanced"
elif len(prompt.split()) > 40:
    complexity = "Intermediate"
badge = f"[bold {CATEGORY_COLORS.get(ptype,'white')}]{ptype}[/bold {CATEGORY_COLORS.get(ptype,'white')}]"

table.add_row("Prompt Type", badge)
table.add_row("Estimated Tokens",str(tokens))
table.add_row("Prompt Score",f"{score}/100")
table.add_row("Hallucination Risk",risk)
table.add_row("Complexity", complexity)
table.add_row("AI Confidence", f"{confidence}%")
console.print()
console.print(table)
console.print()
console.print("[bold cyan]Prompt Strength[/bold cyan]")
console.print(ProgressBar(total=100, completed=score))
# --------------------------
# Component Ratings
# --------------------------

ratings = Table(
    title="⭐ Prompt Components",
    box=box.ROUNDED,
)

ratings.add_column("Component", style="cyan")
ratings.add_column("Rating", style="yellow")

for name, value in components.items():
    ratings.add_row(name, stars(value))

console.print()
console.print(ratings)


# --------------------------
# Suggestions
# --------------------------

tips = []

if components["Context"] < 5:
    tips.append("Provide more background/context.")

if components["Constraints"] < 5:
    tips.append("Add clear constraints (length, rules, limitations).")

if components["Examples"] < 5:
    tips.append("Include one or two examples.")

if components["Output Format"] < 5:
    tips.append("Specify the expected output format (table, JSON, bullets...).")

if components["Audience"] < 5:
    tips.append("Mention the target audience.")

if not tips:
    tips.append("Excellent prompt. Very little improvement needed.")


suggestions = Table(
    title="💡 Suggestions",
    box=box.ROUNDED,
)

suggestions.add_column("Recommendation", style="green")

for tip in tips:
    suggestions.add_row("✓ " + tip)

console.print()
console.print(suggestions)


# --------------------------
# Grade
# --------------------------

if score >= 90:
    grade = "A+ 🏆"

elif score >= 80:
    grade = "A ⭐"

elif score >= 70:
    grade = "B 👍"

elif score >= 60:
    grade = "C 🙂"

else:
    grade = "D 😬"


# --------------------------
# Roast
# --------------------------

if score >= 90:

    roast = (
        "This prompt is cleaner than most production prompts. "
        "Prompt engineers would approve."
    )

elif score >= 80:

    roast = (
        "Solid prompt. A few tweaks and it'll be excellent."
    )

elif score >= 70:

    roast = (
        "Good foundation, but it's leaving the AI to make too many assumptions."
    )

elif score >= 60:

    roast = (
        "Your AI deserves more guidance than this 😅"
    )

else:

    roast = (
        "This prompt has the structure of wet spaghetti 🍝"
    )


# --------------------------
# Final Verdict
# --------------console.print(
#     Panel.fit(
#         f"""
# [bold cyan]Final Verdict[/bold cyan]
#
# {emoji} Grade: {grade}
#
# 📊 Overall Score: {score}/100
#
# ⚡ AI Confidence: {confidence}%
#
# ⚠ Hallucination Risk: {risk}
#
# 📈 Complexity: {complexity}
#
# 💬 Roast
#
# {roast}
# """,
#         border_style="cyan",
#     )
# )
console.print()

console.rule("[bold cyan]Prompt Analysis Complete[/bold cyan]")

console.print(
    "[bold green]🚀 Happy Prompt Engineering![/bold green]"
)

console.print(
    "[italic]Remember: Better prompts create better AI.[/italic]"
)
save = input("\nSave report? (y/n): ").lower()

if save == "y":

    with open("prompt_report.txt", "w") as f:

        f.write("PromptLens Report\n")
        f.write("=" * 40 + "\n")
        f.write(f"Prompt Type: {ptype}\n")
        f.write(f"Prompt Score: {score}/100\n")
        f.write(f"Hallucination Risk: {risk}\n")
        f.write(f"Complexity: {complexity}\n")
        f.write(f"Grade: {grade}\n")
        f.write(f"Verdict: {roast}\n")

    console.print("\n[bold green]✓ Report saved as prompt_report.txt[/bold green]")