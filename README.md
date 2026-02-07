\# Endo AI Intake + Care Navigation (Grounded, Testable)



This project is a practice implementation of a \*\*ChatGPT-like consult experience\*\* for endometriosis care navigation.  

It focuses on \*\*safety, grounding, and testability\*\* — not UI.



\## What it does

1\. \*\*Intake extraction\*\*: turns chat into a structured patient profile (schema-validated)

2\. \*\*Deterministic triage\*\*: rule-based urgency + impact score (no LLM making emergency decisions)

3\. \*\*Grounded retrieval\*\*: selects vetted knowledge + verified resources

4\. \*\*Plan + clinician summary\*\*: generates patient next steps and a clinician-friendly summary

5\. \*\*Hard guardrails\*\*: fails if outputs contain disallowed diagnostic language or unknown resources

6\. \*\*Eval harness (pytest)\*\*: synthetic test cases ensure “near-zero hallucination” for resources



\## Why this is safer than a generic chatbot

\- Resource links must match verified resource IDs

\- No diagnosis output allowed (checked by guards)

\- Triage is deterministic and auditable

\- Regression tests catch safety drift when prompts/models change



\## Project structure

\- `ai/` core pipeline modules

\- `data/` knowledge base, resources, sample profiles/chats

\- `eval/` test cases + pytest pipeline tests



\## Quickstart (Windows / PowerShell)

```bash

python -m venv .venv

.\\.venv\\Scripts\\Activate.ps1

pip install -r requirements.txt

pytest



