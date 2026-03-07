BATCH1 = [
    {
        'id': 'math-stats',
        'title': 'Mathematics & Statistics',
        'subtitle': 'The Mathematical Foundation',
        'icon': '∑',
        'color': '#9D4EDD',
        'badge_color': 'violet',
        'description': 'Master the math that powers every ML algorithm — probability, statistics, linear algebra, and calculus.',
        'lessons': [
            {
                'id': 'probability',
                'title': 'Probability Fundamentals',
                'duration': '20 min',
                'difficulty': 'Beginner',
                'demo_type': 'probability-sim',
                'overview': 'Probability is the mathematical language of uncertainty. Every ML prediction is fundamentally probabilistic — from a neural network\'s softmax output to a Naive Bayes classifier. Mastering probability is mastering the language AI speaks.',
                'content': [
                    {
                        'type': 'concept',
                        'title': 'What Is Probability?',
                        'text': 'Probability is the mathematical framework for quantifying uncertainty. Every probability is a number between 0 and 1, where 0 means an event is impossible and 1 means it is certain. The fundamental formula is P(E) = (number of favorable outcomes) / (total number of equally likely outcomes). For example, the probability of rolling a 3 on a fair six-sided die is 1/6 ≈ 0.167. Probability does not tell you what WILL happen — it tells you what is LIKELY to happen over many trials. This distinction is crucial: a 90% probability does not guarantee an outcome; it means that in the long run, that outcome occurs about 90% of the time.'
                    },
                    {
                        'type': 'concept',
                        'title': 'Sample Spaces, Events, and Outcomes',
                        'text': 'The sample space Ω is the set of ALL possible outcomes of an experiment. When you flip a coin, Ω = {Heads, Tails}. When you roll a die, Ω = {1, 2, 3, 4, 5, 6}. An event is any subset of the sample space — for example, the event "rolling an even number" is the subset {2, 4, 6}. The complement of an event A, written A\' or Aᶜ, is everything in Ω that is NOT in A. The complement rule states P(A\') = 1 - P(A). If there\'s a 30% chance of rain, there\'s a 70% chance of no rain. These building blocks underpin every probabilistic calculation in machine learning.'
                    },
                    {
                        'type': 'analogy',
                        'title': 'Thinking Like a Forecaster',
                        'text': 'A weather forecaster never says "it will rain tomorrow" — they say "there is a 70% chance of rain." This is probability in practice. They are not admitting ignorance; they are quantifying uncertainty with mathematical precision. Machine learning models think exactly this way. A neural network classifying an image as a cat does not say "this IS a cat" — it outputs a probability like 0.94, meaning it is 94% confident. The model is a forecaster. Learning to think probabilistically is the first step toward thinking like an ML engineer.'
                    },
                    {
                        'type': 'concept',
                        'title': 'The Addition and Multiplication Rules',
                        'text': 'Two fundamental rules govern how probabilities combine. The Addition Rule handles the probability that event A OR event B occurs: P(A ∪ B) = P(A) + P(B) - P(A ∩ B). We subtract the intersection to avoid double-counting outcomes that belong to both events. For mutually exclusive events (A and B cannot both happen), P(A ∩ B) = 0, simplifying to P(A ∪ B) = P(A) + P(B). The Multiplication Rule handles the probability that A AND B both occur. For independent events (where one does not affect the other), P(A ∩ B) = P(A) × P(B). For example, drawing two aces from a standard deck without replacement requires careful application of the non-independent version: P(ace and ace) = (4/52) × (3/51).'
                    },
                    {
                        'type': 'concept',
                        'title': 'Conditional Probability: Context Changes Everything',
                        'text': 'Conditional probability asks: given that we KNOW event B has occurred, what is the probability of event A? The formula is P(A|B) = P(A ∩ B) / P(B). The vertical bar | means "given." Context fundamentally changes probabilities. Consider medical testing: P(disease) might be 0.001 in the general population, but P(disease | positive test) could be much higher — or surprisingly lower than you expect, depending on the test\'s accuracy. This is the core insight behind Bayes\' Theorem. In spam filtering, we want P(spam | email contains "free money") — the probability an email is spam given that it contains those specific words. Conditional probability is everywhere in machine learning.'
                    },
                    {
                        'type': 'formula',
                        'title': 'Bayes\' Theorem',
                        'formula': 'P(A|B) = P(B|A) × P(A) / P(B)',
                        'example': 'Spam filter: P(spam | \'free money\') = P(\'free money\' | spam) × P(spam) / P(\'free money\')\nP(spam)=0.3, P(\'free money\'|spam)=0.8, P(\'free money\')=0.25\nResult: P(spam | \'free money\') = 0.8 × 0.3 / 0.25 = 0.96 (96% likely spam)'
                    },
                    {
                        'type': 'concept',
                        'title': 'The Law of Large Numbers and Why It Matters',
                        'text': 'The Law of Large Numbers states that as the number of trials n approaches infinity, the sample mean converges to the true population mean. Flip a coin 10 times and you might get 7 heads (70%). Flip it 10,000 times and you\'ll get very close to 50%. This is why more training data produces better machine learning models — with enough examples, the model\'s learned statistics converge to the true underlying distributions. It also justifies Monte Carlo methods, which estimate complex probabilities by running thousands or millions of random simulations and averaging the results. The law is the mathematical bedrock of empirical machine learning.'
                    },
                    {
                        'type': 'warning',
                        'title': 'Confusing P(A|B) with P(B|A)',
                        'text': 'The Prosecutor\'s Fallacy is the dangerous mistake of treating P(A|B) as equal to P(B|A). They are NOT the same. P(innocent | evidence) is very different from P(evidence | innocent). Courts and even doctors routinely make this error. In machine learning, P(spam | word) is not the same as P(word | spam). Naive Bayes uses P(word | spam) to compute P(spam | word) via Bayes\' Theorem precisely because they are different quantities. Confusing them leads to catastrophically wrong conclusions.'
                    },
                    {
                        'type': 'real_world',
                        'title': 'Probability Powers Every ML Algorithm',
                        'text': 'Probability is not an optional add-on to machine learning — it is the foundation. Logistic regression directly outputs the probability of a class. Neural network softmax layers convert raw scores into probability distributions that sum to 1. The Naive Bayes classifier is a direct application of Bayes\' Theorem. Bayesian hyperparameter optimization models the loss landscape as a probability distribution. Random forests use bootstrap sampling — randomly sampling with replacement, a fundamentally probabilistic operation. Every time you see a model output, you are seeing probability theory made computational.'
                    },
                    {
                        'type': 'code',
                        'title': 'Probability Simulation in Python',
                        'language': 'python',
                        'code': 'import numpy as np\n\n# Simulate coin flips and demonstrate Law of Large Numbers\nnp.random.seed(42)\n\nfor n_flips in [10, 100, 1000, 10000]:\n    flips = np.random.randint(0, 2, size=n_flips)  # 0=Tails, 1=Heads\n    empirical_prob = flips.mean()\n    print(f"n={n_flips:6d} | Empirical P(Heads)={empirical_prob:.4f} | Error={abs(empirical_prob - 0.5):.4f}")\n\n# Simple Bayes update: spam filter example\nprint("\\n--- Bayes Theorem: Spam Filter ---")\np_spam = 0.30          # Prior: 30% of emails are spam\np_word_given_spam = 0.80   # P("free money" | spam)\np_word = 0.25          # P("free money") overall\n\np_spam_given_word = (p_word_given_spam * p_spam) / p_word\nprint(f"P(spam | \'free money\') = {p_spam_given_word:.4f} ({p_spam_given_word*100:.1f}%)")\n\n# Monte Carlo: estimate P(x^2 + y^2 <= 1) = pi/4\nn = 100000\nx, y = np.random.uniform(-1, 1, n), np.random.uniform(-1, 1, n)\npi_estimate = 4 * np.mean(x**2 + y**2 <= 1)\nprint(f"\\nMonte Carlo π estimate ({n} samples): {pi_estimate:.4f} (true: 3.1416)")'
                    },
                    {
                        'type': 'tip',
                        'text': 'When an exact probability is hard to derive analytically — for example, the probability that a complex system fails — simulate it. Monte Carlo simulation runs the scenario thousands of times and counts outcomes. It is often faster to write a 10-line simulation than to derive a closed-form solution, and for complex ML pipelines, simulation is frequently the only practical approach. The Law of Large Numbers guarantees your estimate converges to the truth.'
                    }
                ],
                'key_concepts': ['Sample space and events', 'Conditional probability P(A|B)', 'Bayes\' Theorem', 'Law of Large Numbers', 'Addition and Multiplication Rules'],
                'references': [
                    {
                        'title': 'Khan Academy — Probability',
                        'url': 'https://www.khanacademy.org/math/statistics-probability/probability-library',
                        'type': 'Course',
                        'description': 'Comprehensive free course covering all probability fundamentals with interactive exercises'
                    },
                    {
                        'title': '3Blue1Brown — Bayes Theorem (visual)',
                        'url': 'https://www.youtube.com/watch?v=HZGCoVF3YvM',
                        'type': 'Video',
                        'description': 'Visually stunning geometric explanation of Bayes\' Theorem that builds deep intuition'
                    },
                    {
                        'title': 'StatQuest — Probability Fundamentals',
                        'url': 'https://www.youtube.com/watch?v=uzkc-qNVoOk',
                        'type': 'Video',
                        'description': 'Clear, friendly introduction to probability concepts for ML practitioners'
                    },
                    {
                        'title': 'Think Bayes — Free Book',
                        'url': 'https://www.greenteapress.com/thinkbayes/thinkbayes.pdf',
                        'type': 'Book',
                        'description': 'Practical introduction to Bayesian statistics using Python, freely available as PDF'
                    },
                    {
                        'title': 'Wikipedia — Probability',
                        'url': 'https://en.wikipedia.org/wiki/Probability',
                        'type': 'Reference',
                        'description': 'Comprehensive reference covering formal definitions, history, and interpretations of probability'
                    }
                ],
                'quiz_ref': 'math-stats'
            },
            {
                'id': 'distributions',
                'title': 'Statistical Distributions',
                'duration': '25 min',
                'difficulty': 'Beginner',
                'demo_type': 'distribution-explorer',
                'overview': 'Distributions describe how data is spread across values. Every ML algorithm makes assumptions about data distributions — violating them silently breaks your model. Understanding distributions is how you diagnose data problems before they become model problems.',
                'content': [
                    {
                        'type': 'concept',
                        'title': 'Why Distributions Matter in ML',
                        'text': 'Every machine learning algorithm is built on assumptions about the data it will see — and most of those assumptions are distributional. Linear regression assumes that the errors (residuals) are normally distributed. Naive Bayes assumes that features follow a Gaussian distribution within each class. Linear Discriminant Analysis assumes each class has a multivariate normal distribution. When these assumptions are violated, models can produce silently wrong predictions — not errors, not warnings, just subtly incorrect outputs that are hard to detect. Understanding the distribution of your data is your first line of defense. Before you tune hyperparameters or engineer features, you need to know what your data actually looks like.'
                    },
                    {
                        'type': 'concept',
                        'title': 'The Normal (Gaussian) Distribution',
                        'text': 'The normal distribution, also called the Gaussian distribution or bell curve, is the most important distribution in statistics. It is completely described by two parameters: the mean μ (which determines the center) and the standard deviation σ (which determines the spread). The distribution is perfectly symmetric around the mean. It appears naturally when measuring heights, test scores, measurement errors, and many biological traits. Its outsized importance comes from the Central Limit Theorem — which guarantees that the normal distribution emerges from almost any data under the right conditions. Nearly every classical statistical test — t-tests, ANOVA, linear regression — is built on the normal distribution.'
                    },
                    {
                        'type': 'analogy',
                        'title': 'The Bell Curve in Everyday Life',
                        'text': 'Imagine measuring the heights of 1,000 students. A handful are very short, a handful are very tall, and the vast majority cluster somewhere around the average. When you draw a histogram of those heights, you see a bell shape: tall in the middle, tapering symmetrically on both sides. That IS the normal distribution. Now consider any measurement that is the result of many small, independent sources of variation — manufacturing tolerances, biological growth, exam scores. The Central Limit Theorem guarantees you will see that same bell shape, regardless of the original distribution of each small factor.'
                    },
                    {
                        'type': 'formula',
                        'title': 'Normal Distribution Properties',
                        'formula': 'f(x) = (1 / σ√2π) × e^(-(x-μ)² / 2σ²)',
                        'example': '68-95-99.7 Rule:\n  68% of data falls within 1σ of the mean (μ ± σ)\n  95% of data falls within 2σ of the mean (μ ± 2σ)\n  99.7% of data falls within 3σ of the mean (μ ± 3σ)\n\nExample: IQ scores have μ=100, σ=15\n  68% of people score between 85 and 115\n  95% of people score between 70 and 130'
                    },
                    {
                        'type': 'concept',
                        'title': 'The Central Limit Theorem: Nature\'s Most Remarkable Fact',
                        'text': 'The Central Limit Theorem (CLT) is arguably the most important result in all of statistics. It states that regardless of the shape of the original population distribution, the distribution of sample means approaches a normal distribution as the sample size n grows large. Even if the underlying data is skewed, bimodal, or uniform, the averages of large samples will be normally distributed. In practice, n ≥ 30 is typically sufficient for the CLT to kick in. This is WHY so many statistical tests and confidence intervals assume normality — they operate on means, not raw data. The CLT is also why aggregated data in ML behaves more predictably than individual data points.'
                    },
                    {
                        'type': 'concept',
                        'title': 'Other Essential Distributions',
                        'text': 'Beyond the normal distribution, several others are critical in machine learning. The Binomial distribution counts the number of successes in n independent binary trials — perfect for modeling classification outcomes. The Poisson distribution models the count of rare events in a fixed time or space interval, such as server requests per second or customer arrivals per hour. The Uniform distribution assigns equal probability to all values in a range — used heavily for random weight initialization in neural networks. The Exponential distribution models the time between events. Each distribution has specific ML applications, and recognizing which distribution fits your data guides both algorithm choice and feature engineering.'
                    },
                    {
                        'type': 'concept',
                        'title': 'Skewness, Kurtosis, and Recognizing Non-Normal Data',
                        'text': 'Not all data is normally distributed, and recognizing non-normality is a critical EDA skill. Skewness measures the asymmetry of a distribution. Positive skew (right-skewed) means the tail extends to the right — common in income distributions, house prices, and website traffic where a few extreme values pull the mean upward. Negative skew (left-skewed) means the tail extends left. Kurtosis measures how heavy the tails are relative to a normal distribution. High kurtosis (leptokurtic) distributions generate extreme outliers more frequently than expected. Understanding these properties directly guides your decisions: whether to apply log transformations, which algorithms to choose, and which statistical tests are valid.'
                    },
                    {
                        'type': 'warning',
                        'title': 'Assuming Normality Without Checking',
                        'text': 'Many algorithms implicitly assume normal distributions, and applying them to non-normal data produces subtly wrong results without raising any errors. Income data, website traffic, click counts, and biological response data are frequently skewed or heavy-tailed. Always plot a histogram and a Q-Q plot (quantile-quantile plot) before modeling. Log-transforming right-skewed data often normalizes it effectively. Never blindly apply normality-based statistical tests like the t-test or ANOVA without first verifying the normality assumption with a test such as Shapiro-Wilk or by visual inspection.'
                    },
                    {
                        'type': 'real_world',
                        'title': 'Distributions in Machine Learning Practice',
                        'text': 'Distribution knowledge is applied constantly in production ML. Feature scaling with StandardScaler assumes roughly normally distributed features — it will not help (and may hurt) if features are highly skewed. Anomaly detection works by flagging data points that fall far into the tails of the learned distribution — understanding what "far" means requires knowing the distribution. Gaussian Mixture Models explicitly model data as a mixture of multiple normal distributions, enabling nuanced clustering. Even your choice of loss function depends on distributional assumptions: MSE loss implicitly assumes normally distributed errors, while MAE is more appropriate for heavy-tailed error distributions.'
                    },
                    {
                        'type': 'code',
                        'title': 'Exploring Distributions in Python',
                        'language': 'python',
                        'code': 'import numpy as np\nfrom scipy import stats\n\nnp.random.seed(42)\n\n# Generate samples from three distributions\nnormal_data = np.random.normal(loc=0, scale=1, size=1000)\nbinomial_data = np.random.binomial(n=10, p=0.5, size=1000)\npoisson_data = np.random.poisson(lam=3, size=1000)\n\nprint("Normal   | mean={:.3f}  std={:.3f}".format(normal_data.mean(), normal_data.std()))\nprint("Binomial | mean={:.3f}  std={:.3f}".format(binomial_data.mean(), binomial_data.std()))\nprint("Poisson  | mean={:.3f}  std={:.3f}".format(poisson_data.mean(), poisson_data.std()))\n\n# Z-score standardization\nz_scores = (normal_data - normal_data.mean()) / normal_data.std()\nprint("\\nZ-score range: [{:.2f}, {:.2f}]".format(z_scores.min(), z_scores.max()))\n\n# CDF: what fraction of normal data is below 1.96?\nprob_below = stats.norm.cdf(1.96, loc=0, scale=1)\nprint(f"P(X < 1.96) for N(0,1): {prob_below:.4f}  (expect ~0.975)")\n\n# Normality test\nstat, p_value = stats.normaltest(normal_data)\nprint(f"\\nNormality test p-value: {p_value:.4f} (>0.05 means likely normal)")'
                    },
                    {
                        'type': 'tip',
                        'text': 'Always visualize your distributions before any modeling. A quick histogram with sns.histplot() or plt.hist() takes 10 seconds and can reveal skewness, multimodality, or outliers that would otherwise silently corrupt your model. Pair it with a Q-Q plot using scipy.stats.probplot() to check normality visually. These two plots should be the first thing you produce for every numeric feature in your dataset.'
                    }
                ],
                'key_concepts': ['Normal (Gaussian) distribution', 'Central Limit Theorem', 'Binomial and Poisson distributions', 'Skewness and kurtosis', 'Z-scores and standardization'],
                'references': [
                    {
                        'title': 'Khan Academy — Statistics & Probability',
                        'url': 'https://www.khanacademy.org/math/statistics-probability',
                        'type': 'Course',
                        'description': 'Full free course covering descriptive statistics, distributions, and inferential methods'
                    },
                    {
                        'title': 'SciPy Stats Documentation',
                        'url': 'https://docs.scipy.org/doc/scipy/reference/stats.html',
                        'type': 'Documentation',
                        'description': 'Official documentation for scipy.stats — the go-to Python library for statistical distributions and tests'
                    },
                    {
                        'title': 'StatQuest — Normal Distribution',
                        'url': 'https://www.youtube.com/watch?v=rzFX5NWojp0',
                        'type': 'Video',
                        'description': 'Clear and entertaining explanation of the normal distribution with visual intuition'
                    },
                    {
                        'title': 'Wikipedia — Central Limit Theorem',
                        'url': 'https://en.wikipedia.org/wiki/Central_limit_theorem',
                        'type': 'Reference',
                        'description': 'Formal statement, proofs, and visualizations of the Central Limit Theorem'
                    },
                    {
                        'title': 'Think Stats — Free Book',
                        'url': 'https://greenteapress.com/thinkstats2/thinkstats2.pdf',
                        'type': 'Book',
                        'description': 'Practical statistics for programmers using Python, freely available as PDF'
                    }
                ],
                'quiz_ref': 'math-stats'
            },
            {
                'id': 'descriptive-stats',
                'title': 'Descriptive Statistics',
                'duration': '20 min',
                'difficulty': 'Beginner',
                'demo_type': 'statistics-viz',
                'overview': 'Before building any model, you must understand your data. Descriptive statistics are your data\'s identity card — they reveal structure, anomalies, and patterns invisible in raw numbers. Every ML project begins here.',
                'content': [
                    {
                        'type': 'concept',
                        'title': 'The Purpose of Descriptive Statistics',
                        'text': 'Descriptive statistics summarize and describe the essential characteristics of a dataset in a compact, interpretable form. Unlike inferential statistics — which draw conclusions about populations from samples — descriptive statistics simply tell you what IS in your data right now. This makes them the essential tool for Exploratory Data Analysis (EDA), the mandatory first step before any machine learning modeling. Descriptive statistics help you understand your data\'s scale and range, detect data quality issues like missing values or impossible entries, identify outliers that could distort your model, and recognize the shape of distributions. Skipping EDA is one of the most common and costly mistakes in applied machine learning.'
                    },
                    {
                        'type': 'concept',
                        'title': 'Measures of Central Tendency',
                        'text': 'Central tendency measures describe where the "center" of a distribution lies, but they do so in fundamentally different ways. The mean is the arithmetic average — sum all values and divide by count. It is mathematically convenient but highly sensitive to outliers: one extreme value can pull it far from the majority of the data. The median is the middle value when data is sorted — exactly 50% of values fall above and 50% below. It is robust to outliers and extreme values, making it more representative for skewed distributions. The mode is the most frequently occurring value, especially useful for categorical data and understanding the most common outcome. Choosing the right measure for your data type and distribution is a fundamental analytical skill.'
                    },
                    {
                        'type': 'analogy',
                        'title': 'Why Median Beats Mean for Income',
                        'text': 'Imagine a room of 9 workers each earning $50,000 per year. The mean salary is $50,000 — a perfect representation of the group. Now a billionaire walks in with a $1,000,000,000 annual income. Suddenly the mean salary of the 10-person room jumps to over $100,000,000 — a number that represents nobody in the room accurately. The median, however, barely moves: it is now $50,000 (the average of the 5th and 6th values when sorted). The median honestly represents the "typical" person. This directly applies to ML: use median imputation when filling missing values in right-skewed features, and use mean imputation for symmetric, normally distributed features.'
                    },
                    {
                        'type': 'formula',
                        'title': 'Variance and Standard Deviation',
                        'formula': 'σ² = (1/n) Σ(xᵢ - μ)²    |    σ = √σ²',
                        'example': 'Data: [2, 4, 4, 4, 5, 5, 7, 9]\nMean μ = (2+4+4+4+5+5+7+9) / 8 = 5.0\nDeviations: [-3, -1, -1, -1, 0, 0, 2, 4]\nSquared deviations: [9, 1, 1, 1, 0, 0, 4, 16]\nVariance σ² = 32/8 = 4.0\nStd Dev σ = √4.0 = 2.0  →  typical point is 2.0 units from center'
                    },
                    {
                        'type': 'concept',
                        'title': 'Spread: Variance, Standard Deviation, and IQR',
                        'text': 'Central tendency alone is insufficient — two datasets can have the same mean but wildly different shapes. Spread measures quantify how dispersed the data is. Variance measures the average squared distance of each data point from the mean. Squaring the differences ensures they are all positive and amplifies large deviations. Standard deviation is simply the square root of variance, which returns the measurement to the original units of the data and makes it interpretable. The Interquartile Range (IQR = Q3 - Q1) captures the spread of the middle 50% of the data and is robust to extreme outliers. Z-scores standardize individual values into units of standard deviations from the mean, enabling comparisons across datasets with different scales.'
                    },
                    {
                        'type': 'concept',
                        'title': 'Quartiles, Percentiles, and the Five-Number Summary',
                        'text': 'Quartiles divide sorted data into four equal parts. Q1 (the 25th percentile) is the value below which 25% of the data falls. Q2 is the median (50th percentile). Q3 (the 75th percentile) is the value below which 75% of the data falls. Box plots are the visual representation of these quartiles, immediately revealing skewness and outliers. The IQR = Q3 - Q1 is the width of the box in a box plot. A standard outlier detection rule flags any value below Q1 - 1.5×IQR or above Q3 + 1.5×IQR as a potential outlier. The five-number summary — minimum, Q1, median, Q3, maximum — provides a compact complete picture of any distribution and is the basis of Tukey\'s box plot.'
                    },
                    {
                        'type': 'concept',
                        'title': 'Skewness, Kurtosis, and Correlation',
                        'text': 'Beyond central tendency and spread, shape statistics capture the geometry of distributions. Skewness measures asymmetry: positive skewness indicates a long right tail (income, house prices, web traffic), while negative skewness indicates a long left tail. Kurtosis measures how heavy the tails are — high kurtosis (leptokurtic) distributions produce extreme outliers more frequently. Correlation measures the linear relationship between two variables. Pearson correlation r ranges from -1 (perfect negative relationship) to +1 (perfect positive relationship), with 0 indicating no linear relationship. Spearman rank correlation is the non-parametric alternative — it measures monotonic relationships and is robust to outliers. Critically: correlation never implies causation, a rule that must govern all feature selection decisions in ML.'
                    },
                    {
                        'type': 'warning',
                        'title': 'Lying with Averages',
                        'text': 'Reporting only the mean without any measure of spread is statistically misleading. Anscombe\'s Quartet demonstrates this perfectly: four completely different datasets with dramatically different visual shapes all share the same mean, variance, correlation, and regression line. If you only report summary statistics, you\'ll miss these differences entirely. In ML, a model with 95% mean accuracy might have only 60% accuracy on a crucial minority class — the average hides the failure. Always report mean alongside standard deviation, and always visualize your data alongside its statistics.'
                    },
                    {
                        'type': 'real_world',
                        'title': 'EDA Before Every ML Project',
                        'text': 'Before training any model, every professional data scientist performs a systematic EDA using descriptive statistics. Check missing values with df.isnull().sum() — missing data patterns can reveal systematic collection failures. Examine feature distributions with histograms to detect skewness and decide on transformations. Find outliers with box plots and the IQR method. Compute pairwise correlations and visualize them as a heatmap to identify redundant features and potential multicollinearity. Check class balance with value_counts() — severe imbalance requires specialized techniques like SMOTE or class weighting. Skipping EDA routinely leads to mysterious model failures that take days to debug, when a 20-minute EDA would have caught the issue immediately.'
                    },
                    {
                        'type': 'code',
                        'title': 'Descriptive Statistics in Python',
                        'language': 'python',
                        'code': 'import numpy as np\nimport pandas as pd\n\nnp.random.seed(42)\ndf = pd.DataFrame({\n    \'age\': np.random.normal(35, 10, 200).clip(18, 80).astype(int),\n    \'income\': np.random.exponential(50000, 200),\n    \'score\': np.random.uniform(0, 100, 200)\n})\n\n# Comprehensive summary\nprint(df.describe().round(2))\n\n# Manual statistics\nprint("\\n--- Income Statistics ---")\nprint(f"Mean:   ${df[\'income\'].mean():>10,.2f}")\nprint(f"Median: ${df[\'income\'].median():>10,.2f}")\nprint(f"Std:    ${df[\'income\'].std():>10,.2f}")\n\n# IQR and outlier detection\nQ1 = df[\'income\'].quantile(0.25)\nQ3 = df[\'income\'].quantile(0.75)\nIQR = Q3 - Q1\noutliers = df[(df[\'income\'] < Q1 - 1.5*IQR) | (df[\'income\'] > Q3 + 1.5*IQR)]\nprint(f"IQR: ${IQR:,.2f}  |  Outliers detected: {len(outliers)}")\n\n# Correlation matrix\nprint("\\nCorrelation Matrix:")\nprint(df.corr().round(3))'
                    },
                    {
                        'type': 'tip',
                        'text': 'Make df.describe() the very first command you run on any new dataset. It gives you count, mean, std, min, quartiles, and max for every numeric column in one call. Follow it with df.isnull().sum() to check missing values and df.dtypes to verify data types. These three commands take 5 seconds and can save you hours of debugging mysterious model behavior caused by data quality issues you didn\'t know existed.'
                    }
                ],
                'key_concepts': ['Mean, median, and mode', 'Variance and standard deviation', 'IQR and outlier detection', 'Pearson and Spearman correlation', 'Exploratory Data Analysis (EDA)'],
                'references': [
                    {
                        'title': 'Pandas — Descriptive Statistics',
                        'url': 'https://pandas.pydata.org/docs/user_guide/basics.html#descriptive-statistics',
                        'type': 'Documentation',
                        'description': 'Official pandas guide to computing descriptive statistics on DataFrames'
                    },
                    {
                        'title': 'Wikipedia — Descriptive Statistics',
                        'url': 'https://en.wikipedia.org/wiki/Descriptive_statistics',
                        'type': 'Reference',
                        'description': 'Comprehensive overview of all descriptive statistical measures and their properties'
                    },
                    {
                        'title': 'StatQuest — Statistics Fundamentals Playlist',
                        'url': 'https://www.youtube.com/playlist?list=PLblh5JKOoLUK0FLuzwntyYI10UQFUhsY9',
                        'type': 'Video',
                        'description': 'Full playlist of clear, approachable statistics videos covering all core concepts'
                    },
                    {
                        'title': 'Wikipedia — Anscombe\'s Quartet',
                        'url': 'https://en.wikipedia.org/wiki/Anscombe%27s_quartet',
                        'type': 'Reference',
                        'description': 'The classic demonstration of why visualizing data matters beyond summary statistics'
                    },
                    {
                        'title': 'Think Stats — Free Book',
                        'url': 'https://greenteapress.com/thinkstats2/thinkstats2.pdf',
                        'type': 'Book',
                        'description': 'Practical statistics for programmers using Python, freely available as PDF'
                    }
                ],
                'quiz_ref': 'math-stats'
            },
            {
                'id': 'linear-algebra',
                'title': 'Linear Algebra Essentials',
                'duration': '30 min',
                'difficulty': 'Intermediate',
                'demo_type': 'linear-algebra-viz',
                'overview': 'Every dataset is a matrix. Every model is a transformation. Linear algebra is the language computers use to process data at scale — from multiplying weight matrices in neural networks to computing principal components in PCA. You cannot understand deep learning without it.',
                'content': [
                    {
                        'type': 'concept',
                        'title': 'Why Linear Algebra is the Language of ML',
                        'text': 'Machine learning operates entirely on arrays of numbers, and linear algebra is the mathematics of arrays. A dataset with 1,000 samples and 20 features is not a spreadsheet — it IS a 1,000×20 matrix. The weights of a neural network layer ARE a matrix. A forward pass through that layer IS a matrix multiplication. GPUs are fast specifically because their architecture is optimized for massively parallel matrix operations — this is why deep learning exploded when researchers started training on GPUs. Every ML algorithm, at its computational core, is linear algebra. Understanding this connection transforms matrix operations from abstract math into concrete, intuitive tools for thinking about data and models.'
                    },
                    {
                        'type': 'concept',
                        'title': 'Scalars, Vectors, and Their Operations',
                        'text': 'The building blocks of linear algebra form a hierarchy. A scalar is a single number — like a learning rate of 0.01, a temperature, or a price. A vector is an ordered list of numbers — a single data point with features [height=175, weight=70, age=25] is a 3-dimensional vector. Vectors support two fundamental operations: addition (add corresponding elements) and scalar multiplication (multiply every element by the scalar). The magnitude or length of a vector uses the L2 norm: √(x₁² + x₂² + ... + xₙ²). Dividing a vector by its own magnitude produces a unit vector — a vector with magnitude 1 that encodes only direction. These operations are the atoms from which all ML computations are built.'
                    },
                    {
                        'type': 'analogy',
                        'title': 'Vectors as Arrows in Space',
                        'text': 'Think of a 2D vector [3, 4] as an arrow starting at the origin and pointing 3 units to the right and 4 units upward. Its length is exactly 5 — computed via the Pythagorean theorem: √(3² + 4²) = √(9 + 16) = 5. Two similar data points, like two images of cats, will have feature vectors pointing in similar directions, even if their magnitudes differ. This geometric intuition is the foundation of cosine similarity — which measures the angle between two vectors regardless of their lengths. In NLP, word embeddings use this idea: similar words have vectors pointing in similar directions, so cosine similarity measures semantic similarity.'
                    },
                    {
                        'type': 'formula',
                        'title': 'Dot Product and Matrix Multiplication',
                        'formula': 'Dot product:  a · b = Σ aᵢbᵢ = |a||b|cos(θ)\nMatrix mult:  (AB)ᵢⱼ = Σₖ Aᵢₖ Bₖⱼ\nShapes:       (m×n) @ (n×p) → (m×p)',
                        'example': 'Dot product: [1,2,3] · [4,5,6] = (1×4)+(2×5)+(3×6) = 4+10+18 = 32\n\nNeural forward pass: output = activation(W @ x + b)\n  W is (n_out × n_in), x is (n_in,) → output is (n_out,)\n\nCosine similarity: sim(a,b) = (a·b) / (|a|×|b|)  →  range [-1, 1]'
                    },
                    {
                        'type': 'concept',
                        'title': 'Matrices: The Workhorse of Deep Learning',
                        'text': 'A matrix is a 2D rectangular grid of numbers with rows and columns. Matrices encode relationships and transformations between spaces. Key operations: The transpose Aᵀ flips rows and columns. Matrix multiplication (not element-wise) composes two transformations — applying B then A is equivalent to multiplying AB. The inverse A⁻¹ (when it exists) undoes the transformation A. The determinant is a scalar that measures how much a matrix scales volume — a zero determinant means the matrix is singular and has no inverse. A critical rule that trips up beginners: matrix multiplication is NOT commutative — AB ≠ BA in general. Every neural network layer is: output = activation(Weight_matrix @ input + bias_vector).'
                    },
                    {
                        'type': 'concept',
                        'title': 'Eigenvalues and Eigenvectors: The Skeleton of a Matrix',
                        'text': 'For a square matrix A, an eigenvector v is a special vector that, when multiplied by A, only changes in scale — it is not rotated or reflected, only stretched or compressed. The equation is Av = λv, where λ (lambda) is the eigenvalue — the scaling factor. Most vectors change direction when multiplied by a matrix; eigenvectors are the ones that do not. This makes them reveal the intrinsic geometry of the transformation. Principal Component Analysis (PCA) finds the eigenvectors of the covariance matrix of your data. These eigenvectors are the principal components — the directions along which the data varies the most. PCA is entirely an eigendecomposition problem, making eigenvectors essential for dimensionality reduction.'
                    },
                    {
                        'type': 'concept',
                        'title': 'Norms and Distance Metrics',
                        'text': 'Norms measure the size or length of vectors, and different norms produce different geometric intuitions. The L1 norm (Manhattan distance) sums the absolute values: Σ|xᵢ|. It measures distance as if you can only move along grid lines — like a taxicab navigating city blocks. The L2 norm (Euclidean distance) is the familiar straight-line distance: √(Σxᵢ²). Cosine similarity measures the angle between two vectors, not their magnitude — useful when you care about direction rather than scale. L1 and L2 norms also appear as regularization penalties in machine learning: L1 regularization (Lasso) promotes sparse weights, while L2 regularization (Ridge) penalizes large weights. The choice of distance metric fundamentally affects clustering algorithms.'
                    },
                    {
                        'type': 'warning',
                        'title': 'Forgetting Shape Alignment in Matrix Multiplication',
                        'text': 'Matrix multiplication A × B requires that the number of columns in A equals the number of rows in B. An (m×n) matrix multiplied by an (n×p) matrix produces an (m×p) result. If the inner dimensions do not match, the operation is undefined and will raise an error. This is the single most common source of bugs in neural network implementation. Always check tensor shapes with .shape immediately before any matrix multiplication. Use print statements liberally during development: print(f"W: {W.shape}, x: {x.shape}"). Use the @ operator for matrix multiplication in Python 3 — it is cleaner and more readable than np.dot(A, B).'
                    },
                    {
                        'type': 'real_world',
                        'title': 'Linear Algebra in Production ML Systems',
                        'text': 'Linear algebra is not background theory — it runs inside every production ML system at massive scale. The self-attention mechanism in transformers that powers ChatGPT, BERT, and every modern language model computes Q × Kᵀ — a critical matrix multiplication at the heart of attention. PCA uses eigendecomposition of the covariance matrix to compress high-dimensional data for visualization and preprocessing. Word embeddings like Word2Vec and GloVe represent words as 300-dimensional vectors in which linear algebra operations encode semantic relationships. Matrix factorization powers recommendation systems at Netflix and Spotify scale. Singular Value Decomposition (SVD) compresses images and enables collaborative filtering.'
                    },
                    {
                        'type': 'code',
                        'title': 'Linear Algebra Operations in NumPy',
                        'language': 'python',
                        'code': 'import numpy as np\n\n# Vectors and dot product\na = np.array([1, 2, 3])\nb = np.array([4, 5, 6])\nprint(f"Dot product a·b = {np.dot(a, b)}")\nprint(f"L2 norm of a = {np.linalg.norm(a):.4f}")\n\n# Matrix creation and multiplication\nA = np.array([[1, 2], [3, 4], [5, 6]])  # shape (3, 2)\nB = np.array([[7, 8, 9], [10, 11, 12]])  # shape (2, 3)\nC = A @ B  # (3,2) @ (2,3) = (3,3)\nprint(f"\\nA{A.shape} @ B{B.shape} = C{C.shape}")\nprint(C)\n\n# Transpose and inverse\nM = np.array([[4, 7], [2, 6]])\nprint(f"\\nM transpose:\\n{M.T}")\nprint(f"M inverse:\\n{np.linalg.inv(M).round(4)}")\nprint(f"Determinant of M: {np.linalg.det(M):.2f}")\n\n# Eigendecomposition (used in PCA)\ncov_matrix = np.cov(np.random.randn(2, 100))\neigenvalues, eigenvectors = np.linalg.eig(cov_matrix)\nprint(f"\\nEigenvalues: {eigenvalues.round(4)}")\nprint(f"Eigenvectors:\\n{eigenvectors.round(4)}")'
                    },
                    {
                        'type': 'tip',
                        'text': 'Use the @ operator for matrix multiplication in Python 3 — it is cleaner, more readable, and less error-prone than np.dot(A, B). Make it a habit to print .shape after every matrix operation during development: a single mismatched dimension can cascade into confusing errors deep in a computation graph. In PyTorch and TensorFlow, use tensor.shape or tensor.size() — checking shapes after every operation will save you hours of debugging.'
                    }
                ],
                'key_concepts': ['Vectors and dot products', 'Matrix multiplication', 'Eigenvalues and eigenvectors', 'L1 and L2 norms', 'PCA and dimensionality reduction'],
                'references': [
                    {
                        'title': '3Blue1Brown — Essence of Linear Algebra',
                        'url': 'https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab',
                        'type': 'Video',
                        'description': 'Visually stunning series that builds geometric intuition for all core linear algebra concepts'
                    },
                    {
                        'title': 'NumPy Linear Algebra Documentation',
                        'url': 'https://numpy.org/doc/stable/reference/routines.linalg.html',
                        'type': 'Documentation',
                        'description': 'Official NumPy reference for all linear algebra functions including eig, svd, inv, and solve'
                    },
                    {
                        'title': 'Khan Academy — Linear Algebra',
                        'url': 'https://www.khanacademy.org/math/linear-algebra',
                        'type': 'Course',
                        'description': 'Comprehensive free course covering vectors, matrices, transformations, and eigenvalues'
                    },
                    {
                        'title': 'Mathematics for Machine Learning — Free Book',
                        'url': 'https://mml-book.github.io/',
                        'type': 'Book',
                        'description': 'Free textbook covering linear algebra, calculus, and probability specifically for ML'
                    },
                    {
                        'title': 'Wikipedia — Matrix Multiplication',
                        'url': 'https://en.wikipedia.org/wiki/Matrix_multiplication',
                        'type': 'Reference',
                        'description': 'Formal definition, properties, and computational complexity of matrix multiplication'
                    }
                ],
                'quiz_ref': 'math-stats'
            },
            {
                'id': 'calculus',
                'title': 'Calculus for Machine Learning',
                'duration': '30 min',
                'difficulty': 'Intermediate',
                'demo_type': 'derivative-viz',
                'overview': 'Gradient descent — the algorithm that trains every neural network — is pure applied calculus. Understanding derivatives transforms gradient descent from a magic black box into an intuitive, debuggable process. You do not need to solve differential equations; you need to understand the derivative\'s core idea.',
                'content': [
                    {
                        'type': 'concept',
                        'title': 'Why Calculus Appears in Machine Learning',
                        'text': 'Training a machine learning model is fundamentally an optimization problem: find the parameter values that minimize a loss function. Calculus is the mathematics of change and optimization. The derivative tells us the slope of the loss function at any point — how steeply the loss is rising or falling as we change a parameter. The gradient generalizes this to functions with thousands or millions of parameters. We move parameters in the OPPOSITE direction of the gradient because we want to minimize loss, not maximize it. Every gradient-based optimizer — SGD, Adam, RMSprop, AdaGrad — is an application of calculus. You do not need to derive gradients by hand; you need to understand what they mean and why they work.'
                    },
                    {
                        'type': 'concept',
                        'title': 'Derivatives: Measuring Instantaneous Change',
                        'text': 'The derivative of a function f at a point x, written f\'(x), measures the instantaneous rate of change — the slope of the function at that exact point. Formally: f\'(x) = lim(h→0) [f(x+h) - f(x)] / h. For f(x) = x², the derivative is f\'(x) = 2x. At x = 3, the slope is 6 — the function is rising steeply. At x = 0, the slope is 0 — we are at the minimum. Key rules: the power rule states d/dx[xⁿ] = nxⁿ⁻¹. The product rule handles products of functions. The chain rule handles compositions. These three rules, combined, can differentiate virtually any function encountered in machine learning.'
                    },
                    {
                        'type': 'analogy',
                        'title': 'Derivatives as Speedometers',
                        'text': 'Your car\'s speedometer shows your instantaneous speed — not your average speed over the entire trip, but your speed at this exact moment. Position is a function f(t) of time, and speed is its derivative f\'(t). If f\'(t) > 0 you are moving forward; if f\'(t) < 0 you are moving backward; if f\'(t) = 0 you have stopped — you are at a local minimum or maximum. In machine learning, the loss is a function L(w) of the model weights, and its derivative L\'(w) tells you whether the loss is rising or falling as you change a weight. The optimizer reads this "speedometer" and adjusts weights to drive the loss toward zero.'
                    },
                    {
                        'type': 'formula',
                        'title': 'Key Derivative Rules',
                        'formula': 'Power rule:   d/dx[xⁿ] = nxⁿ⁻¹\nChain rule:   d/dx[f(g(x))] = f\'(g(x)) · g\'(x)\nGradient:     ∇f = [∂f/∂x₁, ∂f/∂x₂, ..., ∂f/∂xₙ]\nUpdate rule:  w ← w - α · ∇L(w)',
                        'example': 'Sigmoid neuron: f(x) = sigmoid(w·x + b) = 1 / (1 + e^(-wx-b))\nGradient w.r.t. w via chain rule:\n  ∂f/∂w = x · sigmoid(wx+b) · (1 - sigmoid(wx+b))\n\nGradient descent step with learning rate α=0.01:\n  w_new = w_old - 0.01 × ∂Loss/∂w'
                    },
                    {
                        'type': 'concept',
                        'title': 'Partial Derivatives and the Gradient',
                        'text': 'Neural networks have millions of parameters — weights and biases across all layers. The loss function L depends on all of them simultaneously: L(w₁, w₂, ..., wₙ). To optimize, we need to know how much the loss changes when we adjust each parameter individually, holding all others constant. This is a partial derivative: ∂L/∂wᵢ. The gradient ∇L is the vector containing ALL partial derivatives — one for each parameter. It is a vector that points in the direction of steepest ascent of the loss function. Because we want to minimize loss (not maximize it), gradient descent moves in the NEGATIVE gradient direction. The gradient has the same shape as the parameter vector — every weight gets its own gradient value telling it which direction to move.'
                    },
                    {
                        'type': 'concept',
                        'title': 'The Chain Rule: Backpropagation\'s Engine',
                        'text': 'Backpropagation — the algorithm that trains every neural network — is the chain rule of calculus applied recursively. For a composed function f(g(x)), the chain rule states: d/dx[f(g(x))] = f\'(g(x)) × g\'(x). In a neural network with three layers L1 → L2 → L3 → Loss, computing ∂Loss/∂L1 requires multiplying the local gradients at each step: ∂Loss/∂L1 = (∂Loss/∂L3) × (∂L3/∂L2) × (∂L2/∂L1). Each layer multiplies by its local derivative. Information about the loss flows BACKWARD through the network — hence "backpropagation." This is why modern frameworks like PyTorch and TensorFlow only need you to define the forward computation; they automatically apply the chain rule in reverse to compute all gradients.'
                    },
                    {
                        'type': 'concept',
                        'title': 'Gradient Descent: Calculus in Action',
                        'text': 'Gradient descent is the algorithm that uses derivatives to minimize a loss function. The procedure: (1) Initialize weights w randomly. (2) Compute the loss L(w) on a batch of data. (3) Compute the gradient ∇L(w) — which direction does each weight need to move to increase the loss? (4) Update every weight: w = w - α × ∇L(w), where α (alpha) is the learning rate — a small positive number controlling step size. (5) Repeat until loss converges. The learning rate is critical: too large and the updates overshoot the minimum and may diverge; too small and convergence is painfully slow. Modern adaptive optimizers like Adam automatically adjust the effective learning rate per parameter, which is why they are preferred in practice.'
                    },
                    {
                        'type': 'warning',
                        'title': 'Local Minima and Saddle Points',
                        'text': 'A gradient of zero does not necessarily mean you have found the global minimum of the loss function. Local minima are valleys where the gradient is zero but the loss is not globally minimized. Saddle points have zero gradient but are neither minima nor maxima — they curve upward in some directions and downward in others. In practice, high-dimensional neural networks rarely get permanently stuck in local minima — the probability of a true local minimum (bad in ALL dimensions simultaneously) decreases as dimensionality increases. Saddle points are more common concerns. Poor learning rates or bad weight initialization are more frequent sources of training failure than local minima.'
                    },
                    {
                        'type': 'real_world',
                        'title': 'Automatic Differentiation: PyTorch and TensorFlow',
                        'text': 'In production, you never compute gradients by hand. Modern deep learning frameworks implement automatic differentiation (autograd) — a system that tracks every computation in a dynamic computational graph and automatically applies the chain rule to compute exact gradients. When you call loss.backward() in PyTorch, the framework traverses the computational graph in reverse and computes ∂loss/∂w for every parameter with requires_grad=True. This is why you can define arbitrarily complex neural architectures — residual connections, attention mechanisms, recurrent loops — and still train them with gradient descent. The framework handles all the calculus. Your job is to design the architecture; autograd handles differentiation.'
                    },
                    {
                        'type': 'code',
                        'title': 'Gradient Descent from Scratch in Python',
                        'language': 'python',
                        'code': 'import numpy as np\n\n# Numerical derivative approximation\ndef numerical_derivative(f, x, h=1e-5):\n    return (f(x + h) - f(x - h)) / (2 * h)\n\n# Minimize f(x) = (x - 3)^2  -->  true minimum at x=3\nf = lambda x: (x - 3) ** 2\nf_prime = lambda x: 2 * (x - 3)  # analytical gradient\n\nprint("Gradient Descent: minimizing f(x) = (x-3)^2\\n")\nfor lr in [0.1, 0.5, 1.1]:\n    x = 0.0  # starting point\n    for step in range(20):\n        grad = f_prime(x)\n        x = x - lr * grad\n    print(f"Learning rate α={lr:.1f} → final x={x:.4f}, loss={f(x):.6f}", end="")\n    if lr == 0.1:\n        print("  ✓ converged")\n    elif lr == 0.5:\n        print("  ✓ fast converge")\n    else:\n        print("  ✗ diverged!")\n\n# Verify numerical vs analytical derivative\nx_test = 2.0\nnum_grad = numerical_derivative(f, x_test)\nana_grad = f_prime(x_test)\nprint(f"\\nAt x={x_test}: numerical={num_grad:.6f}, analytical={ana_grad:.6f}")'
                    },
                    {
                        'type': 'tip',
                        'text': 'Learn the concepts of derivatives and gradient descent deeply — they are worth the investment. But for any real project, use PyTorch autograd or TensorFlow GradientTape rather than computing gradients manually. The principle: understand the calculus so you can debug intelligently, but use the framework so you can build efficiently. If your model is not learning, check your learning rate first, then your loss function, then your gradient flow.'
                    }
                ],
                'key_concepts': ['Derivatives and slopes', 'Partial derivatives and the gradient', 'Chain rule and backpropagation', 'Gradient descent algorithm', 'Learning rate and convergence'],
                'references': [
                    {
                        'title': '3Blue1Brown — Calculus Series',
                        'url': 'https://www.youtube.com/playlist?list=PLZHQObOWTQDMsr9K-rj53DwVRMYO3t5Yr',
                        'type': 'Video',
                        'description': 'Visually intuitive series that builds deep understanding of derivatives, integrals, and the chain rule'
                    },
                    {
                        'title': 'Khan Academy — Calculus 1',
                        'url': 'https://www.khanacademy.org/math/calculus-1',
                        'type': 'Course',
                        'description': 'Complete free course covering limits, derivatives, and their applications from first principles'
                    },
                    {
                        'title': 'Calculus for Machine Learning (explained.ai)',
                        'url': 'https://explained.ai/calculus/index.html',
                        'type': 'Article',
                        'description': 'Practical calculus tutorial focused specifically on the math needed for ML and neural networks'
                    },
                    {
                        'title': 'Wikipedia — Gradient Descent',
                        'url': 'https://en.wikipedia.org/wiki/Gradient_descent',
                        'type': 'Reference',
                        'description': 'Comprehensive reference covering gradient descent variants, convergence analysis, and applications'
                    },
                    {
                        'title': 'Deep Learning Book — Chapter 4: Numerical Computation',
                        'url': 'https://www.deeplearningbook.org/contents/numerical.html',
                        'type': 'Book',
                        'description': 'Goodfellow et al. chapter on gradient-based optimization, free online from the official site'
                    }
                ],
                'quiz_ref': 'math-stats'
            }
        ]
    }
]
