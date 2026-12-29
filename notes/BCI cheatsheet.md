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

# Methods where

- ICA: Both
- LDA: Both
- CSP: ERD/ERS
- SPoC: ERD/ERS
- EEGNet: Both
