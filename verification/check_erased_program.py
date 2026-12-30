"""Check erased-bit compatibility and the one-qubit sine stability bound."""
import numpy as np


if __name__ == "__main__":
    rng = np.random.default_rng(42)
    c = .25 - 1 / np.pi**2
    for n in [5, 12, 45, 120, 1000]:
        w = rng.dirichlet(np.ones(n + 1))
        l = np.arange(n)
        g = np.sqrt(2 / n) * np.sin((l + 1) * np.pi / n)
        g[-1] = 0
        compatibility = 0
        means = []
        for b in [0, 1]:
            x = (l + b) / n
            test = (b - x) * np.sign(x - .5)
            mass = w[l + b] * (x if b else 1 - x)
            compatibility += mass @ test
            means.append(g**2 @ test)
        assert abs(compatibility) < 1e-12
        for t in [0, .001, .01, 1]:
            f = g + t * (rng.normal(size=n) + 1j * rng.normal(size=n))
            f[-1] = 0
            f /= np.linalg.norm(f)
            deficit = 1 - (abs(f) @ g)**2
            delta = np.sqrt(1 - abs(np.vdot(f[1:], f[:-1]))**2)
            a = np.pi / n
            assert delta + 1e-10 >= np.sin(a) + (np.sin(2*a) - np.sin(a)) * deficit
        print("N, two sine test means", n, means)
    assert max(abs(m + c) for m in means) < .002
    print("lower bound", np.pi * (1 + 4*c**2 / 9))
