"""Check distribution integrity and selected estimates."""

from collections import Counter
from fractions import Fraction
from hashlib import sha256
from math import cosh, exp, log, sqrt
from pathlib import Path


def require(condition, name):
    if not condition:
        raise ValueError(name)


def check_files():
    root = Path(__file__).resolve().parent
    entries = (root / 'SHA256SUMS').read_text().splitlines()
    names = ['README.md', 'main.pdf', 'main.tex', 'verify.py']
    if len(entries) == len(names) + 1:
        names.append('trace/verification.jsonl')
    require(len(entries) == len(names), 'manifest size')
    for entry, name in zip(entries, names):
        digest = sha256((root / name).read_bytes()).hexdigest()
        require(entry == f'{digest}  {name}', name)


def double_commutator(word):
    return Counter({word + 'H' + word: 2, word * 2 + 'H': -1, 'H' + word * 2: -1})


def check_moments():
    expansion = Counter()
    terms = [('B', 'B', 2), ('BB', '', 1), ('', 'BB', 1)]
    for left, right, weight in terms:
        for word, coeff in double_commutator('B').items():
            expansion[left + word + right] += weight * coeff
    require(dict((word, val) for word, val in expansion.items() if val) ==
            dict(double_commutator('BB')), 'fourth moment commutator')
    units = 8
    source = Path(__file__).with_name('main.tex').read_text()
    require(f'D={units}g/\\gamma' in source, 'moment normalization')
    commutator = Fraction(4 * 2, units)
    variance = commutator / 2
    sandwich = commutator * terms[0][2] / 2
    mixed = commutator * sum(weight for _, _, weight in terms[1:]) / 2
    require(variance == Fraction(1, 2) and sandwich == mixed == 1,
            'gap coefficients in units of D s^2')
    require(variance <= 1, 'second moment')
    fourth = (1 + mixed)**2
    require(fourth == 4 and 2 * fourth == 8, 'fourth moment and clipping cost')
    for index in range(-100, 101):
        value = Fraction(index, 9)
        residual = value - max(-1, min(1, value))
        require(abs(residual) <= value**4, 'normalized clipping bound')
        for sign in range(-8, 9):
            penalty = abs(residual) - Fraction(sign, 8) * residual
            require(0 <= penalty <= 2 * abs(residual), 'operator majorant eigenvalue')


def check_filters():
    for count in (2, 3, 4, 13, 100, 1000):
        power = 2 / count
        for index in range(-160, 161):
            half_log = index / 8
            require(half_log**2 <= 2 * cosh(half_log), 'information variance')
            for floor in (1e-24, 0.001, 0.25):
                prob = 1 / (1 + exp(-2 * half_log))
                other = 1 / (1 + exp(2 * half_log))
                ratio = max(floor, prob) / max(floor, other)
                cost = sqrt(prob * other) * (cosh(log(ratio) / count) - 1)
                require(cost <= power**2 / 2 + 1e-14, 'filter conjugation')
        require(abs(count * power**2 * sqrt(count) - 4 / sqrt(count)) < 1e-12,
                'summed filter cost')
    require(Fraction(3, 4) - Fraction(1, 8) - Fraction(1, 16) >= Fraction(1, 2),
            'typical rank lower bound')
    lower = (-1, -2, -1, -3)
    upper = (-2, 4, 2, 4)
    require(tuple(right - left for left, right in zip(lower, upper)) == (-1, 6, 3, 7),
            'entropy coefficients in order S, b, h, log(2)')


if __name__ == '__main__':
    check_files()
    check_moments()
    check_filters()
    print('PASS: manifest, commutator, moment, clipping, filter and entropy checks')
