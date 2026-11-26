# Machine Learning & Deep Learning — Complete Roadmap

> The full ML and DL syllabus for this repo, from maths to deployed models.
> It expands two short sections of the main [roadmap](README.md): **Phase 4.1 (Classical ML)** and **Phase 3 (Deep Learning, bootcamp Modules 27–33)**.
> Folders `phase-27` to `phase-51` each hold one module from this file.

---

## How to use this roadmap

- **Order matters.** Machine Learning (27–40) comes before Deep Learning (41–51). Every DL idea (loss, gradient descent, overfitting, evaluation) is easier after you have met it in classical ML.
- **Every topic is a checkbox.** A module is done when you can build its project without a tutorial and explain its ideas out loud.
- **Same study pattern as earlier phases:** `notes.md` → `exercises.py` → `INTERVIEW_QUESTIONS.md`.
- **Code every algorithm twice:** once from scratch in NumPy (to understand it), once with the library (to use it).

### Folder numbers vs bootcamp module numbers

The bootcamp PDF numbers its deep learning modules 27–33. In this repo the ML track takes folders 27–40, so the bootcamp's deep learning modules move to folders 42–49:

| Bootcamp module | Folder in this repo |
|---|---|
| 27 — Math & PyTorch Foundations | `phase-27` (maths) + `phase-41`, `phase-42` |
| 28 — Robust Deep Learning & Computer Vision | `phase-43`, `phase-44` |
| 29 — Sequence Modelling & Multi-IO | `phase-45` |
| 30 — Transformers from Scratch | `phase-46` |
| 31 — Deep Generative Models | `phase-47` |
| 32 — LLM Internals | `phase-48` |
| 33 — Fine-Tuning, LoRA/QLoRA | `phase-49` |

### All modules at a glance

Priority is for **AI Engineer / GenAI jobs**: **Must** = asked in most interviews, **Good** = helps and is sometimes asked, **Deep** = for ML engineer / research roles.

| # | Module | Track | Priority | Time |
|---|---|---|---|---|
| 27 | Math for Machine Learning | ML | Good | 2–3 weeks |
| 28 | NumPy, Pandas & EDA | ML | Must | 1–2 weeks |
| 29 | ML Fundamentals | ML | Must | 1 week |
| 30 | Data Preprocessing & Feature Engineering | ML | Must | 1 week |
| 31 | Regression | ML | Must | 1 week |
| 32 | Classification | ML | Must | 1–2 weeks |
| 33 | Decision Trees & Ensembles | ML | Must | 1–2 weeks |
| 34 | Unsupervised Learning | ML | Good | 1–2 weeks |
| 35 | Model Evaluation, Tuning & Interpretability | ML | Must | 1 week |
| 36 | Time Series | ML | Deep | 1 week |
| 37 | Recommender Systems | ML | Good | 1 week |
| 38 | Classical NLP | ML | Good | 1 week |
| 39 | Reinforcement Learning Basics | ML | Deep | 1 week |
| 40 | ML in Production | ML | Good | 1–2 weeks |
| 41 | Neural Network Fundamentals | DL | Must | 1–2 weeks |
| 42 | PyTorch Foundations | DL | Must | 1–2 weeks |
| 43 | Training Deep Networks | DL | Good | 1–2 weeks |
| 44 | CNNs & Computer Vision | DL | Good | 2 weeks |
| 45 | Sequence Models | DL | Good | 1–2 weeks |
| 46 | Transformers from Scratch | DL | Must | 2–3 weeks |
| 47 | Deep Generative Models | DL | Deep | 2 weeks |
| 48 | LLM Internals | DL | Good | 1–2 weeks |
| 49 | Fine-Tuning, LoRA/QLoRA | DL | Must | 1–2 weeks |
| 50 | Advanced Deep Learning Topics | DL | Deep | 2 weeks |
| 51 | DL Deployment & Optimization | DL | Good | 1 week |

**Short on time?** Do only the **Must** rows first (about 12–16 weeks at 10–15 hrs/week), then come back for the rest.

---

## Track 1 — Machine Learning (Modules 27–40)

### Module 27 — Math for Machine Learning

**Linear algebra**

