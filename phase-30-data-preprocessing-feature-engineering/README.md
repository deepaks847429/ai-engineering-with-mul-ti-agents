# Phase 30 — Data Preprocessing & Feature Engineering

> Machine Learning track. Topics copied from the [ML & DL roadmap](../ML-DL-ROADMAP.md). Notes, exercises and solutions get added here when you reach this phase.

### Module 30 — Data Preprocessing & Feature Engineering

**Cleaning**

- [ ] Missing values: deletion, mean/median/mode, constant, KNN imputer, iterative imputer, missing-indicator
- [ ] Outliers: IQR rule, z-score, winsorizing, Isolation Forest; when to keep them
- [ ] Duplicates, inconsistent categories, wrong data types

**Encoding categorical features**

- [ ] Label, ordinal, one-hot, dummy variable trap
- [ ] Target (mean) encoding, frequency encoding, binary encoding, hashing
- [ ] High-cardinality features

**Scaling and transforms**

- [ ] Standardization, min-max scaling, robust scaling, normalization
- [ ] Which models need scaling and which do not
- [ ] Log, square-root, Box-Cox, Yeo-Johnson transforms
- [ ] Binning / discretization

**Creating features**

- [ ] Interaction and polynomial features
- [ ] Date/time features, lags, rolling aggregates
- [ ] Group aggregates; domain-driven features
- [ ] Text features (counts, TF-IDF) and embeddings as features

**Feature selection**

- [ ] Filter methods: variance threshold, correlation, chi-square, mutual information, ANOVA F-test
- [ ] Wrapper methods: forward, backward, Recursive Feature Elimination (RFE)
- [ ] Embedded methods: Lasso, tree-based importance
- [ ] Multicollinearity and Variance Inflation Factor (VIF)

**Imbalanced data**

- [ ] Random over/under-sampling, SMOTE, ADASYN, class weights

**Doing it safely**

- [ ] Fit preprocessing on train only (avoiding leakage)
- [ ] `Pipeline`, `ColumnTransformer`, custom transformers

- 🛠 **Project:** build one reusable scikit-learn preprocessing pipeline for a messy real dataset
