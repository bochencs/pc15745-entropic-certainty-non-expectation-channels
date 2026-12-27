# PC-15745: Exact Entropic Certainty Identities for Non-Expectation Quantum Channels on Proper Connected Inclusions

Complete positive resolution of **PC-15745** (*Entropic certainty identity and an algebraic index for quantum channels beyond conditional expectations*) on genuine proper connected inclusions ($N \subset M$, $N \ne \mathbb{C}I$).

## Main Results

1. **Four-dimensional non-expectation family below the conditional-expectation index (`DEFORMED.md`, Part I of `paper.pdf`)**: On a four-dimensional proper connected inclusion $N \subset M$, constructs an explicit continuous family of non-idempotent unital completely positive (UCP) channels $(\Phi, \Phi')$ where neither channel is a conditional expectation and both individual relative-entropy losses $S_M(\omega \| \omega\circ\Phi)$ and $S_{N'}(\omega \| \omega\circ\Phi')$ vary non-constantly across pure states $\omega$, yet
   $$S_M(\omega \| \omega\circ\Phi) + S_{N'}(\omega \| \omega\circ\Phi') = \log \lambda$$
   holds identically for every pure state $\omega$ on $\mathcal{B}(\mathcal{H})$, with common completely positive domination index $5 < \lambda < 8$ — strictly below the minimum index $8$ of all conditional expectations for the inclusion.
2. **Higher-dimensional connected inclusions and dual partners (`CERTAINTY.md`, `PARTNERS.md`, Parts II–III of `paper.pdf`)**: Extends the construction to general proper connected inclusions and characterizes compatible dual partner UCP channels.
3. **Exact symbolic and high-precision numerical verification (`scripts/exact.py`, `scripts/check.py`)**: SymPy verifies unitality, fixed-point algebras, and Choi identities symbolically (`symbolic unitality and Choi identities passed, h=1/2 fixed dimensions 2,1`), and NumPy/SciPy confirms the pure-state entropic certainty identity and CP domination constants across parameter families to machine precision (`entropy_error <= 2.22e-15`, `cp_error <= 3.60e-13`).

## Contents

- `paper.pdf`, `paper/main.pdf`, `paper/main.tex` — Compiled self-contained manuscript (8 pages).
- `DEFORMED.md`, `CERTAINTY.md`, `PARTNERS.md` — Complete mathematical proofs.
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
