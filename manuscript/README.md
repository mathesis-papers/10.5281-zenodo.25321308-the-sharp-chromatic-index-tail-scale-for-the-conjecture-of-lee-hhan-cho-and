# The sharp chromatic-index tail scale

Run `tectonic note.tex` with Tectonic 0.17.0. Alternatively, run `pdflatex note.tex` twice. The bibliography is in the LaTeX source.

Run `python3 verify.py` with Python 3.10 or later. The script enumerates all ordered samples for `1 <= m <= k <= 4` and `0 <= alpha <= 4`. It computes chromatic indices by exhaustive colouring and compares the resulting rational tail probabilities with the finite bounds. Successful output ends in `ALL_CHECKS true`.

Theorem 1 and Corollary 2 give written proofs of the sharp tail exponent and the colour threshold. The `result` declaration in the pinned Lean source linked in Section 3 proves the negation of the posing conjecture. The fixed-prefix declarations in that section establish the finite repeated-edge bound.

Haobo Ma and Wenlin Zhang, 2026. The note is licensed under Creative Commons Attribution 4.0 International (CC BY 4.0).
