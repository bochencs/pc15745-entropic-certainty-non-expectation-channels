# Entropic certainty below the expectation index and a classification for two equal sectors

Let $b\ge2$ and
\[
 H=\mathbb C^b\oplus\mathbb C^b,\qquad
 N=\mathbb CI_b\oplus\mathbb CI_b\subset M=B(H).
\]
The inclusion is connected since $M$ is a factor. Its commutants are $M'=\mathbb CI_{2b}$ and $N'=M_b\oplus M_b$. Write
\[
 L(\Psi)=\min\{s>0:s\Psi-\mathrm{id}\text{ is completely positive}\},
\]
taking $+\infty$ when the set is empty. We use the ordinary trace, summed over summands for a direct sum.

**Theorem.** On this fixed inclusion every
\[
                         b^2+1<\lambda<2b^2
\]
occurs for two non-idempotent unital completely positive maps $\Phi:M\to M$ and $\Phi':N'\to N'$ such that
\[
 \operatorname{Fix}\Phi=N,\qquad
 \operatorname{Fix}\Phi'=M',\qquad L(\Phi)=L(\Phi')=\lambda          \tag{1}
\]
and
\[
           S_M(\omega\mid\omega\circ\Phi)+
           S_{N'}(\omega\mid\omega\circ\Phi')=\log\lambda            \tag{2}
\]
for every pure $\omega$ on $B(H)$. Each map is bimodular over its fixed algebra. Each loss varies with the pure state and differs from the loss functional of every conditional expectation onto the corresponding fixed algebra. Such expectations all have $L\ge2b^2$.

Moreover, up to interchanging the two sectors, the following list is complete for (1)–(2) under covariance of both maps with respect to conjugation by every $U_1\oplus U_2$, $U_i\in U(b)$. There is the pair of uniform conditional expectations at $\lambda=2b^2$ and precisely the one-parameter family in §1. The covariance restriction concerns the classification. The existence assertion gives non-expectation examples on a connected inclusion as asked in PC-15745.

## 1. Family

For $0<h<b-1$, let $0<k<1$ be the unique solution of
\[
             \frac{bk(b+k)}{1-k}
                   =\frac{(b+1)h(b-1-h)}{1+h}.                    \tag{3}
\]
The left side increases continuously from zero to infinity. Set
\[
 x_1=b-h,\qquad x_2=b+k,\qquad
 \lambda=b(x_1+x_2)-h,\qquad t_i=\frac{b/x_i-1}{b-1}.
\]
Since $b^2k<(b^2-1)h$, we have $k<h$ and $b^2+1<\lambda<2b^2$. The function $\lambda(h)$ is continuous with endpoint limits $2b^2$ and $b^2+1$, giving the whole interval. For example, $b=2,h=1/2$ gives $\lambda=13/2+(\sqrt{97}-9)/4$.

For $X\in M$ let $X_i$ be the diagonal blocks. For $Y\in N'$ let $Y_i$ be its two summands. Define the channels by the trace adjoints
\[
 \begin{split}
 \Phi_*(X)&=\bigoplus_{i=1}^2
       \left[t_i X_i+(1-t_i)\operatorname{tr}(X_i) I_b/b\right],\\
 \Phi'_*(Y)&=\bigoplus_{i=1}^2
       \frac{x_i\operatorname{tr}(Y)I_b-\dfrac{h}{b-1}
                     (\operatorname{tr}(Y_i)I_b-Y_i)}
            {\lambda}.
 \end{split}                                                     \tag{4}
\]
The first map determines the second. Read off $t_i$ on traceless diagonal blocks, then $x_i=b/(1+(b-1)t_i)$ and $h=b-\min x_i$. The reduction $Z\mapsto\operatorname{tr}(Z)I_b-Z$ in (4) kills the tested ray for a pure input. For $b=2$ this is the skew transpose used on a scalar inclusion in issue 6577.

Both trace adjoints preserve the trace and are covariant. The first is completely positive since $-1/(b^2-1)<t_i<1$. Indeed the diagonal Choi matrices are
$(1-t_i)I_{b^2}/b+t_i|\Omega\rangle\langle\Omega|$,
where $\Omega=\sum_{a=1}^b|aa\rangle$. The partner transition from input sector $r$ to output sector $i$ has coefficients
\[
     Y_r\longmapsto
     \big[(x_i-\gamma\delta_{ir})\operatorname{tr}(Y_r)I_b+
                   \gamma\delta_{ir}Y_r\big]/\lambda ,
              \qquad \gamma=h/(b-1) .
\]
These are nonnegative since $x_i>1>\gamma$. This proves complete positivity between the direct sums.

The first Heisenberg map fixes exactly $N$ and is $N$-bimodular. The second acts as
\[
 \Phi'(Z)=\frac1\lambda\Big(\sum_i x_i\operatorname{tr}Z_i\Big)I_{2b}
                 -\frac\gamma\lambda\bigoplus_i(\operatorname{tr}(Z_i)I_b-Z_i).
\]
The traceless parts have multiplier $\gamma/\lambda$, and the difference between scalar parts has multiplier $-h/\lambda$. Thus $\operatorname{Fix}\Phi'=M'$, and bimodularity is automatic. The nonzero eigenvalues $t_1,\gamma/\lambda$ on traceless first blocks both lie strictly between zero and one. Hence neither map is idempotent.

## 2. Two losses and the algebraic constant

For a unit vector $\psi=\psi_1\oplus\psi_2$ set $p_i=\|\psi_i\|^2$. Its two input densities are $|\psi\rangle\langle\psi|$ and $Y=\bigoplus_i|\psi_i\rangle\langle\psi_i|$. For $p_i>0$ the ray of $\psi_i$ has eigenvalues $p_i/x_i$ and $x_i/\lambda$ in the respective output blocks. Zero-weight blocks contribute nothing. Thus with $H(p)=-\sum p_i\log p_i$ the losses are
\[
               H(p)+\sum_i p_i\log x_i,\qquad
               -H(p)-\sum_i p_i\log x_i+\log\lambda .             \tag{5}
\]
Both are finite and vary even between single-sector inputs. This proves (2).

A map and its trace adjoint are simultaneously completely positive. The Choi matrix of the first trace adjoint is supported on the two matched input-output sectors. The identity Choi vector on $H$ is the sum of their two $\Omega$ vectors. In sector $i$ the Choi eigenvalue on $\Omega$ is
\[
             (1+(b^2-1)t_i)/b=(b+1-x_i)/x_i.
\]
For a positive matrix $C$ and $v$ in its range, the least $s$ with $sC\succeq vv^*$ is $v^*C^+v$ by conjugation on the support. Hence
\[
               L(\Phi)=\sum_i\frac{b x_i}{b+1-x_i}.
\]
Subtracting $\lambda$ gives the left side of (3) minus its right side. For the partner, the identity acts separately on the direct summands. Thus only the two self-transitions in (4) constrain $L$. Their Choi eigenvalues on $\Omega$ are $(x_i+h)/\lambda$, giving
\[
               L(\Phi')=\max_i\frac{b\lambda}{x_i+h}=\lambda .
\]

Any conditional expectation $M\to N$ has Schrödinger output $\bigoplus_i\operatorname{tr}(X_i)\sigma_i$ for density matrices $\sigma_i$ of trace one, by bimodularity. A matching pure loss in (5) would force $\sigma_i=I_b/x_i$ by testing all rays in sector $i$ and polarizing $\log\sigma_i$. This violates trace one. For a conditional expectation $N'\to M'$ the output is a fixed density $\tau=\tau_1\oplus\tau_2$ on normalized states. Testing single-sector inputs would give $\tau_i=(x_i/\lambda)I_b$. Their traces sum to $1+h/\lambda>1$. The same Choi tests give the two expectation constants $\sum_i\operatorname{tr}\sigma_i^{-1}$ and $\max_i\operatorname{tr}\tau_i^{-1}$, interpreted as infinite for a singular block. Both are at least $2b^2$ by Cauchy–Schwarz, with equality for uniform densities.

## 3. General covariant maps and endpoint singularities

We now prove completeness of the list. Assume (1)–(2) and the stated covariance. The first map is $N$-bimodular since every fixed projection belongs to the multiplicative domain. Its trace adjoint therefore acts separately on each diagonal and each off-diagonal matrix block. On the diagonal it has the first formula in (4), with real $t_i$. On the $12$ block it multiplies by a scalar $c$, and on $21$ by $\bar c$. For the partner trace adjoint the general form is
\[
              (\Phi'_*(Y))_i=\sum_r a_{ir}\operatorname{tr}(Y_r)I_b+d_iY_i .
                                                                    \tag{6}
\]
Indeed diagonal unitary covariance and permutations make an intertwiner for conjugation scalar on off-diagonal matrix units. Rotating a two-coordinate difference of diagonal units into the sum of opposite off-diagonal units gives the same scalar on traceless diagonals. The identity goes to a scalar. Between different sectors the two independent unitary groups force a trace-to-scalar map, and left-right covariance on the $12$ block forces a scalar multiplier by phases and permutations. This proves the forms without assumptions on individual Kraus operators.

The first diagonal Choi matrices give $t_i\ge-1/(b^2-1)$, and equality is excluded by finite $L(\Phi)$ since the identity Choi vector has a nonzero component in that sector's $\Omega$ direction. Exact fixed spaces exclude $t_i=1$. Thus $1<x_i=b/(1+(b-1)t_i)<b+1$. Write $r_i=1/x_i$. The two normalized $\Omega$ vectors give the positive Choi compression
\[
            \begin{pmatrix}
               (b+1-x_1)/x_1 & bc\\
               b\bar c & (b+1-x_2)/x_2
            \end{pmatrix}.
\]
Hence $|c|^2<r_1r_2$ since $b+1-x_i<b$.

For $p=p_1\in(0,1)$ put $q=1-p$. In the two normalized sector rays the first output reduces to
\[
                 K(p)=\begin{pmatrix}
                        r_1p&c\sqrt{pq}\\
                        \bar c\sqrt{pq}&r_2q
                       \end{pmatrix},
    \qquad z(p)=(\sqrt p,\sqrt q)^T .
\]
The first loss is $-z^*\log K\,z$. The partner's tested eigenvalues are the affine functions
\[
           f_1(p)=(a_{11}+d_1)p+a_{12}q,\qquad
           f_2(p)=a_{21}p+(a_{22}+d_2)q .
\]
They are positive in the open interval by finiteness, with $f_2(0)>0$ and $f_1(1)>0$. The second loss is $p\log p+q\log q-p\log f_1-q\log f_2$.

Suppose $c\ne0$. The eigenvalues $\mu_-<\mu_+$ of $K(p)$ are distinct on the entire closed interval and real analytic there by the quadratic formula. The lower spectral weight
\[
            w(p)=\frac{\mu_+(p)-z(p)^*K(p)z(p)}
                              {\mu_+(p)-\mu_-(p)}
\]
is real analytic too, since $z^*Kz=r_1p^2+r_2q^2+2\operatorname{Re}(c)pq$. In particular $w(0)=w(1)=0$. Since $\det K=(r_1r_2-|c|^2)pq$, the first loss near $p=0$ is $-w(p)\log p$ plus an analytic function. The corresponding coefficient of $\log p$ in the second loss is $p$ if $f_1(0)>0$, and zero if $f_1(0)=0$. In the latter case the affine function is a positive multiple of $p$.

A real analytic coefficient times $\log p$ cannot extend analytically across zero unless that coefficient vanishes identically near zero, by its leading Taylor term. Constancy therefore forces $w(p)=p$ or $w(p)=0$ on the entire interval. The first option contradicts $w(1)=0$. The second makes $z(p)$ an eigenvector for every $p$, forcing
$r_1p+cq=\bar c p+r_2q$
for every $p$. This would give $r_1=r_2=c$, contradicting the strict determinant inequality. Thus $c=0$.

## 4. Uniqueness of the partner and completion of the list

The first loss now has the first form in (5). By constancy,
\[
 p\log\frac{\lambda f_1(p)}{x_1}+q\log\frac{\lambda f_2(p)}{x_2}=0.
\]
The endpoint logarithm argument shows $f_1(0),f_2(1)>0$. The endpoints themselves show the two arguments of the logarithms are $1+Aq$ and $1+Bp$ for real $A,B>-1$. Differentiating at zero and one gives
$\log(1+A)+B=\log(1+B)+A=0$.
These force $A=B=0$. Otherwise, interchanging labels if necessary, $A>0$, $B<0$. Writing $s=-B=\log(1+A)\in(0,1)$ would give $e^s+\log(1-s)=1$, impossible since the left side decreases strictly from one.

It follows that $a_{12}=x_1/\lambda$, $a_{21}=x_2/\lambda$, and $a_{ii}+d_i=x_i/\lambda$. Trace preservation of (6) on either input summand gives
\[
      (b-1)d_i=[b(x_1+x_2)-\lambda]/\lambda .
\]
Setting $h=b(x_1+x_2)-\lambda$ recovers the second formula in (4). Its two self-transition Choi eigenvalues on $\Omega$ are $(x_i+h)/\lambda>0$ by finite domination. The condition $L(\Phi')=\lambda$ gives $h=b-\min_i x_i$. Order $x_1\le x_2$.

Finally $L(\Phi)=\lambda$ reads
\[
             \sum_i\frac{b x_i(x_i-b)}{b+1-x_i}+b-x_1=0 .           \tag{7}
\]
If $x_1\ge b$, the first summand alone dominates $x_1-b$, strictly when $x_1>b$. Thus both $x_i=b$, giving the two uniform expectations. If $x_1<b$, write $h=b-x_1\in(0,b-1)$. The first summand plus $b-x_1$ is $-(b+1)h(b-1-h)/(1+h)<0$. Hence $x_2>b$, and $k=x_2-b\in(0,1)$ must solve (3). This proves the classification.
