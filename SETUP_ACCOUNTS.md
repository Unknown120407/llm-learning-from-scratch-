# Accounts you must create yourself

I can't create these for you — each needs *your* email, password, and (for GitHub) 2FA.
Each takes ~2 minutes. Do them in this order:

## 1. GitHub — https://github.com → "Sign up"
- Use a personal email you'll keep. Enable 2FA (authenticator app) when prompted.
- Then push this project:
  ```bash
  cd llm-learning-from-scratch
  git init && git add . && git commit -m "start LLM from scratch journey"
  # On github.com: New repository → name it llm-learning-from-scratch → Create
  git remote add origin https://github.com/<YOUR-USERNAME>/llm-learning-from-scratch.git
  git branch -M main && git push -u origin main
  ```
- Note: `.venv/` and large files should not be committed — a `.gitignore` is included.

## 2. LeetCode — https://leetcode.com → profile icon → Sign up
- Free account is enough. Start with the plan in `practice/README.md`.
- Don't pay for Premium yet — decide after 1 month if you want it.

## 3. Kaggle — https://www.kaggle.com
- Needed later (Phase 5+) for datasets + free GPU notebooks. Create now, use later.

## 4. Hugging Face — https://huggingface.co
- Needed from Phase 7 for models/datasets/tokenizers. Create now, use later.
- Later you'll make an access token (Settings → Access Tokens) for downloads — never share it.

## 5. Google Colab — https://colab.research.google.com
- No signup beyond a Google account. Free GPU tier for Phase 7–8 experiments.

## Optional later
- arXiv account: only for paper alerts/bookmarks — not required; papers are downloaded.
- VS Code: https://code.visualstudio.com (recommended editor)
- Ollama (Phase 9): https://ollama.com — run small LLMs locally.

⚠️ Never share passwords or tokens with anyone, including me. Paste only code/errors.
