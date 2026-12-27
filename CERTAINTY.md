# Entropic certainty for non-idempotent channels on connected inclusions

For a unital completely positive map $\Phi$ on a finite-dimensional algebra, define
\[
        L(\Phi)=\min\{s>0:s\Phi-\mathrm{id}\ \text{is completely positive}\}
\]
when this number is finite. We construct connected inclusions $N\subset M$, with $N\neq\mathbb C I,M$, and non-idempotent channels $\Phi$ on $M$ and $\Phi'$ on $N'$ satisfying
\[
 \begin{split}
   \operatorname{Fix}\Phi&=N,\qquad \operatorname{Fix}\Phi'=M',\\
   L(\Phi)&=L(\Phi')=\lambda,\\
   S_M(\omega\mid\omega\circ\Phi)+
   S_{N'}(\omega\mid\omega\circ\Phi')&=\log\lambda
                      \quad\text{for every pure }\omega\text{ on }B(H).
 \end{split}                                                     \tag{1}
\]
The maps are bimodular over their respective fixed algebras. Both losses are finite and vary with the pure state in the examples below. On a fixed inclusion with a cycle the attainable constants $\lambda$ include an entire half-line.

Issue 6577 exhibits an antisymmetric transpose perturbation on the scalar inclusion. We use a difference of two such directions. This cancels both the trace change and the Choi action on the maximally entangled vector. Only one summand of the inclusion needs the perturbation. The other summands may have arbitrary matrix factors and entanglement. The proof computes both losses and the completely positive domination constants directly.

## 1. The inclusion and the weights

Choose a finite connected bipartite graph with left vertices $i$, right vertices $j$, and at least two edges. Give each edge a positive integer $b_{ij}$, using zero off the graph. Choose finite-dimensional nonzero spaces $A_i,C_j$ and let
\[
 B_{ij}=\mathbb C^{b_{ij}},\quad
 D_j=\bigoplus_{i\sim j} A_i\otimes B_{ij},\qquad
 E_i=\bigoplus_{j\sim i} B_{ij}\otimes C_j .
\]
On $H=\bigoplus_j D_j\otimes C_j=\bigoplus_i A_i\otimes E_i$ take
\[
 M=\bigoplus_j B(D_j)\otimes I_{C_j},\qquad
 N=\bigoplus_i B(A_i)\otimes I_{E_i}.
\]
Then $N\subset M$, $N'=\bigoplus_i I_{A_i}\otimes B(E_i)$, and $M'=\bigoplus_j I_{D_j}\otimes B(C_j)$. A common central element has scalar coefficients at the vertices agreeing across every edge. Connectivity makes it scalar. We require a marked edge $(i_0,j_0)$ with
\[
                \dim A_{i_0}=\dim C_{j_0}=1,\qquad b=b_{i_0j_0}\ge4 .
\]
Take at least two left vertices to ensure $N\ne\mathbb CI$. The marked multiplicity ensures $N\ne M$.

Take positive edge coefficients with
\[
 \sum_j b_{ij}\alpha_{ij}=1,\qquad \sum_i b_{ij}\beta_{ij}=1,\qquad
                     \alpha_{ij}\beta_{ij}=1/\lambda .             \tag{2}
\]
Such weights always exist. For real edge parameters $h_{ij}$, form $U_{ij}=b_{ij}e^{h_{ij}}$, $V_{ij}=b_{ij}e^{-h_{ij}}$, zero off the graph. The nonnegative irreducible matrix
$\left(\begin{smallmatrix}0&U\\V^T&0\end{smallmatrix}\right)$
has a positive Perron eigenvector $(x,y)$ with eigenvalue $r>0$. Put
\[
           \alpha_{ij}=\frac{e^{h_{ij}}y_j}{r x_i},\qquad
           \beta_{ij}=\frac{e^{-h_{ij}}x_i}{r y_j},\qquad
           \lambda=r^2 .
\]
At $h=0$, $\lambda=\|(b_{ij})\|_{\rm op}^2$. If the graph has a cycle, choose a direction around it and put $h_{ij}=t$ on steps from a left vertex to a right vertex, $-t$ on reverse steps, and zero elsewhere. The product along this cycle of length $m$ is $e^{mt}\prod_{\rm cycle} b_{ij}$. It bounds $r^m$ from below by the eigenvector equations. Continuity in $t\ge0$ therefore gives every $\lambda\ge\|(b_{ij})\|_{\rm op}^2$. Conversely (2) and Cauchy–Schwarz give
$\sum b_{ij}u_i v_j\le\sqrt{\lambda}\|u\|_2\|v\|_2$
for nonnegative vectors, so this is the exact range within (2) for a graph with a cycle.

## 2. Channels

On the marked multiplicity space take two real skew-symmetric matrices $J_1,J_2$ acting by signed pair swaps on the first four coordinates and zero elsewhere. Pair $(1,2),(3,4)$ for $J_1$ and $(1,3),(2,4)$ for $J_2$, with the smaller index sent to the larger and the larger to minus the smaller. Define
\[
              T(X)=J_1 X^T J_1^* - J_2 X^T J_2^* .
\]
Then $T$ is nonzero, trace annihilating and $T(I)=0$. For any vector $v$, $T(vv^*)v=0$ since $v^*J_\ell\bar v=0$. In the input-first Choi convention,
\[
 C_T=\sum_{k,l} |k\rangle\langle l|\otimes T(|k\rangle\langle l|)
    =\sum_{\ell=1}^2(-1)^{\ell+1}(I\otimes J_\ell)F(I\otimes J_\ell^*)
\]
with $F$ the swap. Thus $\|C_T\|\le2$. Each unsigned term sends the unnormalized $\Omega_b=\sum_k|k k\rangle$ to $-\sum_{k=1}^4|k k\rangle$. Hence $C_T\Omega_b=0$.

Use density matrices for the direct sums of full matrix algebras, with the sum of ordinary matrix traces. We specify Schrödinger adjoints. For $X=(X_j)_j$ on $\bigoplus_j B(D_j)$ write $X_{ij}$ for the compression of $X_j$ to $A_i\otimes B_{ij}$. Similarly for $Y=(Y_i)_i$ on $\bigoplus_i B(E_i)$ write $Y_{ij}$ for the compression to $B_{ij}\otimes C_j$. Define
\[
       R_i(X)=\sum_{j\sim i}\operatorname{Tr}_{B_{ij}}X_{ij},
 \qquad S_j(Y)=\sum_{i\sim j}\operatorname{Tr}_{B_{ij}}Y_{ij}.
\]
Fix $0<|\theta|<1/2$ real. Write $T_{ij}=T$ on the marked edge and zero elsewhere. The two outputs are diagonal over edges, with entries
\[
 \begin{split}
  \Phi_*(X)_{ij}&=\alpha_{ij}
      \left(R_i(X)\otimes I_{B_{ij}}+\theta T_{ij}(X_{ij})\right),\\
  \Phi'_*(Y)_{ij}&=\beta_{ij}
      \left(I_{B_{ij}}\otimes S_j(Y)+\theta T_{ij}(Y_{ij})\right).
 \end{split}                                                       \tag{3}
\]
The scalar factors on the marked edge are suppressed. The trace equations in (2) give trace preservation. Every transition between input and output summands is completely positive. The only changed term replaces $Z\mapsto\operatorname{tr}(Z)I_b$ by a map with Choi matrix $I+\theta C_T\succ0$. Thus both Heisenberg maps are unital and completely positive.

Their unperturbed versions $\mathcal E,\mathcal E'$ at $\theta=0$ are projections onto $N,M'$ respectively. Indeed the first Heisenberg map then sends an observable to the matrices $\sum_j\alpha_{ij}\operatorname{Tr}_{B_{ij}}X_{ij}$ acting on $A_i$ with identity on $E_i$. The other formula interchanges sides. The perturbations vanish on these respective algebras, since only scalar observables occur on the marked edge and $T$ is trace annihilating. Bimodularity follows directly from the formulas.

For the exact fixed spaces choose $2|\theta|<u<1$. Then $\Phi=(1-u)\mathcal E+u\Psi$ for a unital completely positive $\Psi$ using $\theta/u$. If $\Phi(X)=X$, then $Z=X-\mathcal E X$ is fixed, so $Z=u\Psi Z$. Contractivity gives $Z=0$. The same argument applies to the partner. Neither map is idempotent. Its range contains an operator with nonscalar marked compression because the perturbation has nonzero traceless adjoint output there. This lies outside the fixed algebra.

## 3. The two losses

Write a unit vector as $\psi=\bigoplus_{ij}\psi_{ij}$ on the edges. Its restrictions to $M,N'$ have densities
\[
 X_j=\operatorname{Tr}_{C_j}|\psi_{\bullet j}\rangle\langle\psi_{\bullet j}|,
 \qquad Y_i=\operatorname{Tr}_{A_i}|\psi_{i\bullet}\rangle\langle\psi_{i\bullet}|.
\]
Here $\psi_{\bullet j}$ collects all edges at $j$, and similarly for $i$. Set $R_i=R_i(X)$, $S_j=S_j(Y)$ and $p_{ij}=\|\psi_{ij}\|^2$. The nonzero eigenvalues of $X_j$ and $S_j$ agree by Schmidt decomposition, as do those of $Y_i$ and $R_i$.

The logarithms of the outputs (3) are block diagonal over the edges. On the marked edge, both input compressions are $\psi_{ij}\psi_{ij}^*$ and both $R_i,S_j$ are scalar. If $p_{ij}>0$ then the tested ray is an eigenvector of each output with exactly its unperturbed eigenvalue. If $p_{ij}=0$ this edge contributes nothing to the logarithmic traces. On every edge, the supports of the local input compressions lie in the corresponding output supports. For the unperturbed maps this follows by taking partial traces. For the perturbed ones it follows also from their positive multiple of the unperturbed maps. Positivity of the full inputs then gives global support inclusion. Use $0\log0=0$ throughout.

Consequently
\[
 \begin{split}
 D(X\Vert\Phi_*X)&=\sum_j\operatorname{tr}S_j\log S_j
              -\sum_i\operatorname{tr}R_i\log R_i
              -\sum_{ij}p_{ij}\log\alpha_{ij},\\
 D(Y\Vert\Phi'_*Y)&=\sum_i\operatorname{tr}R_i\log R_i
              -\sum_j\operatorname{tr}S_j\log S_j
              -\sum_{ij}p_{ij}\log\beta_{ij}.
 \end{split}                                                       \tag{4}
\]
These terms include coherence between different incident edges through the spectra of the full inputs. Adding and using (2) yields the certainty identity.

## 4. Algebraic determination of the number

Complete positivity is equivalent for a map and its trace adjoint. For a map between direct sums it can be tested separately on each ordered pair of summands. Thus for $s\Phi_*-\mathrm{id}$ only the transitions from $j$ to itself need checking. In input-output tensor order the Choi matrix $\mathcal C_j$ of this transition for $\Phi_*$ is zero on unmatched pairs of edges. On the matched edge $ij$, after regrouping factors, it equals
\[
 \alpha_{ij}\,|\Omega_{A_i}\rangle\langle\Omega_{A_i}|
       \otimes I_{B_{ij}\otimes B_{ij}},
\]
with $I$ replaced by $I+\theta C_T$ on the marked multiplicity. Here $\Omega$ denotes an unnormalized maximally entangled vector in the indicated bases. The Choi vector of the identity on the full summand is
$\Omega_{D_j}=\bigoplus_{i\sim j}\Omega_{A_i}\otimes\Omega_{B_{ij}}$,
in the same regrouping. It lies in the range of $\mathcal C_j$. The rank-one subtraction criterion gives
\[
 \begin{split}
   s \mathcal C_j\succeq |\Omega_{D_j}\rangle\langle\Omega_{D_j}|
   &\iff s\ge\langle\Omega_{D_j},\mathcal C_j^+\Omega_{D_j}\rangle\\
   &\iff s\ge\sum_i b_{ij}/\alpha_{ij}=\lambda .
 \end{split}
\]
Here $+$ denotes the Moore–Penrose inverse. The dimension of $A_i$ cancels, and $(I+\theta C_T)^{-1}\Omega_b=\Omega_b$. The last equality uses (2). Interchanging the sides gives the same minimum for the partner. This proves (1). Given the first channel and the displayed inclusion, the weights $\alpha$ are determined by (3) on identity inputs in each vertex block. The same formulas recover the perturbation and define the partner with $\beta_{ij}=1/(L(\Phi)\alpha_{ij})$.

## 5. Examples and scope

For a factor $M$, take one right vertex and two left vertices, $\dim C_1=1$, $\dim A_1=1$, $\dim A_2=2$, and multiplicities $4,1$. Then $H=\mathbb C^4\oplus\mathbb C^2$, $M=B(H)$ and $N=\mathbb CI_4\oplus B(\mathbb C^2)$. Here $\lambda=17$. Pure states supported on the first or second summand give first losses $\log4$ or $0$, respectively. A coherent superposition with squared first norm $p$ gives first loss $-p\log p-(1-p)\log(1-p)+p\log4$. Both losses vary.

For four nonabelian algebras take the complete two-by-two graph, both lists of vertex dimensions $(1,2)$ and multiplicity matrix $\left(\begin{smallmatrix}4&1\\1&2\end{smallmatrix}\right)$. The range from §1 is $[(3+\sqrt2)^2,\infty)$. A pure state supported on edge $(2,2)$ can vary its entanglement between $A_2$ and $B_{22}$ while fixing the $C_2$ factor. Its first loss is the entropy on $A_2$ minus $\log\alpha_{22}$. The two losses thus vary even at fixed edge probabilities.

The perturbation is invisible in (4) for pure global inputs. It changes the channels and their outputs. For example, on the marked edge the equal mixture of the first two coordinate states has a nonzero perturbation on its support. No assertion of uniqueness among all unital completely positive partners or of a full classification is required for the positive existence question.
