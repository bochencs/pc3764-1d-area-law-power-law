# Gapped spin chains with two-body decay above 3/2

`main.pdf` and `main.tex` prove a uniform bound on the von Neumann entropy of every interval in a spin chain with fixed local dimension, bounded on-site terms, two-body decay exponent **α > 3/2**, and a unique, uniformly gapped ground state. This includes **3/2 < α ≤ 2** and the inverse-square endpoint. The range **1 < α ≤ 3/2** remains open in this argument.

With $D=8g/\gamma$, the full-system gap bounds the second and fourth moments of a centered row by $Ds^2/2$ and $4D^2s^4$, respectively. A positive one-block penalty makes the modified Hamiltonian dominate the original on every state. The energy cost of clipping an adjacent row in the original ground state is at most $8D^2s/T^3$.

Section 4 adapts the nested filters of Section 3.2 of OpenAI's *A two-dimensional area law from a global spectral gap* [3]. Section 5 uses the trace norm of their product to bound the dimension of an output subspace. The final paragraph treats two-state Dicke encodings separately.

Run `python3 -B verify.py` to check the manifest, commutator expansion, moment coefficients, and selected clipping, filter and entropy estimates. The verifier hashes the four release files in `SHA256SUMS`, ignores `.git/`, and checks `trace/verification.jsonl` only if listed as a fifth entry. Run `shasum -a 256 -c SHA256SUMS` to check the digests directly. To rebuild the PDF, run `pdflatex -halt-on-error main.tex` twice in a separate copy.
