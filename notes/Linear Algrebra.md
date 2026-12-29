| Operations             |                           |                           |
| ---------------------- | ------------------------- | ------------------------- |
| Exchange rows          | $E_i \leftrightarrow E_j$ | $det(B) = -det(A)$        |
| Multiply by $c \neq 0$ | $E_i \coloneq cE_i$       | $det(B) = c \cdot det(A)$ |
| Add $c \neq 0$         | $E_i \coloneq E_i + cE_j$ | $det(B) = det(A)$         |

Echelon form: every pivot (first non-zero element) in row has more leading zeroes than the last row
System is inconsistent **iff** it contains a row with only zeroes before | and non-zero after (0x = 7)
System has 1 unique solution **iff** its echelon form contains as many pivots as variables
Reduced echelon form: every pivot = 1 and is only non-zero in column

## Gauss-elimination

1. **Rows with trailing zeroes**: row exchange to reduce those
2. Pick any row, make first element 1 by multiplying by constant
3. Pick another row, add/subtract and/or multiply to make first element 0
4. Make first non-zero element of that row 1
5. Repeat until (reduced) echelon form

## Homogenous

Trivial solution: all = 0, basic: non-trivial
If pivots (k) < vars (n): (k-n) different basic solutions
$$H = c_1H_1 + ... + c_{n-k}H_{n-k}$$

### To find $H(_i)$

1. Convert system to echelon form
2. For each non-pivot col:
   1. Keep it and all pivot cols
   2. Find non-zero solution for this system (homo)
   3. Augment with 0's on removed columns
   4. That's $H_i$
3. That's $H$

$$\text{Parametric representation: } S=P+H \text{ , where }P = \text{a particular solution for the nonhomo (solution for pivot-only columns)}$$

Vectors independent iff $\forall a_i = 0$ is only solution to $\sum a_i v_i = 0$

- N variables -> n pivots

So finding dependence = finding non-zero solution for homo system, $\text{independent}(V) \Leftrightarrow \neg \exists_{v \in V}$ that can be expressed by other components in V
Echelon form, n vars = n pivots -> independent

Basis requirements: independent, and spanning (every vec in V can be expressed using these axes)

Linear maps ($f(x) = cx$) preserve:

1. $f(0) = 0$
2. $-f(v)=f(-v)$
3. $f(v+v^\prime) = f(v) + f(v^\prime)$
4. $f(av) = a \cdot f(v)$

Prove linearity:

- Preserve addition: f((a, b) + (x, y)) = f(a, b) + f(x, y)$
- Preserve multiplication: f(a \cdot (x, y)) = f(ax, ay)$
- f(0)=0, -f(x, y) = f(-x, -y)

## Image and Kernel

Homogenous solutions $\in$ kernel
Non-homogenous solutions exist **iff** right side of | $\in$ image

$dim(V) = dim(ker(V)) + dim(im(V))$, image = pivots columns, kernel = non-pivot columns

$g \circ f = g(f(\dots)) = M_g \cdot M_f$

Only invertible if n-pivots = dim(M)
$M^{-1} = \frac{1}{ad-bc \text{ (determinant)}} \begin{bmatrix} d & -b \\ -c & a \end{bmatrix}$
$(A|I) \rightarrow (I| A^{-1})$

# Vectors

$$||\vec{a-b}||^2 = ||\vec{a}||^2 + ||\vec{b}||^2 - 2ab \space cos(\gamma)$$
$$ cos(\gamma) = \frac{vw^T}{||v|| \space ||w||} $$
$$v_{||} = pw = \frac{\langle v,w  \rangle}{\langle w,w \rangle} w \text{ (v projected to w)}$$
$v_\perp = v - v_{||}$

## Gram-Schmidt ortho:

1. $v^\prime_1 =$ any vector in $V$
2. $v^\prime_{i+1} = v_{i+1} - \frac{\langle v_{i+1}, v^\prime_i \rangle}{\langle v^\prime_i, v^\prime_i \rangle}v^\prime_i - \dots - \frac{\langle v_{i+1}, v^\prime_1 \rangle}{\langle v^\prime_1, v^\prime_1 \rangle}v^\prime_1$
   Projection onto ortho subspace is $\sum_i \frac{\langle v, w_i \rangle}{\langle w_i, w_i \rangle}v^\prime_i$
