"""CPU neural autoencoder with a bounded, non-executable JSON artifact."""

import hashlib
import json
from pathlib import Path

import numpy as np

FEATURES = (
    "arrivals",
    "previous_arrivals",
    "app_entries",
    "login_401",
    "missing_404",
    "app_5xx",
    "mean_service_ms",
    "capacity_rejects",
    "client_active_peak",
    "body_bytes",
)
SHAPES = ((10, 12), (12,), (12, 4), (4,), (4, 12), (12,), (12, 10), (10,))
SEED = 73


def strict_vector(rows):
    x = np.asarray(rows, dtype=np.float64)
    if (
        x.ndim != 2
        or x.shape[1] != len(FEATURES)
        or not np.isfinite(x).all()
        or np.abs(x).max(initial=0) > 1e8
    ):
        raise ValueError("invalid_feature_matrix")
    return x


def forward(x, arrays):
    a, b, c, d, e, f, g, h = arrays
    hidden = np.tanh(x @ a + b)
    encoded = np.tanh(hidden @ c + d)
    decoded = np.tanh(encoded @ e + f)
    return decoded @ g + h, hidden, encoded, decoded


class Model:
    def __init__(self, item):
        required = {"features", "weights", "center", "scale", "threshold", "training"}
        if type(item) is not dict or set(item) != required or item["features"] != list(FEATURES):
            raise ValueError("unknown_feature_schema")
        if type(item["weights"]) is not list or len(item["weights"]) != len(SHAPES):
            raise ValueError("invalid_weight_count")
        self.arrays = tuple(np.asarray(w, dtype=np.float64) for w in item["weights"])
        self.center, self.scale = (np.asarray(item[k], dtype=np.float64) for k in ("center", "scale"))
        self.threshold = item["threshold"]
        if (
            any(
                w.shape != s or not np.isfinite(w).all() or np.abs(w).max() > 100
                for w, s in zip(self.arrays, SHAPES, strict=True)
            )
            or any(v.shape != (len(FEATURES),) or not np.isfinite(v).all() for v in (self.center, self.scale))
            or (self.scale < 0.25).any()
            or type(self.threshold) not in {float, int}
            or not 0 < self.threshold <= 1_000_000
        ):
            raise ValueError("invalid_model_values")

    @classmethod
    def load(cls, path):
        with Path(path).open("rb") as handle:
            raw = handle.read(65537)
        if len(raw) > 65536:
            raise ValueError("oversized_model")
        return cls(json.loads(raw))

    def scores(self, rows):
        x = (strict_vector(rows) - self.center) / self.scale
        error = np.mean((forward(x, self.arrays)[0] - x) ** 2, axis=1)
        if not np.isfinite(error).all():
            raise ValueError("invalid_scores")
        return error


def train(data_path, output):
    raw = Path(data_path).read_bytes()
    runs = json.loads(raw)
    if (
        runs["features"] != list(FEATURES)
        or not runs["train"]
        or not runs["validation"]
        or {r["seed"] for r in runs["train"]} & {r["seed"] for r in runs["validation"]}
    ):
        raise ValueError("invalid_training_split")
    train_x, val_x = [
        strict_vector([row for run in runs[split] for row in run["windows"]])
        for split in ("train", "validation")
    ]
    center = train_x.mean(axis=0)
    scale = np.maximum(train_x.std(axis=0), 0.25)
    x, v = ((rows - center) / scale for rows in (train_x, val_x))
    rng = np.random.default_rng(SEED)
    weights = [rng.normal(0, 0.22, s) if len(s) == 2 else np.zeros(s) for s in SHAPES]
    best, best_loss, wait, history = None, float("inf"), 0, []
    for _ in range(220):
        y, a, b, c = forward(x, weights)
        delta = 2 * (y - x) / y.size
        dc = (delta @ weights[6].T) * (1 - c * c)
        db = (dc @ weights[4].T) * (1 - b * b)
        da = (db @ weights[2].T) * (1 - a * a)
        grads = (x.T @ da, da.sum(0), a.T @ db, db.sum(0), b.T @ dc, dc.sum(0), c.T @ delta, delta.sum(0))
        weights = [w - 0.035 * dw for w, dw in zip(weights, grads, strict=True)]
        loss = float(np.mean((forward(v, weights)[0] - v) ** 2))
        history.append(loss)
        if loss < best_loss - 0.00001:
            best, best_loss, wait = weights, loss, 0
        else:
            wait += 1
            if wait == 22:
                break
    residual = np.mean((forward(v, best)[0] - v) ** 2, axis=1)
    item = {
        "features": list(FEATURES),
        "weights": [w.tolist() for w in best],
        "center": center.tolist(),
        "scale": scale.tolist(),
        "threshold": max(0.01, float(np.quantile(residual, 0.99)) * 1.25),
        "training": {
            "seed": SEED,
            "numpy": np.__version__,
            "data_sha256": hashlib.sha256(raw).hexdigest(),
            "epochs": len(history),
            "validation_loss": history,
            "train_windows": len(x),
            "validation_windows": len(v),
        },
    }
    reference = Model(item).scores(val_x)
    with Path(output).open("x", encoding="utf-8") as handle:
        json.dump(item, handle, indent=2, allow_nan=False)
    actual = Model.load(output).scores(val_x)
    if not np.allclose(reference, actual, rtol=0, atol=1e-12):
        raise ValueError("reload_mismatch")
    return {
        "epochs": len(history),
        "threshold": item["threshold"],
        "max_reload_difference": float(np.abs(reference - actual).max()),
        "model_sha256": hashlib.sha256(Path(output).read_bytes()).hexdigest(),
    }
