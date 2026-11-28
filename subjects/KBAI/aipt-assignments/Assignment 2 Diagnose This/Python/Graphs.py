from copy import deepcopy
from glob import glob
from os.path import join

import matplotlib.pyplot as plt
import pandas as pd
from circuitplotter import plot_circuit
from conflictsets import ConflictSetRetriever
from guesscomponentsgame import choose_components, score_function
from hittingsets import EvalLimit, get_eval_count, run_hitting_set_algorithm

HEURISTICS = ("mrv", "prune", "degree")

n_set_tests, n_evals = [], []
leave_one_out = True

unique_to_test = (
    [HEURISTICS[:i] + HEURISTICS[i + 1 :] for i in range(len(HEURISTICS))]
    if leave_one_out
    else [[h] for h in HEURISTICS]
)

# for idx in range(1, 8):
#     document = f"circuit{idx}.txt"
#     name = f"Circuit {idx}"
#
#     csr = ConflictSetRetriever(join("circuits", document))
#     conflict_sets = csr.retrieve_conflict_sets()

from pprint import pprint
from random import sample, seed

import numpy as np

rng = np.random.default_rng(1)

for i in range(5):
    conflict_sets = [sample(range(0, 10), rng.integers(5, 9)) for _ in range(rng.integers(6, 9))]

    pprint(conflict_sets)

    for heuristics in (
        [],
        *unique_to_test,
        HEURISTICS,
    ):
        name = f"Random ({len(conflict_sets)} CS, avg len {np.mean([len(cs) for cs in conflict_sets]):.1f})"

        if len(heuristics) == len(HEURISTICS):
            heuristics_formatted = "all"
        elif len(heuristics) == 0:
            heuristics_formatted = "none"
        elif len(heuristics) == 1:
            heuristics_formatted = heuristics[0]
        else:
            missing = [h for h in HEURISTICS if h not in heuristics][0]
            heuristics_formatted = "all but " + missing

        print(f"---------- {name} ({heuristics_formatted}) start ----------")

        try:
            hitting_sets, minimal_hitting_sets = run_hitting_set_algorithm(
                conflict_sets, **{h: True for h in heuristics}
            )
        except EvalLimit:
            pass
        except:
            raise

        print(f"---------- {name} ({heuristics_formatted}) end ------------")

        set_tests, evals = get_eval_count()
        n_set_tests.append((name, heuristics_formatted, set_tests))
        n_evals.append((name, heuristics_formatted, evals))


def heuristic_key(label: str) -> tuple[int, str]:
    if label == "none":
        return (0, "")
    return (label.count("+") + 1, label)


# grouped barplot: Y = eval count, X ticks = name, X-group = heuristics
for label, data in [("Evaluation count", n_evals), ("Set hit tests", n_set_tests)]:
    df = pd.DataFrame(data, columns=["circuit", "heuristics", label])
    print(df)
    pivot = df.pivot(index="circuit", columns="heuristics", values=label)
    pivot = pivot[sorted(pivot.columns, key=heuristic_key)]

    ax = pivot.plot(kind="bar", figsize=(12, 6), width=0.8)
    ax.set(xlabel="Circuit", ylabel=label, yscale="log")
    ax.legend(title="Heuristics")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(f"./graphs/bar-{label}{'-one-missing' if leave_one_out else ''}.png")

print(df)