- [ ] Scalars, vectors, matrices, tensors; shapes and notation
- [ ] Vector operations: addition, scalar multiplication, dot product
- [ ] Norms (L1, L2), distance, cosine similarity
- [ ] Matrix multiplication, transpose, identity, inverse, determinant, rank, trace
- [ ] Linear independence, span, basis, linear transformations
- [ ] Solving systems of linear equations
- [ ] Orthogonality and projections
- [ ] Eigenvalues and eigenvectors; eigendecomposition
- [ ] Singular Value Decomposition (SVD)
- [ ] Positive definite matrices; covariance matrix

**Calculus**

- [ ] Functions, limits, derivatives; rules (power, product, quotient)
- [ ] Partial derivatives and the gradient
- [ ] Chain rule (the heart of backpropagation)
- [ ] Jacobian and Hessian
- [ ] Maxima, minima, saddle points; convex vs non-convex functions
- [ ] Integrals as area and as expectation (concept level)
- [ ] Taylor series approximation (concept level)

**Probability**

- [ ] Sample space, events, axioms; conditional probability; independence
- [ ] Bayes' theorem; prior, likelihood, posterior
- [ ] Random variables; PMF, PDF, CDF
- [ ] Expectation, variance, standard deviation, covariance, correlation
- [ ] Distributions: Bernoulli, Binomial, Poisson, Uniform, Normal, Exponential, Multinomial
- [ ] Joint, marginal and conditional distributions
- [ ] Law of large numbers; Central Limit Theorem
- [ ] Maximum Likelihood Estimation (MLE) and Maximum A Posteriori (MAP)

**Statistics**

- [ ] Descriptive stats: mean, median, mode, range, variance, percentiles, IQR, skewness, kurtosis
- [ ] Population vs sample; sampling methods; sampling bias
- [ ] Confidence intervals
- [ ] Hypothesis testing: null/alternative, p-value, significance level, Type I and Type II errors, power
- [ ] Tests: z-test, t-test, chi-square, ANOVA
- [ ] A/B testing
- [ ] Correlation vs causation; Pearson vs Spearman

**Information theory**

- [ ] Entropy, cross-entropy, KL divergence, mutual information

**Optimization**

- [ ] Objective / loss functions; gradient descent and the learning rate
- [ ] Batch, stochastic and mini-batch gradient descent
- [ ] Local vs global minima; convexity
- [ ] Constrained optimization and Lagrange multipliers (concept level, used by SVM)

- 🛠 **Mini project:** implement gradient descent in NumPy to fit a line, and plot the loss going down

### Module 28 — NumPy, Pandas & Exploratory Data Analysis

**NumPy**

- [ ] Arrays, dtype, shape, reshape; creating arrays
- [ ] Indexing, slicing, boolean masks, fancy indexing
- [ ] Broadcasting and vectorization (why loops are slow)
- [ ] Aggregations along axes; sorting; `np.where`
- [ ] Linear algebra with `np.linalg`; random numbers and seeds

**Pandas**

- [ ] Series and DataFrame; reading CSV, Excel, JSON, SQL
- [ ] Selecting with `loc` / `iloc`; filtering; sorting
- [ ] Handling missing values and duplicates
- [ ] `groupby`, aggregation, `transform`
- [ ] `merge`, `join`, `concat`; pivot tables, `melt`
- [ ] `apply`, `map`; string and datetime methods; categorical dtype
- [ ] Memory and speed basics; when to reach for Polars or DuckDB

**Visualization**

- [ ] matplotlib, seaborn, plotly
- [ ] Histogram, box plot, violin plot, scatter, bar, line, heatmap, pair plot
- [ ] Choosing the right chart for the question

**Exploratory Data Analysis (EDA)**

- [ ] Univariate, bivariate and multivariate analysis
- [ ] Distributions, skew, outliers
- [ ] Correlation matrix; relationship of each feature with the target
- [ ] Data quality checks: missing, duplicates, wrong types, impossible values
- [ ] Writing an EDA summary with findings and hypotheses

**Tools**

- [ ] Jupyter, Google Colab, Kaggle notebooks and datasets
- [ ] SQL for analysis: joins, GROUP BY, window functions, CTEs

- 🛠 **Project:** full EDA report on a Kaggle dataset (Titanic or House Prices) with at least 5 written findings

### Module 29 — Machine Learning Fundamentals

