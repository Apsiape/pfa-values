The values of rational probabilistic finite automata are the left-c.e. reals
Seth Douglas and Nidhal Mghirbi
Version 2.0.0, November 2026

main.pdf is the compiled preprint (49 pages). The bibliography is inline in main.tex; no BibTeX is needed.
abstract.txt is the abstract environment of main.tex, verbatim, in TeX notation.

Build: python build.py [--build-dir NEW_OR_EMPTY_DIRECTORY]
Requires Python 3 and pdflatex. The build runs pdflatex three times on main.tex without shell escape and rejects
warnings, unresolved references and overfull or underfull boxes. A plain "pdflatex main.tex", run three times, gives
the same document.

Sources:
  main.tex              Sections 1-10 (Sections 2-8 unchanged from version 1.1.0), end matter and bibliography.
  latvian.tex           Section 9.4: a dimension bound for Latvian automata (Proposition 9.8).
  kw-spectrum.tex       Section 11: projection compiler, history graph and the one-way Kondacs-Watrous spectrum.
  fixed-apparatus.tex   Section 12: full spectra with one fixed probabilistic automaton and one fixed quantum apparatus.
  arithmetic.tex        Section 13: value one, isolation, density and the arithmetic of the value.
  selectors.tex         Section 14: degrees of exact preparation selectors from program indices.
  closed-selector.tex   Section 15: a fixed quantum apparatus with a selector of degree 0' on the closed interval.

New in version 2.0.0. The values of one-way Kondacs-Watrous measure-many automata with rational data are exactly the
left-c.e. reals in [0,1], already with two rational orthogonal letters, a basis start and one fixed dimension; this
answers both parts of Question 9.4 negatively. One fixed probabilistic automaton, and one fixed quantum apparatus,
have the full spectrum as only the rational start varies; this answers the fixed-matrices question of Section 10.
For Kondacs-Watrous automata, value one, nonisolation and density are Pi^0_2-complete and the two isolation problems
of Derksen, Jeandel and Koiran are Sigma^0_2-complete. Exact preparation selectors from program indices have degree
0' on interior targets for the two fixed apparatuses; every fixed full-spectrum probabilistic automaton needs 0'' on
[0,1]; a modified fixed quantum apparatus needs only 0' there. Latvian value computability and isolation remain open.
Theorems A-D and their proofs are unchanged.

Exact checkers (standard library only, exact rational arithmetic):
  python kw_checks.py        Checks the local successor rule of Section 11.2 against a global successor (1,641 rows),
                             the register updates on 4 honest and 260 false histories, 2,274 inverse-payoff and
                             preparation-weight identities of Section 15, and detects a planted wrong length guess.
                             Writes kw_checks.json and kw_checks.txt.
  python quantum_checks.py   Retained from version 1.1.0 (Python 3.10 or later): the control-language construction
                             and the channel embedding of Section 9. Its recorded output is quantum_checks.txt.
These programs check finite instances, constants and gadget identities. They do not instantiate a universal
interpreter or the complete automata, and no proof uses a computation.

SHA256SUMS lists the SHA-256 hashes of every file in this folder except itself.
Paper and documentation: CC BY 4.0. Build script and checkers: MIT or Apache 2.0, at your option.
