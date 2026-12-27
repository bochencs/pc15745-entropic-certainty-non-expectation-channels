"""Numerically check the two examples in CERTAINTY.md with natural logarithms."""

from collections.abc import Callable

import numpy as np
from scipy.linalg import block_diag

rng = np.random.default_rng(15745)
theta = 0.23
j1, j2 = np.zeros((2, 4, 4))
for j_matrix, pairs in [(j1, [(0, 1), (2, 3)]), (j2, [(0, 2), (1, 3)])]:
    for i, j in pairs:
        j_matrix[i, j], j_matrix[j, i] = -1, 1


def perturbation(matrix: np.ndarray) -> np.ndarray:
    return j1 @ matrix.T @ j1.T - j2 @ matrix.T @ j2.T


def relative_entropy(first: np.ndarray, second: np.ndarray) -> float:
    values, basis = np.linalg.eigh(second)
    weights = np.diag(basis.conj().T @ first @ basis).real
    assert np.min(values) > -1e-12
    assert np.max(np.abs(weights[values <= 1e-13]), initial=0) < 1e-10
    assert abs(np.trace(first) - 1) < 1e-12 and abs(np.trace(second) - 1) < 1e-12
    spectrum = np.linalg.eigvalsh(first)
    positive = spectrum[spectrum > 1e-13]
    return positive @ np.log(positive) - weights @ np.log(values.clip(1e-13))


def domination_constant(channel: Callable, size: int) -> float:
    units = np.eye(size**2).reshape(size, size, size, size)
    choi = np.block([[channel(units[i, j]) for j in range(size)] for i in range(size)])
    omega = np.eye(size).ravel()
    assert np.linalg.eigvalsh(choi).min() > -1e-12
    vector = np.linalg.pinv(choi, hermitian=True) @ omega
    assert np.linalg.norm(choi @ vector - omega) < 1e-10
    return omega @ vector


def run(mult: np.ndarray, a: list[int], c: list[int], h: np.ndarray) -> None:
    left = len(a)
    upper = mult * np.exp(h)
    lower = (mult * np.exp(-h)).T
    values, basis = np.linalg.eig(np.block([[np.zeros((left, left)), upper],
                                          [lower, np.zeros((len(c), len(c)))]]))
    index = np.argmax(values.real)
    radius = values[index].real
    x, y = np.split(abs(basis[:, index]), [left])
    alpha = np.exp(h) * y[None, :] / (radius * x[:, None])
    beta = np.exp(-h) * x[:, None] / (radius * y[None, :])
    edges = list(np.ndindex(mult.shape))
    aa = {edge: a[edge[0]] * mult[edge] for edge in edges}
    cc = {edge: c[edge[1]] * mult[edge] for edge in edges}

    def transition(inputs: list[np.ndarray], primal: bool) -> list[np.ndarray]:
        dim = a if primal else c
        own, opposite = (0, 1) if primal else (1, 0)
        out_blocks = range(len(c) if primal else len(a))
        lengths = aa if primal else cc
        marginal = [np.zeros((n, n), complex) for n in dim]
        for t in out_blocks:
            start = 0
            for edge in (e for e in edges if e[opposite] == t):
                end = start + lengths[edge]
                block = inputs[t][start:end, start:end]
                i, j = edge
                if edge == (0, 0):
                    extra = theta * perturbation(block)
                if primal:
                    marginal[i] += np.einsum("ibjb->ij", block.reshape((a[i], mult[edge])*2))
                else:
                    marginal[j] += np.einsum("bibj->ij", block.reshape((mult[edge], c[j])*2))
                start = end
        outputs = []
        for t in out_blocks:
            terms = []
            for edge in (e for e in edges if e[opposite] == t):
                state = marginal[edge[own]]
                if primal:
                    term = np.kron(state, np.eye(mult[edge]))
                else:
                    term = np.kron(np.eye(mult[edge]), state)
                if edge == (0, 0):
                    term += extra
                terms.append((alpha if primal else beta)[edge] * term)
            outputs.append(block_diag(*terms))
        return outputs

    base = {e: np.zeros((a[e[0]], mult[e], c[e[1]]), complex) for e in edges}
    samples = []
    for e in edges:
        point = {key: val.copy() for key, val in base.items()}
        point[e][0, 0, 0] = 1
        samples.append(point)
    for count in range(100):
        z = {e: rng.standard_normal(base[e].shape) + 1j*rng.standard_normal(base[e].shape)
             for e in edges}
        if count % 5 == 0:
            z[(0, 0)].fill(0)
        norm = np.sqrt(sum(np.linalg.norm(v)**2 for v in z.values()))
        samples.append({e: v/norm for e, v in z.items()})

    entropy_errors = []
    for z in samples:
        states = []
        for j in range(len(c)):
            p = np.vstack([z[i, j].reshape(-1, c[j]) for i in range(left)])
            states.append(p @ p.conj().T)
        partners = []
        for i in range(left):
            q = np.vstack([z[i, j].reshape(a[i], -1).T for j in range(len(c))])
            partners.append(q @ q.conj().T)
        one = relative_entropy(block_diag(*states), block_diag(*transition(states, True)))
        two = relative_entropy(block_diag(*partners), block_diag(*transition(partners, False)))
        entropy_errors.append(abs(one + two - 2*np.log(radius)))

    cp_errors = []
    for primal, blocks in [(True, states), (False, partners)]:
        for t, block in enumerate(blocks):
            def channel(unit: np.ndarray) -> np.ndarray:
                inputs = [np.zeros_like(x) for x in blocks]
                inputs[t] = unit
                return transition(inputs, primal)[t].real
            cp_errors.append(abs(domination_constant(channel, len(block)) - radius**2))
    assert max(entropy_errors) < 1e-10 and max(cp_errors) < 1e-9
    print(f"lambda={radius**2:.7f} pure={len(samples)} entropy_error={max(entropy_errors):.2e}"
          f" self_blocks={len(cp_errors)} cp_error={max(cp_errors):.2e}")


