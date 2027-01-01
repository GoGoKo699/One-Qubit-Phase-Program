# Reproduction

## [Exact phase retrieval with a two-dimensional quantum memory](../science/result.md)

Run `python3 verification/check.py` from the repository root with Python 3.11 and numpy. Successful execution ends without an assertion failure. The finite examples exercise the calculation under the assumptions on the linked page. The general conclusion uses the proof there.

## [Protecting data on rejection](../science/gentle-retrieval.md)

Run `python3 verification/check_gentle.py` with Python 3.11 and NumPy. The [calculation](check_gentle.py) factors each storage Gram into two rows, checks instrument completeness and builds the accepted and rejected Choi matrices from the physical outputs for five phases. It checks the conditional error on a Bell input, including the two-call case with δ = 0.1. The 28 instruments span seven query counts and four positive tolerances. The finite tests do not prove the converse.

```text
28 storage instruments and 140 pairs of accepted and rejected Choi matrices passed.
```
