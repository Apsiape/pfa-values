"""Exact finite checks for the new one-way Kondacs-Watrous material of version 2.0.0.

Checked, in exact rational arithmetic (fractions.Fraction):
  1. the local successor rule of Section 11.2 against an independently written global
     successor, for every single-head row of length at most five whose head transition
     is defined in the emitting machine of Section 11.2;
  2. the homogeneous register updates of Section 11.2 on honest emitting histories
     (discrepancy E = 0, the emitted fractions z_k and the first three path values), and on
     false histories (wrong length guesses and single-cell mutations, |E| >= 1/g);
  3. the inverse-payoff identities for J and the preparation-weight bounds of Section 15;
  4. a planted wrong length guess, as a positive control.

These are finite gadget checks. They do not instantiate a universal interpreter, the complete
KW matrices or a halting oracle, and no proof in the paper depends on them.
Run as: python kw_checks.py (standard library only; Python 3.10 or later).
It writes kw_checks.json and kw_checks.txt next to itself.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json


def require(condition, message):
    if not condition:
        raise AssertionError(message)


paper = Path(__file__).resolve().parent
counts = {}
blank = (None, 'B')
states = ('P', 'Q', 'E')
symbols = ('B', '0', '1')
delta = {('P', 'B'): ('Q', '1', 1), ('Q', 'B'): ('E', '0', 0), ('E', '0'): ('P', '0', 1)}
digits = {blank: 1, (None, '0'): 2, (None, '1'): 3}
for qi, q in enumerate(states):
    for ai, a in enumerate(symbols):
        digits[(q, a)] = 4 + 3*qi + ai
g = 15
sep = 13


def direct(row):
    heads = [i for i, (q, _) in enumerate(row) if q is not None]
    if len(heads) != 1:
        raise ValueError('head count')
    i = heads[0]
    q, a = row[i]
    q1, a1, step = delta[(q, a)]
    out = [(None, a) for _, a in (blank,) + row + (blank,)]
    out[i+1] = (None, a1)
    j = i+1+step
    out[j] = (q1, out[j][1])
    return tuple(out)


def local(left, center, right):
    symbol = center[1]
    head = None
    for cell, position in ((left, -1), (center, 0), (right, 1)):
        if cell[0] is None:
            continue
        nq, na, step = delta[cell]
        if position == 0:
            symbol = na
        if position + step == 0:
            if head is not None:
                raise ValueError('collision')
            head = nq
    return head, symbol


def transduce(row):
    if not row or sum(q is not None for q, _ in row) != 1:
        raise ValueError('row syntax')
    buffer = (blank, blank)
    emitted = []
    for cell in row + (blank, blank):
        emitted.append(local(buffer[0], buffer[1], cell))
        buffer = (buffer[1], cell)
    return tuple(emitted)


transducer_count = 0
for length in range(1, 6):
    for tape in product(symbols, repeat=length):
        for position in range(length):
            for q in states:
                if (q, tape[position]) not in delta:
                    continue
                row = tuple((q if i == position else None, a) for i, a in enumerate(tape))
                require(transduce(row) == direct(row), 'local rule disagrees with global successor')
                transducer_count += 1
counts['local_transducer_vs_independent_global_successor'] = transducer_count


def codes(row):
    return [digits[cell] for cell in row] + [sep]


def code(sequence):
    value = 0
    for digit in sequence:
        value = g*value + digit
    return value


def register_history(ordinary, final, length_guess):
    # Execute each homogeneous append/divide/close/final-scan update of Section 11.2.
    c, U, V = F(1), F(0), F(73)
    full_U = []
    full_V = codes((("P", "B"),))
    for row in ordinary:
        for digit in codes(row):
            U = g*U + digit*c
        successor = transduce(row)
        for digit in codes(successor):
            V = g*V + digit*c
        full_U += codes(row)
        full_V += codes(successor)
    for _ in range(length_guess):
        V /= g
    E, z = V-U, F(0)
    for cell in final:
        E = g*E - digits[cell]*c
        if cell[1] in ('0', '1'):
            z = (z + int(cell[1])*c)/2
    E = g*E - sep*c
    formula = F(g)**(len(final)+1-length_guess)*code(full_V)-code(full_U+codes(final))
    require(E == formula, 'register updates disagree with the discrepancy formula')
    return E, z


rows = [(("P", "B"),)]
for _ in range(11):
    rows.append(direct(rows[-1]))
honest_count = 0
false_count = 0
for emit_index, time in enumerate((2, 5, 8, 11), 1):
    final = rows[time]
    E, z = register_history(rows[:time], final, len(final)+1)
    require(E == 0, 'honest history has nonzero discrepancy')
    require(z == F(1-F(1, 4)**emit_index, 3), 'emitted fraction differs from z_k')
    H = z*z/(z*z+(1-z)**2)
    expected = F(1, 16) + F(15, 16)*H
    if emit_index <= 3:
        require(expected == (F(5, 32), F(521, 2336), F(1781, 7328))[emit_index-1], 'path value')
    honest_count += 1
    for guess in range(len(final)+5):
        if guess == len(final)+1:
            continue
        E, _ = register_history(rows[:time], final, guess)
        require(abs(E) >= F(1, g), 'wrong length guess below the gap')
        false_count += 1
    for ri in range(time):
        row = rows[ri]
        for ci, (q, a) in enumerate(row):
            if q is not None:
                continue
            changed = list(row)
            changed[ci] = (None, '1' if a != '1' else '0')
            claimed = list(rows[:time])
            claimed[ri] = tuple(changed)
            E, _ = register_history(claimed, final, len(final)+1)
            require(abs(E) >= F(1, g), 'mutated history below the gap')
            false_count += 1
counts['honest_emissions_actual_register_updates'] = honest_count
counts['dishonest_length_guesses_or_single_cell_mutations'] = false_count

scalar = 0
for denominator in range(2, 31):
    for numerator in range((denominator+1)//2, denominator+1):
        beta = F(numerator, denominator)
        p = (32*beta+1/beta-18)/15
        require(32*beta*beta-(18+15*p)*beta+1 == 0, 'J is not an inverse of G')
        require(1-p == (1-beta)*(32-1/beta)/15, 'endpoint identity')
        require(0 <= p <= 1, 'J range')
        scalar += 1
for denominator in range(2, 22):
    grid = [F(k, denominator) for k in range(denominator+1)]
    for s in grid:
        for t in grid:
            if s > t:
                continue
            a = 2*t/(1+t*t)
            b = (1-t*t)/(1+t*t)
            aa = 2*s/(1+s*s)
            require(a*a+b*b == 1, 'circle point')
            require(0 <= a*a-aa*aa <= 4*(t-s), 'weight increment bound')
            scalar += 1
counts['closed_selector_inverse_and_weight_identities'] = scalar

negative_control = False
try:
    E, _ = register_history(rows[:2], rows[2], len(rows[2]))
    require(E == 0, 'planted')
except AssertionError:
    negative_control = True
require(negative_control, 'positive control (planted wrong length) not detected')
counts['planted_wrong_length_detected'] = True
report = {'checks': counts, 'failures': 0, 'scope': 'Finite exact checks only; no universal interpreter, full KW matrix compiler or halting oracle was instantiated.'}
(paper / 'kw_checks.json').write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8', newline='\n')
(paper / 'kw_checks.txt').write_text('\n'.join('%s: %s' % item for item in counts.items())+'\nFailures: 0\n'+report['scope']+'\n', encoding='utf-8', newline='\n')
print(json.dumps(report, indent=2))
