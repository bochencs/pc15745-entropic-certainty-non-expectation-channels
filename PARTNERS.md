# All covariant partners without requiring equality of the domination constants

This is a consequence of CLASSIFICATION.md §§3–4. Keep the two equal sectors, independent unitary covariance, exact fixed algebras and the pure-state entropy identity (2) with a finite number $\lambda$. Omit the requirement that $\lambda=L(\Phi)=L(\Phi')$. The complete list of pairs is formula (4) with
\[
 1<x_i\le b+1,\qquad -\min_i x_i\le h\le(b-1)\min_i x_i,\qquad
                    \lambda=b(x_1+x_2)-h.                          \tag{8}
\]
In particular the possible certainty numbers are
\[
                         (b+1,(2b+1)(b+1)] .
\]

Indeed, in §3 the only initial use of finite domination was to exclude $x_i=b+1$. At that endpoint the Choi compression itself forces $c=0$. The determinant inequality and the remainder of the proof continue to hold. The first part of §4 then gives formula (4), irrespective of the values of the domination constants. Complete positivity of a direct-sum map is equivalent to that of every summand-to-summand transition. On the partner side, the self-transition Choi eigenvalues perpendicular and parallel to $\Omega$ are respectively
\[
          (x_i-h/(b-1))/\lambda,\qquad (x_i+h)/\lambda .
\]
Their nonnegativity is exactly the bound on $h$. All other transitions are completely positive automatically.

Conversely, (8) gives positive $\lambda$ and $|h|<\lambda$. The fixed algebra and entropy computations in §§1–2 still apply, including the endpoints where one Choi eigenvalue vanishes. Setting $m=\min_i x_i$ gives
\[
 \lambda\ge 2bm-(b-1)m>b+1,\qquad
 \lambda\le (2b+1)(b+1).
\]
To attain every value in the interval take $x_1=x_2=x$. The permitted range is $[(b+1)x,(2b+1)x]$ for each $1<x\le b+1$. In the interior of the total interval, $x$ can vary over a nondegenerate interval, so it can avoid both $x=b$ and $h=2bx-\lambda=0$. At the upper endpoint the two exceptions are already avoided. Thus both maps may be taken non-idempotent throughout.

The number in this enlarged family may depend on the choice of partner for a fixed first map. Requiring equality to both domination constants, as in CLASSIFICATION.md, removes that ambiguity.