- [ ] What ML is; AI vs ML vs DL vs GenAI
- [ ] Supervised, unsupervised, semi-supervised, self-supervised, reinforcement learning
- [ ] Regression vs classification; features, labels, samples
- [ ] Parametric vs non-parametric models; instance-based vs model-based learning
- [ ] Batch vs online learning
- [ ] The ML workflow: problem framing → data → features → model → evaluation → deployment → monitoring
- [ ] Train / validation / test split; why the test set is touched once
- [ ] Overfitting and underfitting; generalization
- [ ] Bias–variance trade-off
- [ ] Loss functions and cost functions
- [ ] Parameters vs hyperparameters
- [ ] Baseline models (always beat a dumb baseline first)
- [ ] Data leakage: what it is and how it happens
- [ ] Curse of dimensionality
- [ ] The i.i.d. assumption; distribution shift
- [ ] No Free Lunch theorem; Occam's razor
- [ ] scikit-learn API: `fit`, `predict`, `transform`, `score`; estimators and transformers
- [ ] Reproducibility: random seeds, environments, versioned data
- 🛠 **Mini project:** train your first scikit-learn model end to end on the Iris dataset, with a proper split and a baseline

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

### Module 31 — Regression

- [ ] Simple and multiple linear regression
- [ ] Ordinary Least Squares; the normal equation
- [ ] Linear regression with gradient descent, coded from scratch
- [ ] Assumptions: linearity, independence, homoscedasticity, normal residuals, no multicollinearity
- [ ] Residual analysis and diagnostic plots
- [ ] Interpreting coefficients and p-values
- [ ] Polynomial regression
- [ ] Regularization: Ridge (L2), Lasso (L1), Elastic Net; why L1 gives sparsity
- [ ] Metrics: MAE, MSE, RMSE, R², adjusted R², MAPE; when each misleads
- [ ] Other regressors: KNN regressor, Support Vector Regression, decision tree regressor
- [ ] Generalized Linear Models (Poisson regression); quantile regression
- 🛠 **Project:** house price prediction, comparing linear, Ridge and Lasso with an honest write-up

### Module 32 — Classification

**Logistic regression**

- [ ] Sigmoid, odds and log-odds, decision boundary
- [ ] Log loss (binary cross-entropy); maximum likelihood view
- [ ] Multiclass: one-vs-rest, one-vs-one, softmax (multinomial) regression
- [ ] Regularization in logistic regression

**K-Nearest Neighbours**

- [ ] Distance metrics: Euclidean, Manhattan, Minkowski, cosine
- [ ] Choosing k; weighted KNN; KD-tree and ball tree

**Naive Bayes**

- [ ] Bayes' theorem in classification; the "naive" independence assumption
- [ ] Gaussian, Multinomial, Bernoulli variants; Laplace smoothing

**Support Vector Machines**

- [ ] Maximum margin, support vectors, hard vs soft margin, the C parameter
- [ ] Hinge loss
- [ ] Kernel trick: linear, polynomial, RBF; gamma

**Other classifiers**

- [ ] Perceptron; Linear and Quadratic Discriminant Analysis (LDA, QDA)

**Classification metrics**

- [ ] Confusion matrix; accuracy and why it fails on imbalanced data
- [ ] Precision, recall, F1, F-beta, specificity
- [ ] ROC curve and AUC; precision–recall curve and average precision
- [ ] Log loss, Matthews Correlation Coefficient, Cohen's kappa
- [ ] Macro, micro and weighted averaging; multi-label metrics
- [ ] Threshold tuning; cost-sensitive decisions
- [ ] Probability calibration: Platt scaling, isotonic regression, calibration curves

- 🛠 **Project:** customer churn or spam classifier, with threshold chosen from a business cost

### Module 33 — Decision Trees & Ensemble Methods

**Decision trees**

- [ ] How a tree splits; Gini impurity, entropy, information gain, variance reduction
- [ ] ID3, C4.5, CART
- [ ] Pre-pruning and post-pruning; `max_depth`, `min_samples_split`, `min_samples_leaf`
- [ ] Strengths and weaknesses; why single trees overfit

**Bagging**

- [ ] Bootstrap sampling; bagging; out-of-bag error
- [ ] Random Forest: feature randomness, key hyperparameters
- [ ] Extra Trees

