# Synchronizing Counting: CS311 demonstration

A small Python companion to **Fast Matching of Regular Patterns with Synchronizing Counting**, by Lukáš Holík, Juraj Síč, Lenka Turoňová, and Tomáš Vojnar (FoSSaCS 2023, Springer, pp. 392–412).

- [Published paper](https://link.springer.com/chapter/10.1007/978-3-031-30829-1_19)
- [Technical report](https://arxiv.org/abs/2301.12851), Figure 2(c), Section 6

## Run the project

Python 3.10 or newer; no external packages. Use `py` instead of `python` on Windows if needed.

```shell
python demo.py trace 1 3
python demo.py match abab --block ab --min 2 --max 5
python -m unittest -v
```

The trace starts with {1, 3}. After a, the ordinary construction stores {2, 4} at r and {1, 3} at s. The shared construction keeps one physical set with a pending increment on r. After b, both produce {2, 4}; the ordinary route calls increment twice, while the shared route calls it once. See `DEMO_OUTPUT.txt` for the actual command output and tests.

The separate match command demonstrates exact matching for repeats of equal-width literal alternatives. Example: `--block ab --block ba --min 3 --max 5` models `(ab|ba){3,5}`. It rejects partial blocks and out-of-range counts.

## Scope

This is a teaching prototype for one fragment in the paper, with a separate restricted membership example. It does not implement the paper's general compilation algorithm, reproduce the authors' empirical study, claim a runtime speedup, or identify its fixed-width matcher as the paper's general algorithm. The unit tests compare 32 starting subsets in the trace and 8,191 binary strings in the fixed-width example.

For discussion, show the trace first, then a boundary match: one, two, five, and six repeats.

