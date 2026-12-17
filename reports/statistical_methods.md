# Statistical methods

- **Kruskal–Wallis H test:** non-parametric comparison of a numeric feature across independent defect categories. H0: all category distributions are identical; H1: at least one differs. Report H, p-value and epsilon-squared effect-size estimate.
- **Pairwise Mann–Whitney U:** follow-up comparisons; Holm correction controls family-wise error across the tested pairs.
- **Chi-square test of independence:** association between steel type indicators and defect category. H0: independence; H1: association. Report chi-square, degrees of freedom, p-value and Cramér's V.
- **Spearman correlation:** monotonic association among numeric measurements.

A small p-value is not proof of causality or practical importance. Independence, sampling design, multiple testing and the fact that the data contains defect observations only limit interpretation. Check expected contingency-table counts before relying on chi-square asymptotics.
