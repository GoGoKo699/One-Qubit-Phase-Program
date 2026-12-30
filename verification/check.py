"""Construct the actual two-row instrument and its delayed action. Needs NumPy."""
import numpy as np


def test(n):
    k = np.arange(n+1)
    f = np.sin(np.pi*(k+1)/(n+1))
    f[-1] = 0
    f /= np.linalg.norm(f)
    g = np.roll(f,1)
    A, B = np.outer(f,f), np.outer(g,g)
    l, U = np.linalg.eigh(A-B)
    G = B+(U*np.maximum(l,0))@U.T
    t = np.trace(G)
    l, U = np.linalg.eigh(G)
    W = np.sqrt(l[-2:,None])*U[:,-2:].T
    assert np.linalg.norm(W.T@W-G) < 1e-10
    # Two data-controlled contractions. A coherent input checks their relative phase.
    rows = np.stack((f,g))@np.linalg.pinv(W)
    assert np.linalg.norm(rows, axis=1).max() <= 1+1e-10
    assert np.linalg.eigvalsh(.99*G-A)[0] < -1e-4
    Ms = [(xi, W*(xi**k/np.sqrt((n+1)*G.diagonal())))
          for xi in np.exp(2j*np.pi*k/(n+1))]
    complete = sum(M.conj().T@M for _, M in Ms)
    assert np.linalg.norm(complete-np.eye(n+1)) < 1e-9
    for theta in (0, .94, 4.5):
        z = np.exp(1j*theta)
        query = np.sqrt(G.diagonal()/t)*z**k
        channel = np.zeros((2,2), dtype=complex)
        for xi, M in Ms:
            a,b = rows@(M@query)
            # The normalized Choi state lives in span{|00>, |11>}.
            v = np.array([a,b/xi])/np.sqrt(2)
            channel += np.outer(v,v.conj())
        ideal = np.array([1,z])/np.sqrt(2)
        success = 1/(1+np.sin(np.pi/(n+1)))
        assert np.linalg.norm(channel-success*np.outer(ideal,ideal.conj())) < 1e-10
    print(n, round(success, 9))


if __name__ == "__main__":
    for N in (1,2,4,9,32):
        test(N)
