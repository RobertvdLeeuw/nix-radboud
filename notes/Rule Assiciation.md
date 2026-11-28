$$\{A, B\} \rightarrow \{C\}$$

Support $\sigma = $ frequency of $\{A, B, C\}$
Confidence $ c(X \rightarrow Y) = \frac{\sigma(X \cup Y)}{\sigma(X)}$
RA wants the rules above some threshold support (frequent occurence) and threshold confidence (frequently bought together)

1. Generate frequent itemsets (min support)
   - Support is symmetric so collapses search space
   - $X \subseteq Y \rightarrow \sigma(X) \geq \sigma(Y)$ hence if itemset is below threshold, all its supersets are too
   - Generate k-itemsets, remove below threshold, generate k+1-itemsets (by merging k-itemsets), repeat
2. For each itemset, find rules (min confidence)
   - Gen another lattice in same fashion, but for determining antecedent and consequent sets ($k = ||\text{consequent}||$).
