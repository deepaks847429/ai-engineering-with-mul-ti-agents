# Phase 35 — Model Evaluation, Tuning & Interpretability

> Machine Learning track. Topics copied from the [ML & DL roadmap](../ML-DL-ROADMAP.md). Notes, exercises and solutions get added here when you reach this phase.

### Module 35 — Model Evaluation, Tuning & Interpretability

**Validation**

- [ ] Hold-out vs cross-validation
- [ ] K-fold, stratified K-fold, leave-one-out, group K-fold, time-series split
- [ ] Nested cross-validation
- [ ] Learning curves and validation curves; diagnosing bias vs variance

**Hyperparameter tuning**

- [ ] Grid search, random search, successive halving
- [ ] Bayesian optimization: Optuna, Hyperopt
- [ ] Search spaces, budgets, avoiding overfitting to the validation set

**Comparing models**

- [ ] Choosing the metric that matches the business goal
- [ ] Statistical comparison of models; confidence intervals with bootstrapping
- [ ] Error analysis: slicing by segment, inspecting the worst predictions

**Interpretability**

- [ ] Global vs local explanations
- [ ] Feature importance, permutation importance
- [ ] Partial Dependence Plots, ICE plots
- [ ] SHAP, LIME
- [ ] Fairness, bias and responsible ML

**Workflow**

- [ ] Experiment tracking: MLflow, Weights & Biases
- [ ] Saving models: `joblib`, `pickle`, and their risks
- [ ] AutoML overview: PyCaret, auto-sklearn, H2O, FLAML

- 🛠 **Project:** take a Module 32 or 33 model, tune it with Optuna, and explain it with SHAP