**Boosting**

- [ ] AdaBoost
- [ ] Gradient Boosting Machines: fitting residuals, learning rate, number of trees
- [ ] XGBoost: regularization, second-order gradients, missing-value handling
- [ ] LightGBM: histogram-based, leaf-wise growth, GOSS
- [ ] CatBoost: ordered boosting, native categorical handling
- [ ] Early stopping

**Combining models**

- [ ] Hard and soft voting; stacking; blending
- [ ] Bagging vs boosting: variance vs bias reduction

**Understanding the model**

- [ ] Impurity-based importance, permutation importance, SHAP for trees

- 🛠 **Project:** enter one Kaggle tabular competition with XGBoost or LightGBM and tune it properly
- 🛠 **Project A4 (from main roadmap):** tabular ML baseline vs LLM shootout

### Module 34 — Unsupervised Learning

**Clustering**

- [ ] K-Means: algorithm, k-means++ initialization, inertia, choosing k (elbow, silhouette)
- [ ] Mini-batch K-Means; K-Medoids
- [ ] Hierarchical clustering: agglomerative vs divisive, linkage types, dendrograms
- [ ] Density-based: DBSCAN, HDBSCAN, OPTICS
- [ ] Mean Shift; Spectral clustering
- [ ] Gaussian Mixture Models and the EM algorithm
- [ ] Cluster evaluation: silhouette, Davies–Bouldin, Calinski–Harabasz, Adjusted Rand Index, NMI

**Dimensionality reduction**

- [ ] PCA: covariance, eigenvectors, explained variance, scree plot
- [ ] Kernel PCA; SVD and Truncated SVD
- [ ] Linear Discriminant Analysis (as reduction)
- [ ] t-SNE and UMAP (for visualizing embeddings)
- [ ] ICA; Non-negative Matrix Factorization (NMF)
- [ ] Autoencoders as non-linear reduction (preview of Module 47)

**Anomaly detection**

- [ ] Statistical methods (z-score, IQR)
- [ ] Isolation Forest, Local Outlier Factor, One-Class SVM, Elliptic Envelope

**Association rule mining**

- [ ] Apriori, FP-Growth; support, confidence, lift

- 🛠 **Project:** customer segmentation with K-Means, then visualize text embeddings with UMAP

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

### Module 36 — Time Series

- [ ] What makes time series different; components: trend, seasonality, cycles, noise
- [ ] Resampling, rolling windows, decomposition
- [ ] Stationarity; ADF and KPSS tests; differencing
- [ ] Autocorrelation: ACF and PACF plots
- [ ] Baselines: naive, seasonal naive, moving average
- [ ] Exponential smoothing: simple, Holt, Holt-Winters
- [ ] AR, MA, ARMA, ARIMA, SARIMA, SARIMAX
- [ ] Prophet
- [ ] ML forecasting with lag and rolling features (XGBoost / LightGBM)
- [ ] Multivariate forecasting: VAR
- [ ] Validation: walk-forward, expanding and sliding windows
- [ ] Metrics: MAE, RMSE, MAPE, sMAPE, MASE
- [ ] Anomaly detection in time series
- [ ] Deep learning forecasting (pointer to Module 45: RNN/LSTM, and Transformer forecasters)
- 🛠 **Project:** sales or demand forecast, compared against a seasonal-naive baseline

### Module 37 — Recommender Systems

- [ ] Popularity-based recommendation
- [ ] Content-based filtering
- [ ] Collaborative filtering: user–user and item–item
- [ ] Similarity measures: cosine, Pearson, Jaccard
- [ ] Matrix factorization: SVD, ALS
- [ ] Explicit vs implicit feedback
- [ ] Cold-start problem; sparsity
- [ ] Hybrid recommenders
- [ ] Embedding-based retrieval and two-tower models (links to Phase 7 embeddings)
- [ ] Retrieval vs ranking stages
- [ ] Metrics: precision@k, recall@k, MAP, NDCG, MRR, coverage, diversity
- [ ] Libraries: Surprise, implicit, LightFM
- 🛠 **Project:** movie recommender on MovieLens, collaborative filtering vs embeddings

### Module 38 — Classical NLP

