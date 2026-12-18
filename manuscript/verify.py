from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb


def colour_count(edges):
    colours = []

    def colour(index, limit):
        if index == len(edges):
            return True
        for choice in range(limit):
            if all(choice != previous or not (edges[index] & edges[prior])
                   for prior, previous in enumerate(colours)):
                colours.append(choice)
                if colour(index + 1, limit):
                    return True
                colours.pop()
        return False

    return next(limit for limit in range(len(edges) + 1) if colour(0, limit))


def require(condition, case):
    if not condition:
        raise AssertionError(case)


sample_count = threshold_count = 0
for vertices in range(1, 5):
    for width in range(1, vertices + 1):
        possible = tuple(map(frozenset, combinations(range(vertices), width)))
        single = Fraction(width, vertices)
        overlap = 1 - Fraction(comb(vertices - width, width), len(possible))
        union = Fraction(width * width, vertices)
        require(overlap <= union, (vertices, width))
        for draws in range(5):
            counts = Counter(colour_count(edges) for edges in product(possible, repeat=draws))
            total = len(possible) ** draws
            require(sum(counts.values()) == total, (vertices, width, draws))
            sample_count += total
            for threshold in range(-1, draws + 1):
                key = vertices, width, draws, threshold
                tail = Fraction(sum(count for colours, count in counts.items() if colours > threshold), total)
                if threshold >= 0:
                    if threshold < draws:
                        needed = threshold + 1
                        mass = comb(draws, needed) * single ** needed * (1 - single) ** (draws - needed)
                        simplified = (draws * single / needed) ** needed * (1 - single) ** draws
                        upper = draws * comb(draws - 1, threshold) * overlap ** threshold
                        relaxed = draws * comb(draws - 1, threshold) * union ** threshold
                        require(simplified <= mass <= tail <= upper <= relaxed, key)
                    else:
                        require(tail == 0, key)
                if -1 <= threshold < draws:
                    prefix = threshold + 1
                    require(Fraction(1, vertices ** (width * prefix)) <= Fraction(1, len(possible) ** prefix) <= tail, key)
                threshold_count += 1

print('Exact chromatic-index counts for 1 <= m <= k <= 4 and 0 <= alpha <= 4.')
print(f'Ordered samples: {sample_count}. Integer threshold cases: {threshold_count}.')
print('Fixed-vertex binomial mass, intersection union bound and repeated-prefix bounds agree with every enumerated tail.')
print('ALL_CHECKS true')
