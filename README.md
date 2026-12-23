# LLM From Scratch — Your Roadmap

Goal: understand and **build** a language model yourself, step by step — no black boxes.

Your starting point (assumed): strong maths (2nd-year CS level), basic Python.
Your advantage: maths is exactly where most LLM learners struggle. Code will be the easy part to add.

## How to use this folder

| File / folder | What it's for |
|---|---|
| `ROADMAP.md` | The full plan, phase by phase, with checkpoints |
| `SETUP_ACCOUNTS.md` | GitHub / LeetCode / Kaggle / Hugging Face — accounts only you can create |
| `papers/` | 10 core papers, already downloaded (see `papers/README.md`) |
| `code/` | Exercises you build phase by phase |
| `practice/` | LeetCode plan (short notes, not a grind) |
| `notes/` | One note per paper / concept — copy the template |
| `requirements.txt` | Python packages per phase |

## Your environment (already set up)

- Python 3.14 in an isolated venv: activate with

  ```bash
  cd llm-learning-from-scratch
  source .venv/bin/activate
  ```

- No separate "compiler" needed: Python is interpreted. `pip` lives inside the venv.
- PyTorch is deliberately **not** installed yet — you install it in Phase 5, when you understand what it's doing for you. Instructions are in `ROADMAP.md`.

## The one rule

Write it from scratch first (NumPy), *then* use the library version.
If you can't explain a thing with maths + 20 lines of NumPy, you don't understand it yet — that's your checkpoint signal.
