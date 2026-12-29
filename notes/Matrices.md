TODO: Inner (dot) vs outer vs mat mult vs hamarand vs etc

## Products

Dot/inner: $\vec{u} \cdot \vec{v} = \vec{u}^T \vec{v} = \vec{v} \cdot \vec{u} \in \mathbb{R}$ (projection length)
Outer: $\vec{u} \otimes \vec{v} = \vec{u}\vec{v}^T = (\vec{v^T} \otimes \vec{u^T})^T \in \mathbb{R}^{|u| \times |v|}$

## Linear transformations

$$ \text{1 dim: }
\begin{bmatrix}
x
\end{bmatrix} \rightarrow
\begin{bmatrix}
a \\ b
\end{bmatrix}
\begin{bmatrix}
x
\end{bmatrix} =
\begin{bmatrix}
ax \\ bx
\end{bmatrix}
$$

$$ \text{2 dim: }
\begin{bmatrix}
  x \\ y
\end{bmatrix} \rightarrow

\begin{bmatrix}
a \\ c
\end{bmatrix}
\begin{bmatrix}
x
\end{bmatrix}
+
\begin{bmatrix}
b \\ d
\end{bmatrix}
\begin{bmatrix}
y
\end{bmatrix}
=
\begin{bmatrix}
  a & b \\ c & d
\end{bmatrix}

\begin{bmatrix}
  x \\ y
\end{bmatrix}
=
\begin{bmatrix}
  ax + by \\ cx + dy
\end{bmatrix}

\text{  (} \begin{bmatrix} a\\c\end{bmatrix} \text{ and } \begin{bmatrix} b\\d\end{bmatrix} \text{ are basis-vectors)}
$$

$$ \text{n-dim:}
\begin{bmatrix}
f_1 \\ f_2 \\ \vdots \\ f_n
\end{bmatrix} \rightarrow

\begin{bmatrix}
w_{11} & w_{12} & \dots & w_{1n} \\
w_{21} & w_{22} & \dots & w_{2n} \\
\vdots & \vdots & \ddots  & \vdots \\
w_{n1} & w_{n2} & \dots & w_{nn}
\end{bmatrix}
\begin{bmatrix}
f_1 \\ f_2 \\ \vdots \\ f_n
\end{bmatrix}
=
\begin{bmatrix}
w_{11}f_1 + w_{12}f_2 + \dots + w_{1n}f_n \\
w_{21}f_1 + w_{22}f_2 + \dots + w_{2n}f_n \\
\vdots \\
w_{n1}f_1 + w_{n2}f_2 + \dots + w_{nn}f_n
\end{bmatrix}
$$

## Determinants

$$A = M_{n\times n} \text{ , } |det(A)| = \text{the factor by which a transformation matrix scales any area of the input space}$$
$$det(A) \gt 0 \rightarrow \text{orientation preserved, }det(A) \lt 0 \rightarrow \text{orientation flipped}$$

$$det[a] = a$$
$$det\begin{bmatrix}a & b \\ c & d \end{bmatrix} = ad -bc$$

## Basis vectors

$$
\begin{bmatrix}
a \\ c
\end{bmatrix}
\begin{bmatrix}
x
\end{bmatrix}
+
\begin{bmatrix}
b \\ d
\end{bmatrix}
\begin{bmatrix}
y
\end{bmatrix}
 =
\vec{a}x + \vec{b}y \text{ , } \vec{a} \text{ and } \vec{b} \text{ are basis vectors}
$$

Add how to translate between basis vectors

## Eigen stuff

$$\vec{v} = \text{eigenvector, } A = M_{n\times n} \rightarrow A\vec{v} = \lambda \vec{v} \text{ where eigenvalue = } \lambda \in \mathbb{R}$$
Eigenvector of a transformation matrix/vector = the vector whose direction is not altered by the transformation, only stretched or squashed. Eigenvalue = the factor by which the transformation stretches the eigenvector. Negative eigenvalue = flipped direction

To solve for eigen vector(s) and value(s):
$$(A-\lambda I) \vec{v} = \vec{0} \text{ where } \vec{v} \neq \vec{0}$$
$$det(A-\lambda I) = \prod (A_{ii} - \lambda) = 0$$
All this is somehow a mapping from whatever coordinate system to a lower dimension, figure out how

$$ A\text{ : }
\begin{cases}
A_{ij}=0 & i \neq j \\
A_{ij} = \lambda_i & i = j
\end{cases} \rightarrow \text{simple scaling transformation, every vector is eigen}
$$

### Eigendecomposition

$$A=DQD^{-1} \text{, where } A = \text{eigenvalues, D = diagonal matrix of A, Q = a matrix where each col is an eigenvector}$$
Changing base vector to eigenvectors means every coordinate will be a diagonal matrix (which is much easier to work with) - called eigenbasis

## Singular Value Decomposition

SVD can turn a matrix of any shape into a decomposition into symmetric matrices (which have ortho eigenvectors)

$$A=U \Sigma V^T, \space U = \text{eigenvectors of } AA^T \text{ (inner)}, \space \Sigma = \text{diag matrix of roots of eigenvalues of } A^TA \text{ or } AA^T \text{ (outer)}, \space V = \text{eigenvectors of } A^TA$$

## Open Questions

- Why is the determinant the product of all eigenvalues? Because it's the sum of scale n each independent axis = amount that area is scaled on transformation
  - Convert to eigenbasis -> lintrans mat is diagonal
  - Diagonal -> symmetric -> orthogonal eigenvectors
  - Orthogonal eigenvectors means scale of area = scale of x * scale of y * ...

# Transforming bases

$$T_{B \Rightarrow C} = C^{-1}B \text{ , where bases are columns: } B = [u_1, u_2, \dots, u_n], C = [w_1, w_2, \dots, w_n]$$
$M^{-1} = \frac{1}{ad-bc \text{ (determinant)}} \begin{bmatrix} d & -b \\ -c & a \end{bmatrix}$
Laplace expansion minors summing, alternating signs (+ first)
Determinant for upper triangle matrix is sum of diagonals

For vectors: $A_C = T_{B \Rightarrow C} \cdot A_B$
For matrices: $A_C = T_{B \Rightarrow C} \cdot A_B \cdot T_{C \Rightarrow B}$

Eigenbasis: $P = A_B = T_{V \Rightarrow B} \begin{bmatrix} \lambda_1 & 0 & \dots & 0 \\ 0 & \lambda_2 & & 0 \\ \vdots && \ddots & 0 \\ 0 & 0 & \dots & \lambda_n \end{bmatrix} T_{B \Rightarrow V} \text{ , where V = eigenbasis (column of eigvecs), and B = original space base}$

## Finding eigenvalues

$$Av = \lambda v \Rightarrow (A-\lambda I)v = 0$$
$A-\lambda I$ must be invertible, hence determinant of 0
$det(A-\lambda I) = 0 \Rightarrow \lambda^2 + a\lambda + b = 0$ is the characteristic polynomial of $A$
