# DPLL SAT Solver with a Polarity-Bias Branching Heuristic

A Python implementation of the DPLL algorithm for the Boolean satisfiability problem (SAT), with a custom branching heuristic that roughly halves solving time on satisfiable instances compared with classic DPLL.

Project for the Artificial Intelligence course at the Università degli Studi di Firenze, by **Gabriele Lulli** (December 2025).

## What it does

The solver reads formulas in conjunctive normal form (CNF) from DIMACS files and decides whether they are satisfiable. It comes in two versions:

- **Classic DPLL**: pure-symbol elimination, unit propagation and backtracking. When neither rule applies, it branches on the first unassigned variable.
- **DPLL variant**: same rules, but it branches on the variable chosen by a custom heuristic.

### The heuristic

Before solving, the variant computes two static indices for every variable *x*:

- **Occurrences**: how many clauses contain *x*.
- **Polarity bias**: occ(*x*) − occ(¬*x*), the gap between positive and negated occurrences.

When branching, it picks the unassigned variable with the largest absolute bias (the one "closest to being pure") and tries first the value that satisfies the most clauses. If every remaining variable has a bias of 0, it falls back to the most frequent one. The idea is to explore first the branches that simplify the formula the most.

## Results

Benchmarks on three Random-3-SAT sets from [SATLIB](https://www.cs.ubc.ca/~hoos/SATLIB/benchm.html), 1,000 instances each, all generated in the phase-transition region:

| Test set | Instances | Classic DPLL (avg) | Variant (avg) | Speed-up |
|---|---|---|---|---|
| uf20-91 (20 variables, 91 clauses) | 1,000 satisfiable | 0.0079 s | 0.0039 s | 2.0× |
| uf50-218 (50 variables, 218 clauses) | 1,000 satisfiable | 0.738 s | 0.271 s | 2.7× |
| uuf50-218 (50 variables, 218 clauses) | 1,000 unsatisfiable | 1.887 s | 1.609 s | 1.2× |

The heuristic helps most on satisfiable instances, where a good branching order reaches a model sooner. On unsatisfiable instances the solver has to explore the whole search tree anyway, so the gain is small. Tests ran on an Intel Core i7-11800H with 8 GB of RAM, Windows 11.

## Project structure

| File | Role |
|---|---|
| `AIProject_main.py` | Runs the benchmarks: parses every `.cnf` file in a folder, solves it, checks the result and reports time and accuracy |
| `AIProject_DPLL.py` | Classic DPLL |
| `AIProject_DPLLvariant.py` | DPLL with the polarity-bias heuristic |
| `AIProject_Functions.py`, `AIProject_Functionsvariant.py` | Satisfiability check, pure symbols, unit clauses and (variant) the branching heuristic |
| `AIProject_Dimacs.py`, `AIProject_Dimacsvariant.py` | DIMACS parser and formula class; the variant also builds the occurrence and bias indices |
| `uf20-91/`, `uf50-218/`, `uuf50-218/` | SATLIB benchmark instances |
| `AI_Project_GabrieleLulli.pdf` | Full report: algorithm, heuristic, implementation and results |

## How to run

**Requirements:** Python 3 (Matplotlib only if you want the plots).

1. In `AIProject_main.py`, set the `folders` list to the paths of the benchmark folders on your machine, each with its expected result (`True` for satisfiable sets, `False` for unsatisfiable ones).
2. Choose the version in the first import line of `AIProject_main.py`: `from AIProject_DPLLvariant import *` for the variant, `from AIProject_DPLL import *` for classic DPLL.
3. Run it:

```bash
python AIProject_main.py
```

For each folder the script prints the total time, the average time per instance and the accuracy, meaning the share of instances whose result matches the expected one. A correct solver scores 100%.

Lines marked `#f` produce the performance plots. Uncomment them to generate the charts.

## Reference

S. Russell and P. Norvig, *Artificial Intelligence: A Modern Approach*, 4th ed., Pearson, 2021, ch. 7.6.