- [ ] Text preprocessing: tokenization, lowercasing, stop words, stemming, lemmatization, regex
- [ ] Bag of Words, n-grams, TF-IDF
- [ ] Text classification with Naive Bayes and logistic regression
- [ ] Sentiment analysis
- [ ] POS tagging, Named Entity Recognition, dependency parsing
- [ ] Topic modelling: LDA, NMF
- [ ] N-gram language models; perplexity
- [ ] Word embeddings: Word2Vec (CBOW, skip-gram), GloVe, FastText
- [ ] BM25 and lexical search (needed for hybrid RAG in Phase 9)
- [ ] Text similarity: cosine, Jaccard, edit distance
- [ ] Evaluation: BLEU, ROUGE, METEOR
- [ ] Libraries: NLTK, spaCy, gensim
- 🛠 **Project:** sentiment classifier, TF-IDF + logistic regression vs an LLM, compared on cost and accuracy

### Module 39 — Reinforcement Learning Basics

- [ ] Agent, environment, state, action, reward, policy, episode
- [ ] Markov Decision Processes
- [ ] Return and discount factor
- [ ] Value functions and the Bellman equations
- [ ] Exploration vs exploitation; epsilon-greedy
- [ ] Multi-armed bandits: UCB, Thompson sampling
- [ ] Dynamic programming: policy iteration, value iteration
- [ ] Monte Carlo methods
- [ ] Temporal-Difference learning: SARSA, Q-learning
- [ ] Policy gradient idea (REINFORCE)
- [ ] Model-free vs model-based; on-policy vs off-policy
- [ ] Gymnasium environments
- [ ] How this connects to RLHF in LLM training (Module 48)
- 🛠 **Project:** Q-learning agent that solves FrozenLake or Taxi

### Module 40 — ML in Production

- [ ] Framing a business problem as an ML problem; business metric vs model metric
- [ ] Data collection, labelling, data quality
- [ ] Data and model versioning: DVC, Git LFS
- [ ] Experiment tracking and model registry: MLflow
- [ ] Packaging models: `joblib`, ONNX
- [ ] Serving a model with FastAPI; batch vs real-time inference
- [ ] Docker for ML services
- [ ] Feature stores (concept); training–serving skew
- [ ] Monitoring: data drift, concept drift, performance decay
- [ ] Retraining strategies
- [ ] Safe rollout: A/B tests, shadow deployment, canary releases
- [ ] CI/CD for ML; testing ML code and data
- [ ] Model cards and documentation
- [ ] ML system design interviews: fraud detection, recommendation, search ranking, ad click prediction
- 🛠 **ML capstone:** one end-to-end project (data → pipeline → tuned model → FastAPI → Docker → README with results)

**✅ Track 1 exit criteria:** given a new tabular dataset, you can do EDA, build a leak-free pipeline, train and tune three model families, pick one with the right metric, explain it, and serve it behind an API.

---

## Track 2 — Deep Learning (Modules 41–51)

### Module 41 — Neural Network Fundamentals (bootcamp Module 27)

- [ ] From biological neuron to perceptron; the XOR limitation
- [ ] Multi-Layer Perceptron: neurons, layers, weights, biases
- [ ] Activation functions: sigmoid, tanh, ReLU, Leaky ReLU, ELU, GELU, Swish, softmax
- [ ] Why non-linearity is needed
- [ ] Forward propagation
- [ ] Loss functions: MSE, MAE, Huber, binary cross-entropy, categorical cross-entropy
- [ ] Computational graphs
- [ ] Backpropagation: derive it by hand for a 2-layer network
- [ ] Gradient descent on a network; epochs, batches, iterations
- [ ] Weight initialization: why zeros fail, Xavier/Glorot, He
- [ ] Universal approximation theorem
- [ ] Depth vs width
- [ ] Build a tiny autograd engine (micrograd style)
- 🛠 **Project:** neural network from scratch in NumPy that classifies MNIST digits

### Module 42 — PyTorch Foundations (bootcamp Module 27)

