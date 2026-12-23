# Roadmap: Basic Python + Strong Maths → Building LLMs

Pace assumes ~1–2 hrs/day. Adjust weeks freely; phases matter, dates don't.
**Optional tools become needed only at the phase marked.**

---

## Phase 0 — Setup (2–3 days)
- [ ] Create accounts (see `SETUP_ACCOUNTS.md`): GitHub, LeetCode, Kaggle, Hugging Face, Google Colab (free GPU later)
- [ ] `git init` this folder, make your first commit, push to GitHub
- [ ] Activate venv, confirm: `python -c "import numpy; print(numpy.__version__)"`
- [ ] Editor: VS Code (optional but recommended) or any editor + terminal

## Phase 1 — Python for ML + NumPy (2–3 weeks)
Core skills: functions/classes, comprehensions, broadcasting, vectorisation (no loops over arrays), plotting.
- Build: matrix operations, softmax, cross-entropy — all in NumPy, by hand
- Files: `code/01_python_numpy/`
- Checkpoint: explain broadcasting shapes; vectorise a loop without looking anything up

## Phase 2 — Maths for ML, applied (run in parallel, ~2 weeks)
You know the theory; now pin it to ML objects:
- Linear algebra: eigenvectors → PCA; rank/null space → why embeddings work
- Calculus: Jacobian/chain rule → backprop (derive it on paper once)
- Probability: Bayes, MLE, distributions; entropy + KL divergence → loss functions
- Checkpoint: derive gradient of softmax+cross-entropy yourself

## Phase 3 — Classic ML from scratch (3–4 weeks)
No sklearn until you've built it:
- Linear & logistic regression, gradient descent (batch/stochastic/Adam intuition)
- PCA, k-means — from scratch, then compare with sklearn
- Checkpoint: loss curves you can explain; when does logistic regression fail?

## Phase 4 — Neural nets from scratch (NumPy) (2–3 weeks)
- MLP forward/backward pass by hand, manual backprop, mini autograd sketch
- Activation functions, initialisation (Xavier/He — why?), vanishing gradients
- Checkpoint: train a tiny MLP on a toy dataset with only NumPy

## Phase 5 — PyTorch (3–4 weeks)
```bash
pip install torch   # CPU for now; GPU/Colab instructions when you reach Phase 7
```
- Tensors, autograd, `nn.Module`, training loop, DataLoaders
- Rebuild your Phase 3–4 models in PyTorch; compare
- Brief tour: CNNs, RNNs (historical context for sequences)
- Checkpoint: training loop written from memory

## Phase 6 — Sequences → Transformer → mini-GPT (4–5 weeks) ⭐ core phase
- Tokenisation: character-level first, then BPE intuition
- Embeddings, positional encoding, **scaled dot-product attention** (derive it)
- Build encoder/decoder blocks, then a decoder-only GPT from scratch
- Train on a small text corpus (e.g. tiny Shakespeare); watch loss/perplexity
- Files: `code/06_transformer_gpt/` — papers: Attention (1706.03762), GPT-2 (2004.11632)
- Checkpoint: explain why attention is /√d, why causal masking, why LayerNorm

## Phase 7 — How real LLMs are trained (3–4 weeks)
- Scaling laws (paper 2001.08361), Chinchilla intuition, data quality/mixtures
- Pretraining at small scale yourself; tokenisers (Hugging Face `tokenizers`)
- GPU concepts: batching, mixed precision, gradient checkpointing (concepts, not yet large runs)
- Use free Colab GPU for anything too big for your machine
- Checkpoint: given a compute budget, roughly pick model size + tokens

## Phase 8 — Fine-tuning & alignment (3 weeks)
- SFT on an instruction dataset for a small open model (Hugging Face `transformers`)
- LoRA / QLoRA (paper 2106.09685) — implement LoRA's math yourself first
- RLHF vs DPO (papers 2203.15556, 2305.18290): concepts + small DPO run
- Checkpoint: explain rank-r update ΔW = BA and why freezing W matters

## Phase 9 — Inference & evaluation (2 weeks)
- Generation: greedy, temperature, top-k/top-p; KV cache (why it's needed)
- Metrics: perplexity, BLEU intuition, benchmark pitfalls/contamination
- Try running a small model locally (e.g. Ollama / llama.cpp) — see what quantisation trades off
- Checkpoint: explain time-to-first-token vs tokens/sec

## Phase 10 — Portfolio (ongoing)
Publish 3 things on GitHub, each with a README explaining the maths:
1. Transformer/GPT from scratch (Phase 6)
2. A fine-tuned small model with eval results (Phase 8)
3. One original mini-project (your idea, small scope)
Plus: short write-ups in `notes/` — writing is how you prove understanding.

## Daily LeetCode (parallel, 20–30 min max)
See `practice/README.md`. Goal is fluency, not a contest streak — it supports interviews and sharpens Python.