run(np.array([[4], [1]]), [1, 2], [1], np.zeros((2, 1)))
for parameter in (0, .2, 1):
    run(np.array([[4, 1], [1, 2]]), [1, 2], [1, 2],
        np.array([[parameter, -parameter], [-parameter, parameter]]))


def run_deformation(b: int, h: float) -> None:
    right = (b+1)*h*(b-1-h)/(1+h)
    k = 2*right / (b*b+right + np.sqrt((b*b+right)**2 + 4*b*right))
    x = np.array([b-h, b+k])
    t = (b/x - 1)/(b-1)
    gamma = h/(b-1)
    value = b*x.sum() - h

    def first(matrix: np.ndarray) -> np.ndarray:
        terms = []
        for i, weight in enumerate(t):
            sector = matrix[b*i:b*i+b, b*i:b*i+b]
            terms.append(weight*sector + (1-weight)*np.trace(sector)*np.eye(b)/b)
        return block_diag(*terms)

    def second(blocks: list[np.ndarray]) -> list[np.ndarray]:
        total = sum(np.trace(block) for block in blocks)
        return [(x[i]*total*np.eye(b) - gamma*(np.trace(z)*np.eye(b)-z))/value
                for i, z in enumerate(blocks)]

    def sector_bound(index: int) -> float:
        def diagonal_channel(matrix: np.ndarray) -> np.ndarray:
            states = [np.zeros((b, b)) for _ in range(2)]
            states[index] = matrix
            return second(states)[index]
        return domination_constant(diagonal_channel, b)

    cp_errors = [abs(value-domination_constant(first, 2*b)),
                 abs(value-max(sector_bound(i) for i in range(2)))]
    tests = np.vstack([np.eye(2*b), rng.standard_normal((100, 2*b))+1j*rng.standard_normal((100, 2*b))])
    entropy_errors = []
    for psi in tests:
        state = np.outer(psi, psi.conj()) / np.vdot(psi, psi)
        y = [state[:b, :b], state[b:, b:]]
        one = relative_entropy(state, first(state))
        two = relative_entropy(block_diag(*y), block_diag(*second(y)))
        p = np.real([np.trace(z) for z in y])
        predicted = p @ np.log(x) - p @ np.log(p.clip(1e-200))
        entropy_errors.extend([abs(one + two - np.log(value)), abs(predicted-one)])
    print(f"b={b} h={h:.3f} lambda={value:.7f} pure={len(tests)} entropy_error={max(entropy_errors):.2e}"
          f" cp_error={max(cp_errors):.2e}")
    assert b*b+1 < value < 2*b*b and max(cp_errors) < 1e-8 and max(entropy_errors) < 1e-10


for dimension in (2, 3, 4, 6):
    for parameter in (.001, .1, .25, .5, .75, .9, .999):
        run_deformation(dimension, parameter*(dimension-1))
