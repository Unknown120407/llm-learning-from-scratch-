"""Phase 1 starter exercises — implement each function with NumPy (no loops over rows).

Run:  python exercises.py
Expected: all checks print PASS.
"""
import numpy as np


def softmax(x: np.ndarray) -> np.ndarray:
    """Softmax along the last axis. TODO: subtract max for numerical stability."""
    raise NotImplementedError


def cross_entropy(probs: np.ndarray, targets: np.ndarray) -> float:
    """Mean cross-entropy. probs: (N, C) probabilities, targets: (N,) class indices."""
    raise NotImplementedError


def matmul_demo(A: np.ndarray, B: np.ndarray) -> np.ndarray:
    """Return A @ B, asserting shapes are compatible. TODO."""
    raise NotImplementedError


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    x = rng.normal(size=(4, 5))
    p = softmax(x)
    assert p.shape == x.shape
    assert np.allclose(p.sum(axis=1), 1.0), "rows must sum to 1"
    print("softmax PASS")

    labels = np.array([0, 2, 4, 1])
    loss = cross_entropy(p, labels)
    assert loss > 0
    print(f"cross_entropy PASS (loss={loss:.4f})")

    out = matmul_demo(rng.normal(size=(3, 4)), rng.normal(size=(4, 2)))
    assert out.shape == (3, 2)
    print("matmul_demo PASS")
