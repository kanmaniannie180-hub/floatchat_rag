"""Retrieval metrics and cluster bootstrap. Binary relevance.

A ranking is a list of chunk ids, best first; `relevant` is a non-empty set.
"""
import math

import numpy as np


def precision_at(ranking, relevant, k):
    """Relevant results in the top k, divided by k (also when fewer are returned)."""
    return sum(c in relevant for c in ranking[:k]) / k


def recall_at(ranking, relevant, k):
    return sum(c in relevant for c in ranking[:k]) / len(relevant)


def mrr(ranking, relevant, k):
    """1 / rank of the first relevant result within the top k, else 0."""
    for rank, cid in enumerate(ranking[:k], start=1):
        if cid in relevant:
            return 1.0 / rank
    return 0.0


def ndcg_at(ranking, relevant, k):
    dcg = sum(1 / math.log2(i + 2) for i, c in enumerate(ranking[:k]) if c in relevant)
    best = sum(1 / math.log2(i + 2) for i in range(min(k, len(relevant))))
    return dcg / best


def bootstrap_weights(groups, reps, seed):
    """Weights for a cluster bootstrap: whole groups are drawn with replacement.

    Returns (reps, n) counts, one column per question in the order of `groups`.
    Paraphrase pairs share a group, so they are drawn together."""
    names = sorted(set(groups))
    column = np.array([names.index(g) for g in groups])
    rng = np.random.default_rng(seed)
    draws = rng.multinomial(len(names), [1 / len(names)] * len(names), size=reps)
    return draws[:, column].astype(np.float64)


def mean_ci(values, weights, level=0.95):
    """(mean, low, high): percentile interval of the weighted means."""
    values = np.asarray(values, dtype=np.float64)
    means = weights @ values / weights.sum(axis=1)
    low, high = np.quantile(means, [(1 - level) / 2, 1 - (1 - level) / 2])
    return float(values.mean()), float(low), float(high)
