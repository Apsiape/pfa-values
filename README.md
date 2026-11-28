# The values of rational probabilistic finite automata are the left-c.e. reals

Seth Douglas and Nidhal Mghirbi. Version 2.0.0, November 2026. DOI for all versions: [10.5281/zenodo.24142961](https://doi.org/10.5281/zenodo.24142961); version 2.0.0: [10.5281/zenodo.24617126](https://doi.org/10.5281/zenodo.24617126); version 1.1.0: [10.5281/zenodo.24151741](https://doi.org/10.5281/zenodo.24151741); version 1.0.2: [10.5281/zenodo.24147354](https://doi.org/10.5281/zenodo.24147354); version 1.0.1: [10.5281/zenodo.24143692](https://doi.org/10.5281/zenodo.24143692); version 1.0.0: [10.5281/zenodo.24142962](https://doi.org/10.5281/zenodo.24142962).

**This is a preprint. It has not been peer reviewed.**

## Abstract

The values of probabilistic finite automata with rational transitions and rational initial distributions are exactly the left-c.e. reals in [0,1]. Here value means the supremum of acceptance probabilities over finite words. Two letters and one fixed number of states suffice; in particular a single automaton can have a noncomputable value, and every prefix-free halting probability occurs. We prove the same spectrum for one-way Kondacs–Watrous measure-many quantum automata, already with two real rational orthogonal gates, a basis start and one fixed dimension. We also construct one fixed probabilistic automaton and one fixed quantum apparatus whose spectra are full when only the rational start varies. For these Kondacs–Watrous automata, value one, nonisolation at 1/2, and density of the word probabilities are Π⁰₂-complete; the two isolation problems of Derksen, Jeandel and Koiran are Σ⁰₂-complete. For our two fixed apparatuses, exact preparation selectors with ordinary program indices as input have optimal degree 0′ on interior targets; every fixed probabilistic automaton with full spectrum requires 0″ on [0,1], whereas a modified fixed quantum apparatus needs only 0′ there. The quantum construction uses graph projections to charge errors in reported computations while a live reservoir permits repeated trials. Measure-once values with algebraic data remain algebraic. Latvian value computability and isolation remain open.

## What the paper proves

The value of a rational probabilistic finite automaton A is V(A) = sup over finite words w of the probability that A accepts w. That every value is left-c.e. is folklore. It was also known that the map A ↦ V(A) cannot be computed or approximated (Nasu–Honda, Paz, Condon–Lipton, Madani–Hanks–Condon, Gimbert–Oualhadj), and that emptiness is undecidable for one fixed set of matrices when the initial or final vector is the input (Rote). Those results concern the map, not single values. The paper proves:

- **Theorem A (Section 5).** The values of rational probabilistic finite automata are exactly the left-c.e. reals in [0,1].
- **Theorem B (Section 7).** There is one number N such that every left-c.e. real in [0,1] is the value of a rational automaton with two input letters and at most N states. N is fixed by one universal counter program and has not been computed.
- **Theorem C (Section 6).** For a fixed effective enumeration of Turing machines, α* = 1/4 + Σ_{n∈H} 4^-(n+2), where H is the diagonal halting set, is not computable and is the value of the automaton A* built with a = 1/8, b = 1/2, B = 16.
- **Corollary D (Section 6).** The halting probability of every prefix-free machine, in particular Chaitin's Ω, is such a value.

Section 8 shows that the realization cannot be computed from a left-c.e. index alone (whether V(A) = 0 is decidable), and that it can be computed from an index together with a rational interval a < α < b.

Section 9, "Quantum automata: where the ladder breaks", places quantum finite automata on a ladder. Measure-once quantum automata with algebraic data have algebraic values, computable from the automaton (Proposition 9.1, implicit in Derksen, Jeandel and Koiran). Automata whose letters act by rational quantum channels (Proposition 9.2), and quantum automata with control language in the sense of Bertoni, Mereghetti and Palano (Corollary 9.3), have exactly the left-c.e. reals in [0,1] as values; for the latter, rational real unitaries, a basis initial state and complete basis measurements suffice. Propositions 9.1 and 9.2 are immediate from known results (Derksen–Jeandel–Koiran; the folklore simulation of probabilistic by quantum automata together with Theorem A), and no priority is claimed for them. Question 9.4 asks whether the values of one-way Kondacs–Watrous measure-many automata are computable; version 2.0.0 answers it negatively (below). Two subclasses have computable values: automata whose continuing operators are each unitary or of rank at most one, whose values are algebraic (Proposition 9.5), and automata whose continuing operators are upper block triangular in a common decomposition with unitary or strictly contracting diagonal blocks (Proposition 9.7, using Lemma 9.6). A two-way extension is deferred to version 1.2 (proof in preparation); no two-way result is claimed in this version.

Section 10 shows that two-state automata and automata with positive entries have computable values, records the same range for reachability values of partially observable Markov decision processes, and lists open problems: three states, fixed matrices with a varying initial distribution, and probabilistic Büchi automata. With the channels of Elkouss and Pérez-García, every left-c.e. real in [0,1] is the capacity of a finite-state channel with rational transition probabilities (Corollary 10.7).

**New in version 2.0.0 (Sections 9.4 and 11–15).** The values of one-way Kondacs–Watrous measure-many quantum automata with rational data are exactly the left-c.e. reals in [0,1], already with two real rational orthogonal gates, a basis start and one fixed dimension; this answers both parts of Question 9.4 negatively. One fixed probabilistic automaton, and one fixed quantum apparatus, have the full spectrum as only the rational start varies; this answers the fixed-matrices question of Section 10. For Kondacs–Watrous automata, value one, nonisolation and density are Π⁰₂-complete, and the two isolation problems of Derksen, Jeandel and Koiran are Σ⁰₂-complete. Exact preparation selectors from program indices have degree 0′ on interior targets for the two fixed apparatuses; every fixed full-spectrum probabilistic automaton needs 0″ on [0,1], whereas a modified fixed quantum apparatus needs only 0′ there. Proposition 9.8 bounds the dimension of Latvian automata; Latvian value computability and isolation remain open. Theorems A–D and their proofs are unchanged.

## Contents and reproduction

- `paper/main.pdf`: the manuscript (49 pages).
- `paper/`: LaTeX sources (`main.tex` with `latvian.tex`, `kw-spectrum.tex`, `fixed-apparatus.tex`, `arithmetic.tex`, `selectors.tex`, `closed-selector.tex`), the plain-text abstract and a strict build driver. Run `python build.py --build-dir NEW_DIRECTORY` there with pdflatex installed; it runs pdflatex three times without shell escape and rejects warnings, unresolved references and box defects. Three plain `pdflatex main.tex` runs give the same document.
- `paper/kw_checks.py`: exact checks for Sections 11 and 15 (local successor rule, register updates on honest and false histories, inverse-payoff and preparation-weight identities). Python 3.10 or later, standard library only; recorded output `paper/kw_checks.json` and `paper/kw_checks.txt`.
- `paper/quantum_checks.py`: the exact checker for Section 9 retained from version 1.1.0, with its recorded output `paper/quantum_checks.txt`.
- `SHA256SUMS`: SHA-256 hashes of every shipped file except this manifest. Check with `sha256sum -c SHA256SUMS` from the repository root.

These programs check finite instances, constants and gadget identities; no proof uses a computation.

## Changes in 2.0.0

Version 2.0.0 settles the one-way Kondacs–Watrous middle rung left open in version 1.1.0 (Question 9.4) and the fixed-matrices question, adds the arithmetic classification of value one, isolation and density for these automata, the degrees of exact preparation selectors, and a fixed quantum apparatus with a selector of degree 0′ on the closed interval (Sections 11–15), and a dimension bound for Latvian automata (Proposition 9.8). Theorems A–D and their proofs are unchanged. The section "How this work was done" describes how the new results were found and checked.

## Changes in 1.1.0

Version 1.1.0 adds Section 9, "Quantum automata: where the ladder breaks", with Propositions 9.1, 9.2, 9.5 and 9.7, Corollary 9.3, Question 9.4 and Lemma 9.6, described above. The short remark on quantum automata in the former open-problems section is replaced by a pointer to it. The former Section 9, "Open problems", is now Section 10, and its statements are renumbered accordingly (Corollary 9.7 is now Corollary 10.7). The abstract is shortened and gains a sentence on quantum automata, and the introduction gains one. Five references are added (Ambainis–Yakaryılmaz, Bertoni–Mereghetti–Palano, Derksen–Jeandel–Koiran, Kondacs–Watrous, Mereghetti–Palano), and the AI note, the verification status and the credits describe the new section. The exact checker `paper/quantum_checks.py` and its output are new. Sections 2 to 8, including Theorems A–D and their proofs, are unchanged.

## Changes in 1.0.2

Version 1.0.2 corrects the version string on the title page of the PDF, which read "Version 1.0.0" in version 1.0.1. Nothing else changes.

## Changes in 1.0.1

Version 1.0.1 corrects the names of cross-references in the PDF (version 1.0.0 printed every reference to a lemma, corollary, proposition, definition, question or remark as "Theorem"), a garbled name in paper/abstract.txt, and the page count in paper/README.txt. The mathematics is unchanged.

## Citation and rights

See `CITATION.cff` for citation metadata. Paper and documentation: CC BY 4.0. Build script and checkers: MIT or Apache 2.0, at your option. See `RIGHTS.md`, the license files and `NOTICE`.
