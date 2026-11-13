# Section 05: Feature Engineering

## The idea

A model only sees numbers. Feature engineering is translating the real world into numbers the model can actually use. If you hand a model "income" in dollars next to "age" in years, the dollar column shouts a thousand times louder just because its numbers are bigger. If you hand it "color = red, blue, green" as 1, 2, 3, it thinks green is "more" than red. Most poor models are fed poorly prepared features, not given the wrong algorithm.

## Core concepts

### Cleaning

| Problem | Options | Notes |
|---|---|---|
| **Missing values** | Drop rows, drop column, impute mean/median/mode, impute with a model (KNN, regression), add a "was missing" flag | Median is robust to outliers; dropping rows can bias data if missingness is not random |
| **Outliers** | Remove, cap (winsorize), log transform, use robust models | Check if the outlier is an error or a real rare event (fraud!) |
| **Duplicates** | Deduplicate exact and near duplicates | Duplicates across train/test cause leakage |
| **Inconsistent formats** | Standardize units, dates, casing | DataBrew and Data Wrangler have built-in transforms |

### Scaling numeric features

| Technique | Result | Use when |
|---|---|---|
| **Normalization (min-max)** | Values in [0, 1] | Bounded data, neural networks, distance-based models; sensitive to outliers |
| **Standardization (z-score)** | Mean 0, standard deviation 1 | Most linear models, SVM, PCA, KNN; less distorted by outliers |
| **Log transform** | Compresses large values | Right-skewed data (income, counts, prices) |
| **Binning (discretization)** | Ranges become categories | Non-linear effects (age groups), reducing noise |
| **Quantile / rank transform** | Even spread | Heavy outliers |

**THE trap:** "Features have very different ranges and a distance-based model (KNN, K-Means) or gradient-based model performs poorly." → **scale the features** (standardize or normalize). Tree-based models like XGBoost are largely **insensitive** to scaling.

**THE trap:** Fit the scaler on the **training set only**, then apply the same parameters to validation, test, and production. Fitting on all data is leakage.

### Encoding categorical features

| Technique | How | Use when | Watch for |
|---|---|---|---|
| **One-hot encoding** | One binary column per category | Nominal categories with few values (color) | Explodes with high cardinality |
| **Label / ordinal encoding** | Integer per category | Ordered categories (small < medium < large), or tree models | Implies order to linear models |
| **Binary encoding** | Category ID in binary across a few columns | Medium-high cardinality | Less interpretable |
| **Target encoding** | Replace category with mean target | High cardinality (ZIP code) | Leakage risk; use cross-fold encoding |
| **Hashing** | Hash into fixed buckets | Very high cardinality, streaming | Collisions |
| **Embeddings** | Learned dense vectors | Very high cardinality, text, items | Needs a model to learn them |

### Text features

- **Tokenization**: split text into words or subword tokens.
- **Stop-word removal, lowercasing, stemming/lemmatization**: classic cleanup for bag-of-words models.
- **Bag of words / TF-IDF**: word counts weighted by rarity.
- **N-grams**: word pairs/triples ("not good").
- **Embeddings**: dense vectors from BlazingText (Word2Vec mode) or an FM embedding model (see [guide 09](09-Embeddings-RAG-Data.md)).

### Other common transforms

- **Feature splitting**: break "2026-11-12 14:03" into day of week, hour, month; split "City, State".
- **Cyclical encoding**: hour of day as sine/cosine so 23:00 is near 00:00.
- **Feature crosses / interactions**: combine features (latitude × longitude bucket).
- **Dimensionality reduction**: PCA to compress correlated features.
- **Feature selection**: drop low-importance or highly correlated features to reduce overfitting and cost.

## Question patterns

> *"Income is highly right-skewed and hurts a linear model"* → **log transform**
> *"Product category has 50,000 unique values"* → avoid one-hot; use **target, hash, or embedding** encoding
> *"Shirt sizes S, M, L, XL"* → **ordinal encoding**
> *"Neighborhood is a nominal feature with 8 values for a linear model"* → **one-hot encoding**
> *"Model treats 11 PM and midnight as far apart"* → **cyclical (sine/cosine) encoding**
> *"5% of ages are missing, distribution is skewed"* → **median imputation** (optionally plus a missing-indicator)
> *"Great validation score, poor production score; scaler was fit before the split"* → **leakage**; fit on training data only

## Pocket card

| Keyword | Answer |
|---|---|
| Different ranges, distance model | Standardize / normalize |
| Bounded 0–1 needed | Min-max normalization |
| Right-skewed values | Log transform |
| Age groups / reduce noise | Binning |
| Nominal, few categories | One-hot |
| Ordered categories | Ordinal / label encoding |
| Very high cardinality | Target / hashing / embeddings |
| Skewed numeric missing values | Median imputation |
| Time of day, day of week | Cyclical sine/cosine |
| Too many correlated features | PCA / feature selection |
| Trees and scaling | Scaling rarely matters |

## Self-check

1. Why is one-hot encoding a poor choice for ZIP codes?
2. Which models care about feature scaling, and which mostly do not?
3. Where in the pipeline must you fit a scaler, and why?

Reviewed: 2026-11-12. Sources: [Data Wrangler transforms](https://docs.aws.amazon.com/sagemaker/latest/dg/canvas-transform.html), [DataBrew recipe actions](https://docs.aws.amazon.com/databrew/latest/dg/recipe-actions-reference.html).
