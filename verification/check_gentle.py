"""Build a two-row memory and contract both flags on a normalized Bell input."""
import numpy as np


def near(actual, expected):
    np.testing.assert_allclose(actual, expected, atol=2e-10, rtol=2e-10)


def projector(x):
    return np.outer(x, x.conj())


def trial(n, delta):
    k = np.arange(n + 1)
    roots = np.exp(2j * np.pi * np.outer(k, k) / (n + 1))
    f = np.r_[np.sin((k[:-1] + 1) * np.pi / (n + 1)), 0.]
    f /= np.linalg.norm(f)
    g = np.roll(f, 1)
    a, b = projector(f), projector(g)
    lam, vec = np.linalg.eigh(a - b)
    v = vec[:, [0, -1]]
    t = np.sin(np.pi / (n + 1))
    near(lam[[0, -1]], [-t, t])
    h = t / (2 * np.sqrt(delta * (1 - delta)))
    gram = (a + b + h * v @ v.T) / 2
    w = np.linalg.cholesky(v.T @ gram @ v).T @ v.T
    near(w.T @ w, gram)
    amp = np.sqrt(np.diag(gram))
    storage = [w * row / amp for row in roots / np.sqrt(n + 1)]
    near(sum(m.conj().T @ m for m in storage), np.eye(n + 1))
    # The decoder acts on a two-dimensional register, even when n is large.
    right = np.linalg.pinv(w)
    good = np.array([f, g]) @ right
    bad = []
    for bit, success in enumerate((a, b)):
        diag = v.T @ (gram - success) @ v
        near(diag, np.diag(np.diag(diag)))
        assert np.min(np.diag(diag)) >= -1e-12
        weights = np.diag(diag).copy()
        weights[abs(weights) < 1e-12] = 0
        reject = np.diag(np.sqrt(weights)) @ v.T @ right
        near(projector(good[bit]) + reject.T @ reject, np.eye(2))
        bad.append(reject)

    def bell(z):
        return np.array([1, 0, 0, z]) / np.sqrt(2)

    for theta in (0., .217, 1.91, np.pi, 5.3):
        z = np.exp(1j * theta)
        query = amp * z**k / np.linalg.norm(amp)
        yes = np.zeros((4, 4), complex)
        no = np.zeros_like(yes)
        for phases, m in zip(roots, storage):
            qubit = m @ query
            out = good @ qubit
            out[1] *= phases[1].conj()
            yes += projector(np.array([out[0], 0, 0, out[1]])) / 2
            # Trace the rejection environment. Leave the phase label uncorrected.
            for x, y in zip(bad[0] @ qubit, bad[1] @ qubit):
                no += projector(np.array([x, 0, 0, y])) / 2
        near(yes, projector(bell(z)) / (1 + h))
        near(no.trace(), h / (1 + h))
        normalized = no / no.trace()
        near(normalized, (1 - delta) * projector(bell(1)) + delta * projector(bell(-1)))
        near(sum(abs(np.linalg.eigvalsh(normalized - projector(bell(1))))) / 2, delta)
        if n == 2 and delta == .1:
            near(yes.trace() / no.trace(), .6 / np.sin(np.pi / 3))
            near(2 * normalized[0, 3], .8)


if __name__ == '__main__':
    for n in (1, 2, 3, 5, 9, 16, 32):
        for delta in (.001, .1, .25, .5):
            trial(n, delta)
    print("28 storage instruments and 140 pairs of accepted and rejected Choi matrices passed.")
