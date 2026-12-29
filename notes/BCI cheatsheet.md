# Electrode placement

odd = left, even = right
F = frontal, T = temporal, C = central, P = parietal, O = occipital, z = midline

![[BCI electrodes.png]]

# Nyquist

Freq: half of sample freq, largest informative frequency. Rate: twice the freq of the highest component in signal, min sampling rate to avoid aliasing.

# Frequency bands

- Delta: 0.1-4Hz
- Theta: 4-8Hz
- Alpha: = 8-12Hz (occipital)
- Mu: 8-13Hz (postcentral, somatosensory cortex)
- Beta: 12-30Hz
- Gamma: 30-100Hz

# Model direction (spatial filters)

Forward: $x(t)=As(t)$ how sources mix to sensors

Backward: $\hat{s}=W^T x(t)$, unmixing from sensors to sources

- ICA

# Regularizations

- L1: $|w|$
- L2: $w^Tw$

# Methods

## ICA

- Where: Both ERP and ERD/ERS
- Objective: Max abs kurtosis, max negentropy, mutual info: minimize
- Analytical solution: None/GD

## LDA

- Where: Both ERP and ERD/ERS
- Objective func:
  $$argmax_w = \frac{(m_1-m_2)^2}{s_1^2 + s_2^2} \text{ (projected) ,} \frac{w^T S_B w}{w^T S_W w} \text{ (original)}$$
- Analytical solution:
  $$w= S_W^{-1}(m_2-m_1), \space b= -\frac12 w^T (m_1 + m_2)$$

## CSP

- Where: ERD/ERS
- Objective func:
  $$argmax_w = \frac{w^T S_1 w}{w^T S_2 w}$$
- Analytical solution: $\Sigma_1w = \lambda(\Sigma_1 + \Sigma_2)w$ (generalized eigenvalue decomp)

### Sub-band

For each freq band: freq filter, CSP, LDA
Then fuse scores somehow, then clasify

### Filterbank

For each freq band: freq filter, CSP
Then feature select best CSP filters, then clasify

## SPoC

- Where: ERD/ERS
- Objective function:
  $argmax_w = \frac{w^T \lbrace C(e)z(e) \rbrace w}{w^T \overline{C} w} \text{, where C(e) is cov mat of epoch, } \overline{C} \text{ is avg cov mat over all epochs, } z(e) \text{ is score of epoch}$

## EEGNet

- Where: Both ERP and ERD/ERS
- Spectral filter: first (channel-wise) convolution
- Spatial filter: Depthwise convolution

## Linear regression

- Objective func: $argmin_w (\textbf{y - Xw})^2$
- Analytical solution:
  $w=(X^TX)^{-1} X^T y$

## Logistic regression

$$h_w(x) = \frac{1}{1+e^{-w^tx}}$$

- Objective func:
  $$-y\cdot log(h_w(x)) - ((1-y)log(1-h_w(x))) = \begin{cases} -log(h_w(x)) & y = 1 \\ -log(1- h_w(x)) & y=0\end{cases}$$
- Analytical solution: None/GD

# Misc

Bandpower: Integral \[freq min, freq max\] in freq domain
