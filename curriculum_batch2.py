BATCH2 = [
    {
        "id": "ml-fundamentals",
        "title": "ML Fundamentals",
        "subtitle": "Core Machine Learning Algorithms",
        "icon": "⚡",
        "color": "#00D4AA",
        "badge_color": "teal",
        "description": "From linear regression to clustering — understand the algorithms that form the backbone of modern ML.",
        "lessons": [
            {
                "id": "intro-ml",
                "title": "What is Machine Learning?",
                "duration": "15 min",
                "difficulty": "Beginner",
                "demo_type": "ml-types",
                "overview": "Machine learning gives computers the ability to learn from experience without being explicitly programmed for every scenario. It is the engine behind voice assistants, recommendation systems, fraud detection, and self-driving cars. Understanding what ML is — and is not — is your essential first step.",
                "content": [
                    {
                        "type": "concept",
                        "title": "From Rules to Learning",
                        "text": "Traditional programming works by having a programmer write explicit if-else rules: if the email contains 'buy now' AND 'limited offer', mark it as spam. Machine learning flips this: instead of writing rules, the algorithm learns rules from data. A spam filter built with ML is shown thousands of labeled emails (spam and not spam) and discovers the distinguishing patterns on its own. The shift from hand-coded logic to learned patterns is what makes ML powerful — it can handle complexity and nuance that no human could articulate as rules. But it also makes ML harder to debug, because the learned rules live in numerical weights, not readable code."
                    },
                    {
                        "type": "concept",
                        "title": "Three Families of Machine Learning",
                        "text": "Supervised learning trains on labeled examples — input-output pairs — where the correct answer is known. Classification predicts a discrete category (is this email spam or not spam? is this image a cat or a dog?), while regression predicts a continuous value (what will this house sell for?). Unsupervised learning finds hidden structure in unlabeled data through clustering, dimensionality reduction, or anomaly detection — no correct answers provided. Reinforcement learning trains an agent through trial-and-error interaction with an environment, receiving rewards for good actions and penalties for bad ones. Self-supervised learning, powering models like GPT, predicts one part of the data from another — no human labels needed at scale."
                    },
                    {
                        "type": "analogy",
                        "title": "ML as Teaching by Example",
                        "text": "Think about how you teach a child to recognize cats. You do not hand them a rulebook that says: four legs, pointed ears, whiskers, meows. Instead, you show them hundreds of cat photos and hundreds of non-cat photos, and their brain figures out the defining patterns automatically. Supervised machine learning works exactly this way. It needs labeled examples — inputs paired with correct outputs — and it discovers the patterns we ourselves could never fully articulate. The more examples you provide, the richer the patterns the model can learn."
                    },
                    {
                        "type": "concept",
                        "title": "The Machine Learning Workflow",
                        "text": "Building a real ML system follows a structured process. First, define the problem precisely: what are you predicting, and what metric defines success? Second, collect and clean data — most projects spend 60-80% of time here. Third, perform Exploratory Data Analysis (EDA) to understand distributions, outliers, and relationships before modeling. Fourth, engineer features: transform raw data into informative inputs the model can use. Fifth, select and train a model. Sixth, evaluate on a held-out test set that was never touched during development. Seventh, tune hyperparameters. Eighth, deploy to production. Ninth, monitor for data drift over time. Skipping EDA is the single most common cause of silent, hard-to-diagnose failures."
                    },
                    {
                        "type": "concept",
                        "title": "Features, Labels, and the Training Set",
                        "text": "Every supervised ML problem has two fundamental components. Features (denoted X) are the input variables your model observes: for house price prediction, these might be square footage, neighborhood, number of bedrooms, year built, and distance to schools. Labels (denoted y) are what you are predicting: the house sale price. A single training example is one (X, y) pair — one house with all its features and its known sale price. The training set is the collection of all such pairs used to fit the model. The test set is kept completely separate to evaluate real-world performance. Feature engineering — creating informative features from raw data — often has more impact on model performance than the choice of algorithm. Good data consistently beats a fancier model."
                    },
                    {
                        "type": "concept",
                        "title": "What ML Cannot Do",
                        "text": "Understanding ML limitations is as important as understanding its capabilities. ML can tell you WHAT pattern exists in data, but cannot explain WHY that pattern exists — interpretability remains an open research challenge. ML models cannot reliably generalize when the real-world data distribution shifts significantly from training data without being retrained. Without deliberate design choices, ML systems can encode and amplify historical biases, producing unfair outcomes. Deep learning in particular requires thousands to millions of examples to work well. Perhaps most importantly, domain expertise still matters enormously — a skilled domain expert designing features typically outperforms a naive algorithm on real-world problems. Understanding these limitations prevents deploying broken or harmful systems."
                    },
                    {
                        "type": "formula",
                        "title": "The Learning Objective",
                        "formula": "Model: f(X; θ) ≈ y    Loss: L(θ) = (1/n)Σ loss(f(Xᵢ;θ), yᵢ)    Goal: min_θ L(θ)",
                        "example": "For regression: L = MSE = (1/n)Σ(yᵢ - ŷᵢ)²  |  For classification: L = Cross-Entropy = -Σ yᵢ log(ŷᵢ)"
                    },
                    {
                        "type": "warning",
                        "title": "Mistaking Training Accuracy for Real Performance",
                        "text": "Evaluating a model on its own training data is like giving students the exact exam with the answer key beforehand — of course they score 100%. The model has simply memorized the examples rather than learned generalizable patterns. Real-world performance is measured exclusively on data the model has never seen during training. Always use a held-out test set. Never look at test data during development or hyperparameter tuning, or it becomes part of your training process by proxy."
                    },
                    {
                        "type": "real_world",
                        "title": "ML in Production: Scale and Responsibility",
                        "text": "Netflix recommendation: ML analyzes your viewing history and the behavior of millions of similar users to predict which shows you will enjoy. Credit scoring: ML predicts the probability that a borrower will default on a loan, influencing who gets credit and at what rate. Medical imaging: ML detects tumors in radiology scans with accuracy matching or exceeding experienced radiologists. Each application requires careful consideration of fairness, interpretability, and failure modes. A key insight from practitioners: production ML is roughly 90% data engineering and monitoring, and only 10% model building."
                    },
                    {
                        "type": "code",
                        "title": "Complete Minimal ML Workflow with Iris Dataset",
                        "language": "python",
                        "code": "from sklearn.datasets import load_iris\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.metrics import accuracy_score\nimport pandas as pd\n\n# 1. Load data\niris = load_iris()\nX, y = iris.data, iris.target\n\n# 2. Split into train and test sets (never touch test until final eval)\nX_train, X_test, y_train, y_test = train_test_split(\n    X, y, test_size=0.2, random_state=42\n)\n\n# 3. Train model\nmodel = DecisionTreeClassifier(max_depth=3, random_state=42)\nmodel.fit(X_train, y_train)\n\n# 4. Evaluate on held-out test set\ny_pred = model.predict(X_test)\nprint(f\"Test Accuracy: {accuracy_score(y_test, y_pred):.4f}\")\n\n# 5. Inspect what the model learned\nimportances = pd.Series(model.feature_importances_, index=iris.feature_names)\nprint(\"\\nFeature Importances:\")\nprint(importances.sort_values(ascending=False))"
                    },
                    {
                        "type": "tip",
                        "text": "Always start with the simplest possible model — linear regression for continuous targets, logistic regression for classification — before reaching for complex algorithms. A strong baseline built in minutes reveals how much signal is in your data and sets a performance floor. You may find that 80% of your eventual accuracy comes from data quality and feature engineering, not from switching to a fancier algorithm."
                    }
                ],
                "key_concepts": [
                    "Supervised vs unsupervised vs reinforcement learning",
                    "Features (X) and labels (y)",
                    "Training set vs test set",
                    "Loss function and optimization objective",
                    "The ML workflow: data → features → model → evaluate → deploy",
                    "ML limitations: distribution shift, fairness, interpretability"
                ],
                "references": [
                    {
                        "title": "Andrew Ng Machine Learning Specialization",
                        "url": "https://www.coursera.org/specializations/machine-learning-introduction",
                        "type": "Course",
                        "description": "Comprehensive introduction to ML by Andrew Ng covering supervised, unsupervised, and reinforcement learning."
                    },
                    {
                        "title": "Scikit-learn Getting Started",
                        "url": "https://scikit-learn.org/stable/getting_started.html",
                        "type": "Documentation",
                        "description": "Official scikit-learn quickstart guide covering the estimator API and core ML workflow in Python."
                    },
                    {
                        "title": "fast.ai Practical Deep Learning",
                        "url": "https://course.fast.ai/",
                        "type": "Course",
                        "description": "Top-down practical ML course emphasizing hands-on coding before theoretical formalism."
                    },
                    {
                        "title": "Wikipedia: Machine Learning",
                        "url": "https://en.wikipedia.org/wiki/Machine_learning",
                        "type": "Article",
                        "description": "Broad overview of machine learning history, types, algorithms, and applications."
                    },
                    {
                        "title": "StatQuest ML Basics Playlist",
                        "url": "https://www.youtube.com/playlist?list=PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF",
                        "type": "Video",
                        "description": "Josh Starmer's clearly explained video series covering ML fundamentals with visual intuition."
                    }
                ],
                "quiz_ref": "ml-fundamentals"
            },
            {
                "id": "linear-regression",
                "title": "Linear Regression",
                "duration": "25 min",
                "difficulty": "Beginner",
                "demo_type": "linear-regression",
                "overview": "Linear regression is simultaneously the simplest and most foundational algorithm in machine learning. Understanding it deeply — not just how to call sklearn — means understanding loss functions, optimization, and model evaluation concepts that carry forward to neural networks and beyond.",
                "content": [
                    {
                        "type": "concept",
                        "title": "The Core Idea: Finding the Best Line",
                        "text": "When we observe data that follows a roughly linear relationship — as square footage increases, house price increases proportionally — linear regression finds the line that best explains this relationship. Formally, we seek the line y = β₀ + β₁x that minimizes total prediction error across all training examples. 'Best' has a precise mathematical meaning: we want the line that makes the smallest overall mistakes, not just a line that passes through a few points. Once this line is found, we can predict the output for any input, even values not seen during training. This ability to generalize — to predict on new data — is the defining purpose of any ML model."
                    },
                    {
                        "type": "concept",
                        "title": "Understanding the Parameters",
                        "text": "The model y = β₀ + β₁x has two learnable parameters. β₀ is the intercept — the predicted value of y when x equals zero. For house prices, this represents the baseline cost before considering size. β₁ is the slope — how much y changes for each one-unit increase in x. If β₁ = 200, then each additional square foot adds $200 to the predicted price. Multiple linear regression extends this to many features: y = β₀ + β₁x₁ + β₂x₂ + ... + βₙxₙ. Each βᵢ captures the marginal effect of feature xᵢ while holding all other features constant. This makes coefficients directly interpretable in business terms."
                    },
                    {
                        "type": "analogy",
                        "title": "Regression as Drawing the Best Trend Line",
                        "text": "Imagine plotting 100 data points on graph paper and trying to draw the single most representative straight line through them — not a line that passes through every point, but one that is closest to ALL points simultaneously. Ordinary Least Squares finds this line mathematically by minimizing the total squared vertical distances (called residuals) from each observed point down to the line. The squaring ensures that positive and negative errors do not cancel each other out, and that large errors count much more than small ones."
                    },
                    {
                        "type": "formula",
                        "title": "Ordinary Least Squares Solution",
                        "formula": "β₁ = Σ(xᵢ-x̄)(yᵢ-ȳ) / Σ(xᵢ-x̄)²    β₀ = ȳ - β₁x̄    MSE = (1/n)Σ(yᵢ-ŷᵢ)²    R² = 1 - SS_res/SS_tot",
                        "example": "R²=0.85: model explains 85% of variance in y. Remaining 15% is unexplained noise."
                    },
                    {
                        "type": "concept",
                        "title": "The Loss Function: Mean Squared Error",
                        "text": "Mean Squared Error (MSE) is the average of the squared differences between actual and predicted values: MSE = (1/n)Σ(yᵢ - ŷᵢ)². The squaring serves two important purposes. First, it eliminates the sign: a $10K overestimate and a $10K underestimate both contribute positively to the total error, rather than canceling out. Second, it penalizes large errors disproportionately: a $100K prediction error is 10,000 times worse than a $1K error in the MSE calculation, not just 100 times worse. Minimizing MSE analytically gives the Ordinary Least Squares closed-form solution. Minimizing MSE via gradient descent generalizes this optimization to much more complex models like neural networks."
                    },
                    {
                        "type": "concept",
                        "title": "The R² Score: How Good is the Fit?",
                        "text": "R², the coefficient of determination, measures the fraction of the output variable's total variance that the model successfully explains. An R² of 1.0 means perfect predictions — no variance left unexplained. An R² of 0.0 means the model performs no better than simply predicting the mean of y for every input. An R² of 0.85 means 85% of y's variation is captured by the features x. Negative R² is possible when the model is worse than the mean predictor. Adjusted R² is a variant that penalizes adding features that do not genuinely improve predictions. Important caution: never report R² alone — always examine residual plots, because a high R² can coexist with systematic model failures."
                    },
                    {
                        "type": "concept",
                        "title": "Assumptions and When Linear Regression Fails",
                        "text": "Linear regression rests on four key assumptions. First, the relationship between X and y must be genuinely linear — a curved relationship will be poorly captured. Second, the errors should be approximately normally distributed for valid confidence intervals and p-values. Third, the variance of errors should be roughly constant across all values of x (homoscedasticity) — if errors grow with x, the model is less trustworthy for large inputs. Fourth, features should not be perfectly correlated with each other (no multicollinearity), or coefficient estimates become unstable. Violations of these assumptions lead to biased predictions and misleading uncertainty estimates. Always plot residuals versus fitted values as your first diagnostic check."
                    },
                    {
                        "type": "warning",
                        "title": "Extrapolating Beyond Training Data",
                        "text": "Linear regression produces confident predictions for any input value you provide, even inputs wildly outside the range of training data. A model trained on house prices for homes between 500 and 3,000 square feet will extrapolate without warning to a 50 square foot home and might predict a negative price. The model has no built-in awareness that it is operating outside its reliable range. Always verify that prediction inputs fall within the training distribution, and communicate clearly when predictions are extrapolations rather than interpolations."
                    },
                    {
                        "type": "real_world",
                        "title": "Linear Regression in Industry",
                        "text": "Linear regression remains surprisingly prevalent in production systems. Retail companies use it for sales forecasting, projecting next quarter's revenue from historical trends and seasonal signals. HR departments use salary prediction models to set competitive compensation ranges. Zillow's foundational home valuation model was essentially linear regression on property features and location. In A/B testing at technology companies, linear regression with control variables is the standard method for estimating the causal effect of product changes on business metrics. Its speed and interpretability make it the default first choice across many domains."
                    },
                    {
                        "type": "code",
                        "title": "Linear Regression: Fit, Evaluate, and Diagnose",
                        "language": "python",
                        "code": "import numpy as np\nfrom sklearn.linear_model import LinearRegression\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.metrics import mean_squared_error, r2_score\nimport matplotlib.pyplot as plt\n\n# Generate sample data: house size vs price\nnp.random.seed(42)\nX = np.random.uniform(500, 3000, 100).reshape(-1, 1)\ny = 50000 + 200 * X.ravel() + np.random.normal(0, 20000, 100)\n\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\n\n# Train model\nmodel = LinearRegression()\nmodel.fit(X_train, y_train)\n\n# Evaluate\ny_pred = model.predict(X_test)\nprint(f\"Intercept (β₀): ${model.intercept_:,.0f}\")\nprint(f\"Slope (β₁):     ${model.coef_[0]:.2f} per sq ft\")\nprint(f\"MSE:            ${mean_squared_error(y_test, y_pred):,.0f}\")\nprint(f\"R² Score:       {r2_score(y_test, y_pred):.4f}\")\n\n# Residual plot to check assumptions\nresiduals = y_test - y_pred\nplt.scatter(y_pred, residuals, alpha=0.6)\nplt.axhline(0, color='red', linestyle='--')\nplt.xlabel('Predicted Price')\nplt.ylabel('Residuals')\nplt.title('Residuals vs Fitted (should look random)')\nplt.tight_layout()\nplt.show()"
                    },
                    {
                        "type": "tip",
                        "text": "Always plot your residuals after fitting a linear regression model. If residuals show a curved pattern, your relationship is non-linear and you should add polynomial features or try a different model. If residuals fan out as predictions increase (heteroscedasticity), consider a log transformation of the target variable. Random scatter around zero is the hallmark of a well-specified model."
                    }
                ],
                "key_concepts": [
                    "β₀ (intercept) and β₁ (slope) as learnable parameters",
                    "Ordinary Least Squares (OLS) closed-form solution",
                    "Mean Squared Error (MSE) loss function",
                    "R² coefficient of determination",
                    "Residual analysis for assumption checking",
                    "Extrapolation risk beyond training range"
                ],
                "references": [
                    {
                        "title": "Scikit-learn Linear Models",
                        "url": "https://scikit-learn.org/stable/modules/linear_model.html",
                        "type": "Documentation",
                        "description": "Official scikit-learn documentation covering LinearRegression, Ridge, Lasso, and related models."
                    },
                    {
                        "title": "StatQuest: Linear Regression",
                        "url": "https://www.youtube.com/watch?v=nk2CQITm_eo",
                        "type": "Video",
                        "description": "Josh Starmer explains linear regression with clear visual intuition, from fitting to R² interpretation."
                    },
                    {
                        "title": "Khan Academy: Regression",
                        "url": "https://www.khanacademy.org/math/statistics-probability/describing-relationships-quantitative-data",
                        "type": "Course",
                        "description": "Interactive lessons on scatter plots, correlation, and linear regression from first principles."
                    },
                    {
                        "title": "Wikipedia: Linear Regression",
                        "url": "https://en.wikipedia.org/wiki/Linear_regression",
                        "type": "Article",
                        "description": "Comprehensive reference covering OLS derivation, assumptions, diagnostics, and extensions."
                    },
                    {
                        "title": "An Introduction to Statistical Learning",
                        "url": "https://www.statlearning.com/",
                        "type": "Book",
                        "description": "Free textbook with deep coverage of linear regression including inference, diagnostics, and regularization."
                    }
                ],
                "quiz_ref": "ml-fundamentals"
            },
            {
                "id": "logistic-regression",
                "title": "Logistic Regression",
                "duration": "25 min",
                "difficulty": "Intermediate",
                "demo_type": "logistic-regression",
                "overview": "Despite its misleading name, logistic regression is a classification algorithm — not a regression one. It is the simplest and most interpretable approach to binary classification, and the sigmoid function it uses appears throughout deep learning as an output activation for probability estimation.",
                "content": [
                    {
                        "type": "concept",
                        "title": "The Classification Problem",
                        "text": "Unlike regression, which predicts a continuous number, classification predicts a discrete category: is this email spam or legitimate? Is this transaction fraudulent or normal? Is this tumor malignant or benign? To express our uncertainty, we want the model to output a probability between 0 and 1 — the probability of belonging to the positive class. Applying linear regression directly to classification fails in two ways: the linear model can output values below 0 or above 1, which are not valid probabilities, and it lacks a natural probabilistic interpretation. We need a function that maps any real-valued score into the bounded probability range. That function is the sigmoid."
                    },
                    {
                        "type": "concept",
                        "title": "The Sigmoid Function: Squashing to Probabilities",
                        "text": "The sigmoid function σ(z) = 1 / (1 + e⁻ᶻ) takes any real number z and maps it to the open interval (0, 1). When z is a large positive number — representing strong positive evidence for the class — σ(z) approaches 1, indicating near-certainty of a positive prediction. When z is a large negative number — strong evidence against — σ(z) approaches 0. At z = 0, σ(z) = 0.5, representing maximum uncertainty. In logistic regression, we compute the linear combination z = β₀ + β₁x₁ + ... + βₙxₙ exactly as in linear regression, then apply the sigmoid to squash this score into a calibrated probability estimate."
                    },
                    {
                        "type": "analogy",
                        "title": "Logistic Regression as a Probability Machine",
                        "text": "Imagine a doctor estimating the probability that a patient has a particular disease. They consider multiple pieces of evidence: blood pressure, age, cholesterol level, family history. Each piece of evidence contributes some positive or negative signal. The doctor mentally combines all this evidence into a single impression, then converts that impression into a probability estimate from 0 to 100%. Logistic regression works identically: it learns how much each feature contributes to the final probability score, combines them linearly, and sigmoid converts the total evidence into a well-calibrated probability."
                    },
                    {
                        "type": "formula",
                        "title": "Logistic Regression Model",
                        "formula": "z = β₀ + β₁x₁ + β₂x₂ + ...    P(y=1|x) = σ(z) = 1/(1+e⁻ᶻ)    Log-odds: log[P/(1-P)] = β₀ + β₁x₁ + ...",
                        "example": "β₁=0.5 for age means each year of age multiplies the odds of disease by e^0.5 ≈ 1.65"
                    },
                    {
                        "type": "concept",
                        "title": "The Decision Boundary",
                        "text": "In logistic regression, we predict the positive class when P(y=1|x) ≥ 0.5, which corresponds to z ≥ 0. Setting z = β₀ + β₁x₁ + β₂x₂ = 0 defines the boundary between predictions. In two dimensions this boundary is a straight line; in three dimensions it is a plane; in higher dimensions it is a hyperplane. This linear decision boundary is logistic regression's defining characteristic and greatest limitation simultaneously. For data that is linearly separable, it is elegant and sufficient. For complex, non-linear class boundaries — such as concentric rings or XOR patterns — logistic regression will perform poorly without feature engineering or a more powerful algorithm."
                    },
                    {
                        "type": "concept",
                        "title": "Cross-Entropy Loss: The Right Loss for Classification",
                        "text": "Mean Squared Error is the wrong loss function for classification. It creates a non-convex optimization landscape with many local minima that gradient descent can get stuck in. Cross-entropy loss is correct: -[y·log(ŷ) + (1-y)·log(1-ŷ)]. When the true label y=1 and the model confidently predicts ŷ≈1, the loss is nearly zero — the model is rewarded. When y=1 but the model confidently predicts ŷ≈0, the log term drives the loss toward infinity — the model is strongly penalized for confident wrong predictions. Optimizing cross-entropy for logistic regression is a convex problem, guaranteeing that gradient descent finds the global minimum rather than a local one."
                    },
                    {
                        "type": "concept",
                        "title": "Regularization for Logistic Regression",
                        "text": "Without regularization, logistic regression can overfit by pushing coefficients toward very large values, making the sigmoid function extremely sharp and overconfident. Regularization constrains coefficient magnitudes to improve generalization. L2 regularization (Ridge) adds a penalty proportional to the sum of squared coefficients (Σβᵢ²), smoothly shrinking all coefficients toward zero without eliminating any. L1 regularization (Lasso) penalizes the sum of absolute values (Σ|βᵢ|), and uniquely can drive the coefficients of truly unimportant features exactly to zero, performing automatic feature selection. In sklearn, the parameter C is the inverse of regularization strength — smaller C means stronger regularization."
                    },
                    {
                        "type": "warning",
                        "title": "Class Imbalance Kills Logistic Regression Performance",
                        "text": "If 99% of your data belongs to the negative class — as in fraud detection where fraud is rare — a naive model that always predicts negative achieves 99% accuracy while catching zero actual fraud cases. Logistic regression is vulnerable to this trap. Always check class distribution before training. Common remedies include setting class_weight='balanced' in sklearn, oversampling the minority class with SMOTE, undersampling the majority class, or adjusting the classification threshold below 0.5. Accuracy is the wrong metric here — always use F1 score, precision-recall curves, or AUC-ROC."
                    },
                    {
                        "type": "real_world",
                        "title": "Logistic Regression in Critical Domains",
                        "text": "Credit risk scoring uses logistic regression to estimate the probability that a borrower will default on a loan, directly determining who receives credit and at what interest rate. Clinical decision support systems estimate the probability of disease given a patient's symptoms and test results. Customer retention teams model the probability that a subscriber will cancel in the next 30 days to trigger proactive interventions. In high-stakes domains like medicine and finance, logistic regression's interpretability — each coefficient has a clear, auditable meaning — is often preferred over black-box models regardless of raw accuracy differences."
                    },
                    {
                        "type": "code",
                        "title": "Logistic Regression: Training, Probabilities, and Evaluation",
                        "language": "python",
                        "code": "from sklearn.datasets import make_classification\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score\nimport numpy as np\n\n# Generate binary classification dataset\nX, y = make_classification(\n    n_samples=1000, n_features=10, n_informative=6,\n    n_redundant=2, random_state=42\n)\n\nX_train, X_test, y_train, y_test = train_test_split(\n    X, y, test_size=0.2, random_state=42\n)\n\n# Train with L2 regularization (default)\nmodel = LogisticRegression(C=1.0, max_iter=1000, random_state=42)\nmodel.fit(X_train, y_train)\n\n# Get class probabilities — more useful than binary predictions\ny_proba = model.predict_proba(X_test)[:, 1]  # P(y=1)\ny_pred = model.predict(X_test)\n\nprint(f\"Accuracy:  {accuracy_score(y_test, y_pred):.4f}\")\nprint(f\"Precision: {precision_score(y_test, y_pred):.4f}\")\nprint(f\"Recall:    {recall_score(y_test, y_pred):.4f}\")\nprint(f\"F1 Score:  {f1_score(y_test, y_pred):.4f}\")\nprint(f\"\\nSample probabilities: {y_proba[:5].round(3)}\")"
                    },
                    {
                        "type": "tip",
                        "text": "Use predict_proba instead of predict whenever possible — it gives you raw probabilities rather than hard binary decisions. This lets you set a custom classification threshold based on business requirements. When false negatives are far more costly than false positives (missing a cancer, missing a fraud case), lower the threshold below 0.5 to increase recall at the cost of precision. The threshold is a business decision, not a model parameter."
                    }
                ],
                "key_concepts": [
                    "Sigmoid function mapping scores to probabilities",
                    "Linear decision boundary in feature space",
                    "Cross-entropy loss and convex optimization",
                    "L1 vs L2 regularization and the C parameter",
                    "Class imbalance and alternative evaluation metrics",
                    "predict_proba and custom classification thresholds"
                ],
                "references": [
                    {
                        "title": "Scikit-learn Logistic Regression",
                        "url": "https://scikit-learn.org/stable/modules/linear_model.html#logistic-regression",
                        "type": "Documentation",
                        "description": "Official documentation covering logistic regression formulation, solvers, regularization, and multiclass strategies."
                    },
                    {
                        "title": "StatQuest: Logistic Regression",
                        "url": "https://www.youtube.com/watch?v=yIYKR4sgzI8",
                        "type": "Video",
                        "description": "Josh Starmer explains logistic regression from the sigmoid function through maximum likelihood estimation."
                    },
                    {
                        "title": "Wikipedia: Logistic Regression",
                        "url": "https://en.wikipedia.org/wiki/Logistic_regression",
                        "type": "Article",
                        "description": "Comprehensive reference including derivation, interpretation of coefficients, and extensions to multinomial regression."
                    },
                    {
                        "title": "An Introduction to Statistical Learning — Chapter 4",
                        "url": "https://www.statlearning.com/",
                        "type": "Book",
                        "description": "Chapter 4 covers logistic regression in depth, including multiple logistic regression and multiclass classification."
                    },
                    {
                        "title": "Hands-On Machine Learning (Geron) — GitHub",
                        "url": "https://github.com/ageron/handson-ml3",
                        "type": "Book",
                        "description": "Jupyter notebooks accompanying the O'Reilly book, with practical logistic regression examples and exercises."
                    }
                ],
                "quiz_ref": "ml-fundamentals"
            },
            {
                "id": "decision-trees",
                "title": "Decision Trees",
                "duration": "25 min",
                "difficulty": "Intermediate",
                "demo_type": "decision-tree-viz",
                "overview": "Decision trees learn a hierarchy of if-else rules from data automatically. They are highly interpretable, require no feature scaling, handle mixed data types natively, and form the foundation of the most powerful ensemble algorithms: Random Forests and Gradient Boosting Machines.",
                "content": [
                    {
                        "type": "concept",
                        "title": "How Decision Trees Make Decisions",
                        "text": "A decision tree is a flowchart of learned if-else rules. Each internal node in the tree tests a single feature against a threshold: Is the patient's age greater than 45? Is the transaction amount above $500? Each branch represents one outcome of that test, and each leaf node at the bottom of the tree is a final prediction — a class label or a numerical value. At prediction time, a new example starts at the root node and travels down the tree, following branches based on its own feature values, until it reaches a leaf. The prediction at that leaf is the model's output. This makes decision trees perfectly interpretable: you can trace exactly which conditions led to any prediction."
                    },
                    {
                        "type": "concept",
                        "title": "How Trees Learn: Splitting Criteria",
                        "text": "Training a decision tree means finding, at each node, the single feature and threshold that best splits the data into purer groups. The algorithm evaluates all possible features and all possible thresholds, selecting the combination that produces the greatest purity improvement in the child nodes. Purity is measured by an impurity metric: Gini impurity (sklearn's default for classification) measures the probability of misclassifying a randomly chosen sample if it were labeled according to the node's class distribution. Entropy and Information Gain offer an information-theoretic alternative. For regression trees, variance reduction (mean squared error decrease) serves as the splitting criterion. The tree grows greedily, making the locally optimal split at each step."
                    },
                    {
                        "type": "analogy",
                        "title": "Decision Trees as 20 Questions",
                        "text": "The classic party game '20 Questions' is a perfect mental model for how decision trees work. A skilled player asks the most informative questions first — questions that eliminate the largest number of possibilities regardless of the answer. 'Is it alive?' immediately cuts the solution space roughly in half. A well-built decision tree does exactly this: it greedily selects the feature and threshold that are most discriminative at each step, narrowing the possibilities with maximum efficiency. The algorithm automatically discovers which questions — which features and thresholds — provide the most useful information."
                    },
                    {
                        "type": "formula",
                        "title": "Gini Impurity and Information Gain",
                        "formula": "Gini = 1 - Σ pᵢ²    Entropy = -Σ pᵢ log₂(pᵢ)    Info Gain = H(parent) - Σ(|child|/|parent|)×H(child)",
                        "example": "Pure node (all one class): Gini=0, Entropy=0 | 50/50 split: Gini=0.5, Entropy=1.0 (maximum impurity)"
                    },
                    {
                        "type": "concept",
                        "title": "Controlling Tree Complexity: Depth and Pruning",
                        "text": "Left unconstrained, a decision tree will grow until every leaf contains exactly one training sample — perfectly memorizing the training data but generalizing poorly to new data. This is the definition of overfitting. sklearn provides several hyperparameters to control complexity. max_depth limits the number of levels in the tree, preventing it from learning overly specific patterns. min_samples_split requires a node to have at least this many samples before it can be split. min_samples_leaf ensures each leaf has sufficient data to make a reliable prediction. max_features limits how many features are considered at each split — this is the key mechanism used in Random Forests. Post-pruning (cost-complexity pruning) offers an alternative by growing the full tree first, then removing branches that add little value."
                    },
                    {
                        "type": "concept",
                        "title": "Feature Importance: What the Tree Learned",
                        "text": "After training, decision trees provide a natural measure of feature importance. Each feature receives a score reflecting the total weighted impurity reduction it achieved across all splits in the tree. Features used near the root — where they make the largest, most consequential splits — accumulate higher importance scores. Features that are used rarely or that produce only small impurity reductions receive low scores. This provides a simple, model-intrinsic form of feature selection accessible through sklearn's feature_importances_ attribute. One important caveat: when two features are correlated, the importance is split between them, potentially underrepresenting both."
                    },
                    {
                        "type": "concept",
                        "title": "Decision Trees for Regression",
                        "text": "Decision trees are not limited to classification. Regression trees predict continuous values by assigning each leaf the mean of all training samples that fall into that leaf's region. The splitting criterion becomes variance reduction — the algorithm seeks splits that minimize the mean squared error within each resulting group. The resulting model is a piecewise constant step function: it predicts a single constant value for all inputs that map to the same leaf. An important limitation: regression trees cannot extrapolate beyond the training range. The predictions will always lie within the range of training target values, making them unreliable for inputs that fall outside what the training data covers."
                    },
                    {
                        "type": "warning",
                        "title": "Deep Trees Memorize, Shallow Trees Generalize",
                        "text": "A decision tree with max_depth=20 trained on 1,000 samples will quickly achieve near-perfect training accuracy — it has enough splits to create a unique leaf for nearly every training example. But its test accuracy will be dramatically lower because it has memorized noise rather than learned signal. The gap between training accuracy and test accuracy is your overfit diagnostic: if training accuracy is 0.99 and test accuracy is 0.65, your tree is too deep. Use cross-validation to tune max_depth systematically, typically starting in the range of 3 to 8."
                    },
                    {
                        "type": "real_world",
                        "title": "Decision Trees as Building Blocks",
                        "text": "Decision trees are most impactful as the building blocks of ensemble methods. Random Forest averages predictions from 100 or more trees, each trained on a random bootstrap sample with a random subset of features at each split — dramatically reducing variance while retaining interpretability at the ensemble level. Gradient Boosting (XGBoost, LightGBM, CatBoost) trains trees sequentially, where each new tree corrects the errors of the previous ensemble — achieving state-of-the-art performance on structured tabular data. In healthcare and finance, individual decision trees are used to generate human-readable rules that can be audited and defended to regulators."
                    },
                    {
                        "type": "code",
                        "title": "Decision Trees: Fitting, Overfitting, and Feature Importance",
                        "language": "python",
                        "code": "from sklearn.datasets import load_iris\nfrom sklearn.tree import DecisionTreeClassifier, export_text\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.metrics import accuracy_score\nimport matplotlib.pyplot as plt\nimport numpy as np\n\niris = load_iris()\nX, y = iris.data, iris.target\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\n\n# Show overfitting: deep tree vs shallow tree\nfor depth in [2, 3, 5, None]:\n    model = DecisionTreeClassifier(max_depth=depth, random_state=42)\n    model.fit(X_train, y_train)\n    train_acc = accuracy_score(y_train, model.predict(X_train))\n    test_acc = accuracy_score(y_test, model.predict(X_test))\n    print(f\"max_depth={str(depth):4s} | Train: {train_acc:.3f} | Test: {test_acc:.3f}\")\n\n# Train best model and inspect learned rules\nbest_model = DecisionTreeClassifier(max_depth=3, random_state=42)\nbest_model.fit(X_train, y_train)\nprint(\"\\nLearned Decision Rules:\")\nprint(export_text(best_model, feature_names=iris.feature_names))\n\n# Feature importances\nfor name, imp in zip(iris.feature_names, best_model.feature_importances_):\n    print(f\"  {name}: {imp:.4f}\")"
                    },
                    {
                        "type": "tip",
                        "text": "Start with a max_depth of 3 to 5 when first fitting a decision tree. This range produces models that are shallow enough to visualize and interpret while still capturing meaningful non-linear patterns. Use cross-validated accuracy to determine whether increasing depth actually helps on unseen data. If train accuracy is much higher than cross-validated accuracy, reduce depth. Always visualize the tree structure when depth allows — it reveals exactly what the model has learned."
                    }
                ],
                "key_concepts": [
                    "Recursive binary splitting at each node",
                    "Gini impurity and Information Gain splitting criteria",
                    "max_depth, min_samples_split, and min_samples_leaf for regularization",
                    "Feature importances from impurity reduction",
                    "Overfitting via unconstrained tree depth",
                    "Random Forests and Gradient Boosting as ensemble extensions"
                ],
                "references": [
                    {
                        "title": "Scikit-learn Decision Trees",
                        "url": "https://scikit-learn.org/stable/modules/tree.html",
                        "type": "Documentation",
                        "description": "Official documentation with theory, hyperparameter guidance, visualization, and practical tips for decision trees."
                    },
                    {
                        "title": "StatQuest: Decision Trees",
                        "url": "https://www.youtube.com/watch?v=_L39rN6gz7Y",
                        "type": "Video",
                        "description": "Josh Starmer visually explains how decision trees are built using Gini impurity and information gain."
                    },
                    {
                        "title": "Wikipedia: Decision Tree Learning",
                        "url": "https://en.wikipedia.org/wiki/Decision_tree_learning",
                        "type": "Article",
                        "description": "Comprehensive reference covering splitting criteria, pruning algorithms, and extensions like random forests."
                    },
                    {
                        "title": "An Introduction to Statistical Learning — Chapter 8",
                        "url": "https://www.statlearning.com/",
                        "type": "Book",
                        "description": "Chapter 8 covers tree-based methods including decision trees, bagging, random forests, and boosting."
                    },
                    {
                        "title": "XGBoost: A Scalable Tree Boosting System",
                        "url": "https://arxiv.org/abs/1603.02754",
                        "type": "Article",
                        "description": "The original XGBoost paper describing the gradient boosted decision tree system that dominates tabular ML competitions."
                    }
                ],
                "quiz_ref": "ml-fundamentals"
            },
            {
                "id": "kmeans",
                "title": "K-Means Clustering",
                "duration": "20 min",
                "difficulty": "Intermediate",
                "demo_type": "kmeans-viz",
                "overview": "K-means is the most widely used clustering algorithm, grouping data into K clusters based on similarity. It is unsupervised — no labels needed — making it perfect for discovering hidden structure in customer data, compressing images, or initializing neural network weights.",
                "content": [
                    {
                        "type": "concept",
                        "title": "Clustering: Finding Structure Without Labels",
                        "text": "Unsupervised learning discovers patterns in data without any predefined correct answers or labels. Clustering is the most common unsupervised task: it groups data points so that points within the same group are more similar to each other than to points in other groups. K-means is the canonical clustering algorithm. It assumes each cluster is approximately spherical and equal in size, then partitions data into exactly K groups by minimizing the total distance from each point to the center of its assigned cluster. Applications span customer segmentation, gene expression analysis, document categorization, and image compression."
                    },
                    {
                        "type": "concept",
                        "title": "The K-Means Algorithm Step by Step",
                        "text": "K-means follows a simple iterative procedure. Step 1: Choose K, the desired number of clusters. Step 2: Initialize K centroids, typically by randomly selecting K data points as starting positions. Step 3 (Assignment step): Assign each data point to the nearest centroid using Euclidean distance — each point belongs to exactly one cluster. Step 4 (Update step): Move each centroid to the mean position of all data points currently assigned to it. Step 5: Repeat steps 3 and 4 until centroids stop moving between iterations, indicating convergence. K-means is mathematically guaranteed to converge, but it may converge to a local optimum rather than the globally best solution, depending on the initialization."
                    },
                    {
                        "type": "analogy",
                        "title": "K-Means as Sorting Candies",
                        "text": "Imagine 300 mixed candies of three colors — red, blue, and green — scattered randomly on a table. You cannot see the colors (unsupervised), but you can measure their positions. K-means is like placing three numbered markers on the table, assigning each candy to its nearest marker, then sliding each marker to the geometric center of its assigned candies. You repeat this process until the markers stop moving. The markers naturally migrate to the centers of the three color clusters, discovering the grouping structure without ever knowing the actual colors."
                    },
                    {
                        "type": "formula",
                        "title": "K-Means Objective Function",
                        "formula": "Minimize: J = Σₖ Σᵢ∈Cₖ ||xᵢ - μₖ||²   (Within-Cluster Sum of Squares, WCSS)",
                        "example": "WCSS=0 would mean perfect clustering (each cluster has one point). Lower WCSS = more compact, better-separated clusters."
                    },
                    {
                        "type": "concept",
                        "title": "Choosing K: The Elbow Method",
                        "text": "The number of clusters K is the most consequential hyperparameter in K-means, but unlike supervised learning hyperparameters, there is no ground-truth label to guide selection. The elbow method provides a principled heuristic. Plot the Within-Cluster Sum of Squares (inertia) on the y-axis against the number of clusters K on the x-axis. As K increases, inertia always decreases — adding more clusters always reduces the average distance to cluster centers. The elbow is the point where this improvement slows sharply, visible as a bend in the curve. The K at the elbow represents a good trade-off between compactness and parsimony. Always validate the chosen K against domain knowledge."
                    },
                    {
                        "type": "concept",
                        "title": "Initialization Matters: K-Means++",
                        "text": "Random centroid initialization can lead K-means to converge to poor local optima where clusters are unevenly distributed or overlapping. K-means++ addresses this with a smarter initialization strategy. The first centroid is chosen uniformly at random from the data. Each subsequent centroid is selected with probability proportional to the squared distance from the nearest already-chosen centroid — this naturally spreads the initial centroids across the data space. K-means++ typically converges faster and to better solutions than random initialization. Sklearn uses K-means++ by default (init='k-means++'). Additionally, running K-means multiple times with different initializations (n_init=10) and selecting the best result provides further robustness."
                    },
                    {
                        "type": "concept",
                        "title": "Limitations of K-Means",
                        "text": "K-means has several important limitations to understand before applying it. It assumes clusters are spherical and of approximately equal size — it struggles with elongated, irregular, or highly imbalanced clusters. A single outlier can drag a centroid far from the true cluster center, because the mean is sensitive to extreme values. K must be specified in advance, which requires prior knowledge or exploratory analysis. K-means cannot naturally handle non-convex cluster shapes such as two concentric rings — algorithms like DBSCAN or Gaussian Mixture Models handle these cases. Finally, Euclidean distance becomes less meaningful in high dimensions, a phenomenon known as the curse of dimensionality."
                    },
                    {
                        "type": "warning",
                        "title": "K-Means on Unscaled Features",
                        "text": "K-means relies entirely on Euclidean distance to assign points to clusters. If one feature has a range of 0 to 100,000 (annual income in dollars) while another ranges from 0 to 5 (number of purchases), the income feature will completely dominate the distance calculation and the purchase count feature will contribute almost nothing. Always standardize all features with StandardScaler or MinMaxScaler before applying K-means. Failing to scale is the single most common K-means mistake, and it produces clusters that are driven by whichever feature happens to have the largest numerical range."
                    },
                    {
                        "type": "real_world",
                        "title": "K-Means Applications in Industry",
                        "text": "Customer segmentation groups buyers by purchase frequency, average order value, and category preferences, enabling marketing teams to personalize campaigns for distinct personas. Image compression replaces each pixel color with the nearest of K representative colors chosen by K-means — reducing a 24-bit image to log₂(K) bits per pixel while preserving visual quality. Document clustering groups news articles by topic without requiring labeled training data. Bioinformatics researchers cluster genes with similar expression profiles across experimental conditions. Early recommendation systems at Netflix used K-means to identify distinct viewer taste groups as a starting point for collaborative filtering."
                    },
                    {
                        "type": "code",
                        "title": "K-Means: Elbow Method, Clustering, and Visualization",
                        "language": "python",
                        "code": "import numpy as np\nimport matplotlib.pyplot as plt\nfrom sklearn.cluster import KMeans\nfrom sklearn.preprocessing import StandardScaler\nfrom sklearn.datasets import make_blobs\n\n# Generate synthetic clustered data\nX, y_true = make_blobs(n_samples=300, centers=4, cluster_std=0.8, random_state=42)\n\n# Always scale before K-means\nscaler = StandardScaler()\nX_scaled = scaler.fit_transform(X)\n\n# Elbow method: find optimal K\ninertias = []\nk_range = range(1, 10)\nfor k in k_range:\n    km = KMeans(n_clusters=k, init='k-means++', n_init=10, random_state=42)\n    km.fit(X_scaled)\n    inertias.append(km.inertia_)\n\nplt.figure(figsize=(8, 3))\nplt.plot(k_range, inertias, 'bo-')\nplt.xlabel('Number of Clusters K')\nplt.ylabel('Inertia (WCSS)')\nplt.title('Elbow Method — look for the bend')\nplt.tight_layout()\nplt.show()\n\n# Train with optimal K=4\nfinal_km = KMeans(n_clusters=4, init='k-means++', n_init=10, random_state=42)\nlabels = final_km.fit_predict(X_scaled)\nprint(f\"Cluster sizes: {np.bincount(labels)}\")\nprint(f\"Cluster centers (scaled):\\n{final_km.cluster_centers_.round(3)}\")\nprint(f\"\\nPredict new point [1.5, -0.5]: Cluster {final_km.predict([[1.5, -0.5]])[0]}\")"
                    },
                    {
                        "type": "tip",
                        "text": "Always run K-means multiple times with different random initializations and keep the solution with the lowest inertia. Despite K-means++ reducing the problem, random elements in initialization still mean a single run can get stuck in a suboptimal configuration. Setting n_init=10 (the sklearn default in recent versions) automatically runs ten independent fits and selects the best. For important analyses, increase n_init to 20 or 30 — the computational cost is low and the reliability improvement is significant."
                    }
                ],
                "key_concepts": [
                    "Unsupervised learning and clustering without labels",
                    "K-means assignment and update steps",
                    "Within-Cluster Sum of Squares (WCSS / inertia) objective",
                    "Elbow method for selecting K",
                    "K-means++ initialization for better convergence",
                    "Feature scaling requirement before K-means"
                ],
                "references": [
                    {
                        "title": "Scikit-learn K-Means Clustering",
                        "url": "https://scikit-learn.org/stable/modules/clustering.html#k-means",
                        "type": "Documentation",
                        "description": "Official scikit-learn documentation covering K-means algorithm, initialization, and practical usage guidance."
                    },
                    {
                        "title": "StatQuest: K-Means Clustering",
                        "url": "https://www.youtube.com/watch?v=4b5d3muPQmA",
                        "type": "Video",
                        "description": "Josh Starmer walks through the K-means algorithm step by step with visual animations of centroid updates."
                    },
                    {
                        "title": "Wikipedia: K-Means Clustering",
                        "url": "https://en.wikipedia.org/wiki/K-means_clustering",
                        "type": "Article",
                        "description": "Comprehensive reference covering algorithm variants, convergence proofs, initialization methods, and applications."
                    },
                    {
                        "title": "K-Means++ Original Paper",
                        "url": "https://theory.stanford.edu/~sergei/papers/kMeansPP-soda.pdf",
                        "type": "Article",
                        "description": "The original Arthur and Vassilvitskii paper introducing K-means++ initialization with theoretical guarantees."
                    },
                    {
                        "title": "Scikit-learn Clustering Comparison",
                        "url": "https://scikit-learn.org/stable/modules/clustering.html",
                        "type": "Documentation",
                        "description": "Overview and comparison of all clustering algorithms in scikit-learn including DBSCAN, GMM, and Agglomerative clustering."
                    }
                ],
                "quiz_ref": "ml-fundamentals"
            }
        ]
    }
]