- [ ] Tensors: creation, dtype, shape, indexing, broadcasting
- [ ] Reshaping: `view`, `reshape`, `permute`, `squeeze`, `unsqueeze`
- [ ] Devices: CPU vs GPU, `.to(device)`
- [ ] Autograd: `requires_grad`, `backward`, `.grad`, `no_grad`, `detach`
- [ ] `nn.Module`, layers, parameters, `forward`
- [ ] Built-in losses and `torch.optim` optimizers
- [ ] `Dataset`, `DataLoader`, transforms, batching, shuffling
- [ ] The training loop: forward → loss → `zero_grad` → `backward` → `step`
- [ ] The evaluation loop: `model.eval()`, `torch.no_grad()`
- [ ] Learning rate and momentum
- [ ] Overfitting, dropout, evaluation with torchmetrics
- [ ] Saving and loading: `state_dict`, checkpoints
- [ ] TensorBoard logging
- [ ] Debugging shape errors; reproducibility
- [ ] TensorFlow / Keras taste: `Sequential`, `compile`, `fit`
- [ ] PyTorch Lightning overview
- 🛠 **Project 10 (Mini): Simple Neural Network in TensorFlow** — forward pass, training loop, evaluation
- 🛠 **Project 11 (Mini): MNIST Autoencoder** — your first generative model

### Module 43 — Training Deep Networks (bootcamp Module 28)

- [ ] PyTorch with OOP: clean Dataset, DataLoader, Model, Trainer classes
- [ ] Optimizers: SGD, momentum, Nesterov, AdaGrad, RMSProp, Adam, AdamW
- [ ] Learning-rate schedules: step, exponential, cosine, warmup, one-cycle; LR finder
- [ ] Batch size effects
- [ ] Vanishing and exploding gradients; gradient clipping
- [ ] ReLU vs ELU and dying ReLU
- [ ] Normalization: Batch Norm, Layer Norm, Group Norm, Instance Norm
- [ ] Regularization: L1/L2 weight decay, dropout, early stopping, label smoothing, data augmentation
- [ ] Residual (skip) connections
- [ ] Reading loss curves; diagnosing overfitting and underfitting
- [ ] Hyperparameter tuning for deep networks
- [ ] Mixed precision (AMP), gradient accumulation
- [ ] Multi-GPU and distributed training (concept level)
- [ ] Experiment tracking: Weights & Biases, TensorBoard
- [ ] A debugging recipe: overfit one batch first, then scale up
- 🛠 **Mini project:** take one model and show the effect of BatchNorm, dropout and LR schedule with tracked experiments

### Module 44 — CNNs & Computer Vision (bootcamp Module 28)

**Convolution basics**

- [ ] Images as tensors; channels
- [ ] Convolution: kernels, stride, padding, dilation, feature maps, receptive field
- [ ] Pooling: max, average, global average
- [ ] Output-size arithmetic
- [ ] 1×1 convolution, depthwise-separable convolution, transposed convolution

**Architectures**

- [ ] LeNet, AlexNet, VGG, Inception, ResNet, DenseNet
- [ ] MobileNet, EfficientNet, ConvNeXt
- [ ] Vision Transformer (ViT), Swin Transformer

**Training vision models**

- [ ] CNNs end to end: convolutional layers, augmentation, training, evaluation
- [ ] Augmentation: flips, crops, colour jitter, Mixup, CutMix
- [ ] Transfer learning and fine-tuning pretrained models (torchvision, timm)

**Vision tasks**

- [ ] Image classification
- [ ] Object detection: R-CNN family, SSD, YOLO; anchors, IoU, NMS, mAP
- [ ] Segmentation: semantic vs instance; U-Net, Mask R-CNN, SAM
- [ ] OCR, face recognition, pose estimation (overview)
- [ ] Interpretability: saliency maps, Grad-CAM
- [ ] OpenCV basics

- 🛠 **Project:** image classifier with transfer learning on your own photo dataset, with Grad-CAM explanations

### Module 45 — Sequence Models & Multi-IO Architectures (bootcamp Module 29)

- [ ] Sequential data; sequence task types (one-to-many, many-to-one, many-to-many)
- [ ] RNNs: hidden state, unrolling, backpropagation through time
- [ ] Why RNNs forget: vanishing gradients
- [ ] LSTM: cell state and gates
- [ ] GRU
- [ ] Bidirectional and stacked RNNs
- [ ] Embedding layers for text
- [ ] Forecasting with RNNs
- [ ] 1D CNNs for sequences
- [ ] Seq2seq encoder–decoder; teacher forcing
- [ ] Attention mechanism: Bahdanau and Luong
- [ ] Decoding: greedy and beam search
- [ ] CTC loss (speech and OCR)
- [ ] Multi-input and multi-output architectures
- [ ] Loss weighting for complex models
- 🛠 **Project 12: Multi-Input Models for OCR** — fuses image and metadata streams with multi-loss training

