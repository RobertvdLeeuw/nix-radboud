from itertools import product

from hittingsets import run_hitting_set_algorithm

cs1 = [[1, 2, 3], [3, 4, 5], [8, 5]]
hs1 = [[8, 1, 4], [8, 2, 4], [8, 3], [1, 5], [2, 5], [3, 5]]

cs2 = [[1, 4, 9], [3, 4, 5], [8, 9]]
hs2 = [[8, 1, 3], [8, 1, 5], [8, 4], [9, 3], [9, 4], [9, 5]]

cs3 = [[3, 5, 8], [3, 4, 5], [8, 9]]
hs3 = [[8, 3], [8, 4], [8, 5], [9, 3], [9, 5]]

for cs, hs in zip([cs1, cs2, cs3], [hs1, hs2, hs3]):
    for prune, mrv, degree in product([True, False], repeat=3):
        _, result = run_hitting_set_algorithm(cs, prune=prune, mrv=mrv, degree=degree)

        if diff := [s for s in result if s not in hs]:
            print(f"Unexpected extra hitting sets in result: {diff}")

        if diff := [s for s in hs if s not in result]:
            print(f"Missing hitting sets from result: {diff}")
