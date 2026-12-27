# A connected four-dimensional inclusion with certainty numbers below the minimal expectation index

Consider
\[
 H=\mathbb C^2\oplus\mathbb C^2,\qquad
 N=\mathbb CI_2\oplus\mathbb CI_2\subset M=B(H).
\]
Thus $N'=M_2\oplus M_2$ and $M'=\mathbb CI_4$. The inclusion is connected since $M$ is a factor. For a unital completely positive map $\Psi$, put
\[
 L(\Psi)=\min\{s>0:s\Psi-\mathrm{id}\text{ is completely positive}\}
\]
when finite.

**Theorem.** Every $5<\lambda<8$ occurs for a pair of non-idempotent unital completely positive maps $\Phi$ on $M$ and $\Phi'$ on $N'$ with
\[
 \operatorname{Fix}\Phi=N,\qquad
 \operatorname{Fix}\Phi'=M',\qquad L(\Phi)=L(\Phi')=\lambda,
\]
such that for every pure $\omega$ on $B(H)$
\[
           S_M(\omega\mid\omega\circ\Phi)+
           S_{N'}(\omega\mid\omega\circ\Phi')=\log\lambda .
\]
Each map is bimodular over its fixed algebra. Both losses vary on pure inputs. Neither loss agrees on all pure inputs with the loss of any conditional expectation onto the corresponding fixed algebra. Every such expectation has $L\ge8$.

The earlier solution in issue 6577 uses a skew transpose on a scalar inclusion. We use its qubit form $Z\mapsto\operatorname{tr}(Z)I_2-Z$ on one side, and different depolarizing parameters in the two sectors on the other. The parameters enforce the same algebraic value of $L$ on both sides.

## 1. Parameters and channels

For $0<h<1$, let $0<k<1$ be the unique solution of
\[
               \frac{2k(2+k)}{1-k}=\frac{3h(1-h)}{1+h}.
                                                               \tag{1}
\]
The left side increases continuously from zero to infinity. Put
\[
 x_1=2-h,\quad x_2=2+k,\qquad
         \lambda=2(x_1+x_2)-h=8-3h+2k .
\]
Since $4k<3h$, we have $5<\lambda<8$. The function $\lambda(h)$ is continuous with endpoint limits $8$ and $5$, which proves the claimed coverage. At $h=1/2$ one has $k=(\sqrt{97}-9)/8$.

Specify the maps by their trace adjoints, with ordinary matrix trace summed over direct summands. For $X\in M$ let $X_i$ be its two diagonal blocks. For $Y\in N'$ let $Y_i$ be its two summands. Write $t_i=2/x_i-1$. Then
\[
 \begin{split}
 \Phi_*(X)&=\bigoplus_{i=1}^2
       \left[t_i X_i+(1-t_i)\operatorname{tr}(X_i) I_2/2\right],\\
 \Phi'_*(Y)&=\bigoplus_{i=1}^2
       \frac{x_i\operatorname{tr}(Y)I_2-h(\operatorname{tr}(Y_i)I_2-Y_i)}
            {\lambda}.
 \end{split}                                                     \tag{2}
\]
The partner is specified by the first map. Read off $x_i=2/(1+t_i)$ from its action on traceless diagonal blocks. The smaller $x_i$ determines $h$.

Both maps preserve the trace in (2), the second by the definition of $\lambda$. The first is completely positive since $-1/3<t_i<1$. Indeed each diagonal Choi matrix equals $(1-t_i)I_4/2+t_i|\Omega\rangle\langle\Omega|$, where $\Omega=|11\rangle+|22\rangle$. For the second map the transition from input block $r$ to output block $i$ is
\[
     Y_r\longmapsto
     \big[(x_i-h\delta_{ir})\operatorname{tr}(Y_r)I_2+
                  h\delta_{ir}Y_r\big]/\lambda .
\]
All coefficients are nonnegative since $x_1-h=2-2h>0$. These transitions give the full map between direct sums.

The first Heisenberg map fixes exactly $N$, vanishes on off-diagonal blocks, and is $N$-bimodular. The second has the form
\[
 \Phi'(Z)=\frac1\lambda\Big(\sum_i x_i\operatorname{tr}Z_i\Big)I_4
                 -\frac h\lambda\bigoplus_i(\operatorname{tr}(Z_i)I_2-Z_i).
\]
A fixed point has zero traceless part on each summand since $h/\lambda<1$. The difference between the two scalar parts is multiplied by $-h/\lambda$, so they coincide. Thus $\operatorname{Fix}\Phi'=M'$, and bimodularity is automatic. On a traceless first block the two maps have eigenvalues $t_1$ and $h/\lambda$, both strictly between zero and one. Hence neither is idempotent.

## 2. Certainty for all pure inputs

Let $\psi=\psi_1\oplus\psi_2$ be a unit vector and $p_i=\|\psi_i\|^2$. Its two input densities are $|\psi\rangle\langle\psi|$ and $Y=\bigoplus_i|\psi_i\rangle\langle\psi_i|$. For $p_i>0$ the ray of $\psi_i$ in the $i$th output block has eigenvalue $p_i/x_i$ for $\Phi_*$ and $x_i/\lambda$ for $\Phi'_*$, by (2). Zero-weight blocks contribute nothing. With $H(p)=-\sum p_i\log p_i$ the two losses are
\[
             H(p)+\sum_i p_i\log x_i,\qquad
             -H(p)-\sum_i p_i\log x_i+\log\lambda .               \tag{3}
\]
They are finite, have the stated sum, and each varies even between the two single-sector inputs.

## 3. Complete positivity determines the constant

A map and its trace adjoint are simultaneously completely positive. For the first map the Choi matrix is supported on the two matched input-output sectors. The identity Choi vector is the sum of their two $\Omega$ vectors. In sector $i$ the Choi eigenvalue on $\Omega$ is
\[
                  (1+3t_i)/2=(3-x_i)/x_i.
\]
For a positive matrix $C$ and $v$ in its range, the least $s$ with $s C\succeq vv^*$ is $v^*C^+v$, by conjugation on the support. This gives
\[
                   L(\Phi)=\frac{2x_1}{3-x_1}+\frac{2x_2}{3-x_2}.
\]
Subtracting $\lambda$ gives $-3h(1-h)/(1+h)+2k(2+k)/(1-k)$, zero by (1).

For the partner the identity acts separately on the direct summands. Thus only the two self-transitions in (2) constrain $L$. Their Choi eigenvalues on $\Omega$ are $(x_i+h)/\lambda$. Consequently
\[
                L(\Phi')=\max_i\frac{2\lambda}{x_i+h}=\lambda
\]
because $x_1+h=2<x_2+h$.

## 4. Separation from conditional expectations

A conditional expectation $M\to N$ is specified by density matrices $\sigma_i$ of trace one on each sector. Bimodularity forces the Schrödinger output $\bigoplus_i\operatorname{tr}(X_i)\sigma_i$. If its pure loss equalled the first expression of (3), each single-sector input $u$ would give $-\langle u,\log\sigma_i\,u\rangle=\log x_i$ for every unit vector $u$ there. Finiteness entails full rank and polarization forces $\sigma_i=I_2/x_i$. This violates trace one. Its domination constant in the full-rank case is $\sum_i\operatorname{tr}\sigma_i^{-1}\ge8$ by the same Choi vector test.

A conditional expectation $N'\to M'$ has a fixed density $\tau=\tau_1\oplus\tau_2$ as its Schrödinger output for every normalized state. Testing the second expression of (3) on single-sector inputs would give $\tau_i=(x_i/\lambda)I_2$. Their total trace is $2(x_1+x_2)/\lambda=1+h/\lambda>1$. For faithful $\tau$, the domination constant is $\max_i\operatorname{tr}\tau_i^{-1}\ge8$, since some $\tau_i$ has trace at most $1/2$. Nonfaithful choices on either side give no finite domination constant. Both minima of eight are achieved by uniform densities.

Thus the deformation changes each entropic functional and lowers the common algebraic value below the entire expectation range for this fixed inclusion.