### Module 46 — Transformers from Scratch (bootcamp Module 30)

> Notes already started in [Transformers/](Transformers/README.md): vectors, attention, feed-forward network, one transformer block.

- [ ] Why Transformers replaced RNNs
- [ ] Self-attention: query, key, value; scaled dot-product attention
- [ ] Multi-head attention
- [ ] Positional encoding: sinusoidal, learned, relative, RoPE
- [ ] Masked (causal) attention; cross-attention
- [ ] Residual connections and Layer Norm; pre-norm vs post-norm
- [ ] Feed-forward network inside a block
- [ ] The full Transformer architecture
- [ ] Encoder-only (BERT), decoder-only (GPT), encoder-decoder (T5, BART)
- [ ] Pretraining objectives: MLM, CLM, next-sentence prediction, span corruption; GPT vs BERT
- [ ] Tokenizers: BPE, WordPiece, SentencePiece, Unigram
- [ ] Building a custom BPE tokenizer
- [ ] Decoding strategies: greedy, beam, top-k, top-p, temperature
- [ ] Attention cost: O(n²) and why context length is expensive
- [ ] Hugging Face `transformers` under the hood
- 🛠 **Project:** build and train a mini GPT (character or BPE level) from scratch in PyTorch

### Module 47 — Deep Generative Models (bootcamp Module 31)

- [ ] Generative vs discriminative models
- [ ] Autoencoders: undercomplete, denoising, sparse
- [ ] Variational Autoencoders: latent space, reparameterization trick, ELBO, KL term
- [ ] Train a face-generation VAE on CelebA
- [ ] GAN fundamentals: generator, discriminator, minimax game
- [ ] Implement a GAN for handwritten digit generation
- [ ] GAN problems: mode collapse, training instability
- [ ] GAN variants: DCGAN, WGAN, Conditional GAN, CycleGAN, StyleGAN
- [ ] Diffusion models: forward and reverse process, noise schedule, DDPM, DDIM
- [ ] U-Net denoiser; classifier-free guidance
- [ ] Latent diffusion / Stable Diffusion; text-to-image
- [ ] Flow matching, normalizing flows, autoregressive image models (overview)
- [ ] Evaluating generative models: FID, Inception Score
- [ ] TensorBoard for generative-model metrics
- 🛠 **Project:** GAN for digits and a VAE on CelebA, with samples and latent-space interpolation

### Module 48 — LLM Internals (bootcamp Module 32)

- [ ] KV cache
- [ ] Paged Attention · Flash Attention · Sparse Attention
- [ ] Modern block details: RoPE, RMSNorm, SwiGLU, grouped-query attention
- [ ] Quantization: what it is, bit widths, GGUF / AWQ / GPTQ
- [ ] Mixture of Experts
- [ ] Knowledge distillation
- [ ] Speculative decoding
- [ ] RLHF and DPO
- [ ] Chain of Thought and Tree of Thought
- [ ] How reasoning models are trained (overview)
- [ ] DeepSeek architecture case study
- [ ] Scaling laws: parameters, data, compute
- [ ] Pretraining data pipelines (overview)
- [ ] Mechanistic interpretability (overview)
- 🛠 **Mini project:** add a KV cache to your Module 46 mini GPT and measure the speed-up

### Module 49 — Fine-Tuning, LoRA/QLoRA & Trending Topics (bootcamp Module 33)

