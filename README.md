# PC-15745: Exact Entropic Certainty Identities for Non-Expectation Quantum Channels on Proper Connected Inclusions

Complete positive resolution of **PC-15745** (*Entropic certainty identity and an algebraic index for quantum channels beyond conditional expectations*) on genuine proper connected inclusions ($N \subset M$, $N \ne \mathbb{C}I$).

## Main Results

1. **Four-dimensional non-expectation family below the conditional-expectation index (`DEFORMED.md`, Part I of `paper.pdf`)**: On the four-dimensional proper connected inclusion $N = \mathbb{C}I_2 \oplus \mathbb{C}I_2 \subset M = B(\mathbb{C}^2 \oplus \mathbb{C}^2)$, constructs an explicit continuous family of non-idempotent unital completely positive (UCP) channels $(\Phi, \Phi')$ where neither channel is a conditional expectation and both individual relative-entropy losses $S_M(\omega \| \omega\circ\Phi)$ and $S_{N'}(\omega \| \omega\circ\Phi')$ vary non-constantly across pure states $\omega$, yet
   $$S_M(\omega \| \omega\circ\Phi) + S_{N'}(\omega \| \omega\circ\Phi') = \log \lambda$$
   holds identically for every pure state $\omega$ on $\mathcal{B}(\mathcal{H})$, with common completely positive domination index $5 < \lambda < 8$ — strictly below the minimum index $8$ of all conditional expectations for the inclusion.
2. **Higher-dimensional connected inclusions with a marked multiplicity-$\ge 4$ scalar edge (`CERTAINTY.md`, Part II of `paper.pdf`)**: Extends the exact certainty construction (with $\lambda$ covering the full half-line $\lambda \ge \|(b_{ij})\|_{\mathrm{op}}^2$ whenever the inclusion graph has a cycle) to every finite-dimensional proper connected inclusion $N \subset M$ whose bipartite inclusion graph has **at least two left vertices and a marked edge $(i_0, j_0)$ with $\dim A_{i_0} = \dim C_{j_0} = 1$ and multiplicity $b_{i_0 j_0} \ge 4$**. (Note: this hypothesis excludes the four-dimensional $b=2$ inclusion of Part I, which is handled directly in `DEFORMED.md` and `CLASSIFICATION.md`.)
3. **Complete classification of $U(b)\oplus U(b)$-covariant pairs and compatible dual partners (`CLASSIFICATION.md`, `PARTNERS.md`, Parts III–IV of `paper.pdf`)**: Generalizes Part I to $H = \mathbb{C}^b \oplus \mathbb{C}^b$, $N = \mathbb{C}I_b \oplus \mathbb{C}I_b \subset M = B(H)$ for all $b \ge 2$ (covering every $b^2+1 < \lambda < 2b^2$), proves completeness of the one-parameter family plus the uniform conditional expectations among $U(b)\oplus U(b)$-covariant pairs (`CLASSIFICATION.md`), and characterizes compatible partner channels (`PARTNERS.md`).
4. **Exact symbolic and high-precision numerical verification (`scripts/exact.py`, `scripts/check.py`)**: SymPy verifies unitality, fixed-point algebras, and Choi identities symbolically (`symbolic unitality and Choi identities passed, h=1/2 fixed dimensions 2,1`), and NumPy/SciPy confirms the pure-state entropic certainty identity and CP domination constants across parameter families to machine precision (`entropy_error <= 2.22e-15`, `cp_error <= 3.60e-13`).

## Contents

- `paper.pdf`, `paper/main.pdf`, `paper/main.tex` — Compiled self-contained manuscript (Parts I–IV, including the complete `CLASSIFICATION.md` proof).
- `DEFORMED.md` — Part I: Four-dimensional proper connected inclusion below the expectation index ($b=2$, $5 < \lambda < 8$).
- `CERTAINTY.md` — Part II: Higher-dimensional connected inclusions with at least two left vertices and a marked edge having $\dim A_{i_0} = \dim C_{j_0} = 1$ and multiplicity $b \ge 4$.
- `CLASSIFICATION.md` — Part III: Complete $U(b)\oplus U(b)$-covariant classification on $\mathbb{C}^b \oplus \mathbb{C}^b$ ($b \ge 2$, $b^2+1 < \lambda < 2b^2$).
- `PARTNERS.md` — Part IV: Characterization of compatible dual partner channels.
- `scripts/exact.py` — Standalone SymPy symbolic verifier.
- `scripts/check.py` — Standalone NumPy/SciPy pure-state and Choi numerical verifier.
- `AI_TRAJECTORY.md`, `trace/session_trace.jsonl` — Sanitized research trajectory and session trace.
- `CITATION.cff`, `SHA256SUMS` — Citation metadata and SHA-256 checksums.

## Reproduction

```bash
uv run --with sympy python3 -I -B scripts/exact.py
uv run --with numpy --with scipy python3 -I -B scripts/check.py
shasum -a 256 -c SHA256SUMS
```
