# 🧬 PromptLens

<p align="center">
  <h2 align="center">Analyze AI Prompts Like a Prompt Engineer 🚀</h2>
  <p align="center">
    Transform ordinary prompts into high-quality AI instructions with intelligent analysis, scoring, and actionable improvements.
  </p>
</p>

---

## 🌟 What is PromptLens?

PromptLens is a terminal-based AI Prompt Analyzer built with Python.

Instead of simply asking an AI a question, PromptLens helps you understand **how good your prompt actually is** before sending it to an AI model.

It analyzes prompt quality, estimates prompt complexity, detects missing components, evaluates hallucination risk, generates improvement suggestions, and even gives your prompt a humorous roast.

Think of it as a **spell checker for prompt engineering.**

---

# ✨ Features

## 🧠 Intelligent Prompt Classification

Automatically identifies the intent of your prompt.

Supported categories include:

* 💻 Coding
* ✍️ Writing
* 📈 Marketing
* 🔬 Research
* 🌍 General Purpose

---

## 📊 Prompt Quality Score

Every prompt receives a score out of **100** based on multiple quality indicators.

PromptLens evaluates:

* Context
* Constraints
* Examples
* Output Format
* Target Audience

---

## ⚠️ Hallucination Risk Detection

PromptLens estimates how likely your prompt is to encourage unreliable AI responses.

Risk Levels

* 🟢 Low
* 🟡 Medium
* 🔴 High

---

## 📈 Prompt Complexity Analysis

Classifies prompts as:

* Simple
* Intermediate
* Advanced

This helps estimate how detailed and structured the prompt is.

---

## 🎯 AI Confidence

Calculates an estimated confidence score based on the overall quality of the prompt.

---

## ⭐ Component Breakdown

Every important part of your prompt is individually rated.

Example:

```text
Context          ★★★★★
Constraints      ★★★★☆
Examples         ★★☆☆☆
Output Format    ★★★★★
Audience          ★★★☆☆
```

---

## 💡 Smart Suggestions

PromptLens doesn't just score your prompt—it explains how to improve it.

Suggestions include:

* Add more context
* Define constraints
* Include examples
* Specify output format
* Mention the target audience

---

## 😂 Prompt Roast

Every prompt receives a fun verdict.

Examples:

> "This prompt is cleaner than most production prompts."

or

> "This prompt has the structure of wet spaghetti 🍝"

---

## 📄 Report Export

Save the complete analysis into a text report for later reference.

---

# 🚀 Demo Workflow

```text
Launch PromptLens
        │
        ▼
Paste AI Prompt
        │
        ▼
Prompt Analysis
        │
        ▼
Prompt Classification
        │
        ▼
Quality Score
        │
        ▼
Hallucination Risk
        │
        ▼
Component Ratings
        │
        ▼
Suggestions
        │
        ▼
Final Verdict
        │
        ▼
Export Report
```

---

# 💻 Example

### Input

```text
Write a FastAPI application for a bookstore.
```

### Output

```text
🧬 PromptLens Report

Prompt Type
Coding

Prompt Score
92 / 100

AI Confidence
97%

Hallucination Risk
🟢 Low

Complexity
Advanced

Component Ratings

★★★★★ Context
★★★★☆ Constraints
★★★★★ Output Format

Suggestions

✓ Add example input
✓ Specify audience

Final Grade

🧠 A+

Roast

"This prompt is cleaner than most production prompts."
```

---

# 🏗️ Project Structure

```text
PromptLens
│
├── main.py
├── README.md
├── requirements.txt
└── .gitignore
```

---

# ⚙️ Installation

```bash
git clone https://github.com/codedivaa/PromptLens.git

cd PromptLens

python3 -m venv venv

source venv/bin/activate

pip install -r requirements.txt
```

---

# ▶️ Run

```bash
python main.py
```

---

# 🛠️ Built With

* 🐍 Python
* 🎨 Rich
* 📊 Terminal UI
* 📝 Regular Expressions

---

# 🌈 Why PromptLens?

Prompt engineering has become one of the most valuable AI skills.

PromptLens helps developers create prompts that are:

* More structured
* More reliable
* Easier for AI models to understand
* Less likely to produce hallucinated responses

Instead of guessing why an AI response wasn't good, PromptLens highlights what your prompt is missing and suggests practical improvements.

---

# 🚀 Future Roadmap

* ⬜ Support prompt files (`.txt` / `.md`)
* ⬜ Prompt comparison mode
* ⬜ Prompt history
* ⬜ PDF report export
* ⬜ Multi-model prompt optimization
* ⬜ Prompt templates
* ⬜ Prompt readability analysis
* ⬜ Local AI-powered prompt improvements

---

# 🤝 Contributing

Ideas, suggestions, and pull requests are always welcome.

If PromptLens helped you write better prompts, consider giving the repository a ⭐ and sharing your feedback!

---

<p align="center">
Made with ❤️, Python 🐍, and lots of prompt engineering.
</p>