- [ ] Pretraining vs fine-tuning; when to fine-tune and when *not* to
- [ ] RAG vs fine-tuning vs prompting
- [ ] Full fine-tuning vs parameter-efficient fine-tuning (PEFT)
- [ ] LoRA and QLoRA; rank, alpha, target modules
- [ ] Other PEFT methods: adapters, prefix tuning, prompt tuning, DoRA
- [ ] Preparing instruction datasets; chat templates; synthetic data
- [ ] Hands-on fine-tuning with Unsloth
- [ ] Hugging Face stack: `transformers`, `peft`, `trl`, `bitsandbytes`, `datasets`
- [ ] Training hyperparameters and monitoring
- [ ] Evaluating a fine-tune against the base model
- [ ] Catastrophic forgetting; overfitting on small datasets
- [ ] Merging adapters; exporting to GGUF; running in Ollama
- [ ] Fine-tuning BERT-style classifiers and embedding models
- [ ] Diffusion models · Vision Transformers · CLIP recap
- 🛠 **Project:** fine-tune an open model with LoRA on your own dataset and measure whether it beats the base model

### Module 50 — Advanced Deep Learning Topics

- [ ] Self-supervised and contrastive learning: SimCLR, MoCo, BYOL, DINO, Masked Autoencoders
- [ ] Multimodal models: CLIP, vision-language models
- [ ] Graph Neural Networks: graphs, message passing, GCN, GraphSAGE, GAT; PyTorch Geometric
- [ ] Deep Reinforcement Learning: DQN, policy gradients, actor-critic, PPO
- [ ] Speech and audio: spectrograms, wav2vec, Whisper
- [ ] Few-shot and meta-learning
- [ ] Domain adaptation; continual learning
- [ ] Adversarial examples and robustness
- [ ] Uncertainty estimation and Bayesian deep learning (overview)
- [ ] Neural Architecture Search (overview)
- [ ] Federated learning (overview)
- [ ] State-space models such as Mamba (overview)
- 🛠 **Mini project:** pick one topic and reproduce a small result (for example node classification with a GCN on Cora)

### Module 51 — DL Deployment & Optimization

- [ ] Exporting models: TorchScript, ONNX, `torch.compile`
- [ ] Inference runtimes: ONNX Runtime, TensorRT, OpenVINO
- [ ] Model compression: post-training quantization, quantization-aware training, pruning, distillation
- [ ] GPU basics: CUDA, VRAM budgeting, batch inference
- [ ] Profiling latency and throughput
- [ ] Serving: FastAPI, TorchServe, Triton Inference Server, BentoML
- [ ] Edge and mobile: TFLite / LiteRT, Core ML, ExecuTorch
- [ ] LLM serving (see main roadmap Phase 4.4: vLLM)
- [ ] Monitoring deployed models; cost per prediction
- 🛠 **Project:** export a trained model to ONNX, quantize it, and benchmark speed and accuracy before and after

**✅ Track 2 exit criteria:** you can explain backpropagation and attention on a whiteboard, you have trained a mini GPT from scratch, and you have fine-tuned an open model with LoRA and measured whether it beat the base model.

---

## Suggested resources (free unless noted)

| Topic | Resource |
|---|---|
| Maths intuition | 3Blue1Brown: Essence of Linear Algebra, Essence of Calculus |
| Statistics and ML intuition | StatQuest (YouTube) |
| Classical ML course | Andrew Ng: Machine Learning Specialization |
| Classical ML book | *Hands-On Machine Learning* by Aurélien Géron (paid) |
| Practice | Kaggle Learn and Kaggle competitions |
| Deep learning from scratch | Andrej Karpathy: Neural Networks, Zero to Hero |
| Practical deep learning | fast.ai: Practical Deep Learning for Coders |
| Deep learning book | *Dive into Deep Learning* (d2l.ai) |
| Fine-tuning and Transformers | Hugging Face LLM Course |

---

## Interview readiness checklist

- [ ] Explain bias–variance trade-off with an example
- [ ] Explain overfitting and five ways to reduce it
- [ ] Precision vs recall, and when each matters more
- [ ] L1 vs L2 regularization
- [ ] Bagging vs boosting; Random Forest vs XGBoost
- [ ] How a decision tree chooses a split
- [ ] How PCA works
- [ ] How K-Means works and how to choose k
- [ ] How to handle imbalanced data and missing values
- [ ] What data leakage is, with an example
- [ ] Backpropagation in plain words
- [ ] Why ReLU; what vanishing gradients are
- [ ] BatchNorm vs LayerNorm; what dropout does
- [ ] Adam vs SGD
- [ ] CNN vs RNN vs Transformer: when each fits
- [ ] Self-attention step by step
- [ ] BERT vs GPT
- [ ] LoRA in plain words; RAG vs fine-tuning
