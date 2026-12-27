# AI Research Trajectory

This repository contains the solution package for OpenPhysics Commons problem **PC-15745** (*Entropic certainty identity and an algebraic index for quantum channels beyond conditional expectations*), produced with assistance from the **GPT-6 series** models under human supervision by Bo Chen (University of Hong Kong).

## Summary of Workflow

1. **Deformed non-expectation channels on connected inclusions (`DEFORMED.md`, `CERTAINTY.md`, `PARTNERS.md`)**: Constructed non-idempotent UCP channel pairs $(\Phi, \Phi')$ on proper connected inclusions whose pure-state relative-entropy losses individually vary yet sum identically to $\log\lambda$ with common CP domination index $5 < \lambda < 8$ strictly below the minimal conditional-expectation index $8$.
2. **Symbolic and numerical verification (`scripts/exact.py`, `scripts/check.py`)**: Verified unitality, fixed-point subalgebras, and Choi identities symbolically via SymPy and tested pure-state entropic certainty and CP domination numerically across parameter families to $< 3\times 10^{-15}$ error.
3. **Packaging**: Compiled `paper.pdf` with stripped metadata and sanitized `trace/session_trace.jsonl` (13 events).
