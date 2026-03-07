from flask import Flask, render_template, jsonify, request, session
import json
import os
from curriculum_data import CURRICULUM

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'dataedu-quantum-void-2025')

# ─────────────────────────────────────────────────────────────
#  QUIZ DATA
# ─────────────────────────────────────────────────────────────
QUIZZES = {
    "math-stats": {
        "title": "Mathematics & Statistics",
        "questions": [
            {"q": "What does P(A|B) represent?", "options": ["P(A) multiplied by P(B)", "P(A) given B has occurred", "P(A) plus P(B)", "P(A) divided by P(B)"], "correct": 1, "explanation": "P(A|B) is conditional probability — the probability of A given that B has already occurred.", "topic": "Probability", "lesson": "probability"},
            {"q": "For a normal distribution, what % of data falls within 2 standard deviations?", "options": ["68%", "95%", "99.7%", "50%"], "correct": 1, "explanation": "The 68-95-99.7 rule: 68% within 1σ, 95% within 2σ, 99.7% within 3σ.", "topic": "Distributions", "lesson": "distributions"},
            {"q": "Which measure of central tendency is most resistant to outliers?", "options": ["Mean", "Mode", "Median", "Standard Deviation"], "correct": 2, "explanation": "Median only uses the middle value, making it unaffected by extreme outliers.", "topic": "Statistics", "lesson": "descriptive-stats"},
            {"q": "What is the result of [1,2,3] dot [4,5,6]?", "options": ["[4,10,18]", "32", "12", "Cannot be computed"], "correct": 1, "explanation": "Dot product: (1×4)+(2×5)+(3×6) = 4+10+18 = 32 — a scalar value.", "topic": "Linear Algebra", "lesson": "linear-algebra"},
            {"q": "The gradient of a function points in which direction?", "options": ["Toward the minimum", "Away from all minima", "Direction of steepest ascent", "The negative x-axis"], "correct": 2, "explanation": "The gradient ∇f points in the direction of steepest increase. We negate it in gradient descent to minimize.", "topic": "Calculus", "lesson": "calculus"},
            {"q": "What is the formula for variance?", "options": ["Σ(xᵢ - μ) / n", "Σ|xᵢ - μ| / n", "Σ(xᵢ - μ)² / n", "√(Σ(xᵢ - μ)² / n)"], "correct": 2, "explanation": "Variance = average squared deviation from mean. Standard deviation is its square root.", "topic": "Statistics", "lesson": "descriptive-stats"}
        ]
    },
    "ml-fundamentals": {
        "title": "ML Fundamentals",
        "questions": [
            {"q": "Which type of ML uses labeled training data?", "options": ["Unsupervised", "Reinforcement", "Supervised", "Self-supervised"], "correct": 2, "explanation": "Supervised learning requires input-output pairs (labeled data) to learn a mapping function.", "topic": "ML Types", "lesson": "intro-ml"},
            {"q": "In linear regression, R²=0.85 means...", "options": ["85% of predictions are correct", "The model explains 85% of variance", "The slope is 0.85", "15% error rate"], "correct": 1, "explanation": "R² measures the proportion of variance in y explained by the model. R²=0.85 means 85% of variance is explained.", "topic": "Linear Regression", "lesson": "linear-regression"},
            {"q": "The sigmoid function maps inputs to range...", "options": ["[-1, 1]", "[0, ∞)", "[0, 1]", "(-∞, ∞)"], "correct": 2, "explanation": "σ(x) = 1/(1+e⁻ˣ) always outputs values between 0 and 1, making it ideal for probabilities.", "topic": "Logistic Regression", "lesson": "logistic-regression"},
            {"q": "What does Gini impurity measure?", "options": ["Model accuracy", "Probability of misclassifying a random sample", "Average tree depth", "Number of leaf nodes"], "correct": 1, "explanation": "Gini impurity = 1 - Σpᵢ². It's 0 for pure nodes (one class) and 0.5 for perfectly mixed binary nodes.", "topic": "Decision Trees", "lesson": "decision-trees"},
            {"q": "In K-means, the 'elbow method' helps choose...", "options": ["Learning rate", "Number of clusters K", "Max iterations", "Distance metric"], "correct": 1, "explanation": "The elbow in the inertia vs K plot shows where adding more clusters gives diminishing returns.", "topic": "K-Means", "lesson": "kmeans"},
            {"q": "Which is NOT a valid step in the ML workflow?", "options": ["Feature engineering", "Model training", "Memorizing the test set", "Cross-validation"], "correct": 2, "explanation": "Memorizing test data is data leakage — it makes evaluation unreliable and models won't generalize.", "topic": "ML Workflow", "lesson": "intro-ml"}
        ]
    },
    "model-evaluation": {
        "title": "Model Evaluation",
        "questions": [
            {"q": "Why do we need a separate test set?", "options": ["To train the model faster", "To measure true generalization performance", "To increase dataset size", "It's optional — training accuracy is enough"], "correct": 1, "explanation": "The test set simulates unseen real-world data, giving an unbiased estimate of model performance.", "topic": "Train/Test Split", "lesson": "train-test-split"},
            {"q": "False Negatives (FN) are most costly in which scenario?", "options": ["Spam detection", "Cancer screening", "Ad click prediction", "Movie recommendation"], "correct": 1, "explanation": "In cancer screening, missing a positive case (FN) is far more dangerous than a false alarm (FP).", "topic": "Confusion Matrix", "lesson": "confusion-matrix"},
            {"q": "F1 Score is the harmonic mean of...", "options": ["Accuracy and AUC", "Precision and Recall", "Sensitivity and Specificity", "Train and Test accuracy"], "correct": 1, "explanation": "F1 = 2×(Precision×Recall)/(Precision+Recall). Harmonic mean penalizes large differences between the two.", "topic": "Metrics", "lesson": "confusion-matrix"},
            {"q": "5-fold cross-validation trains how many models?", "options": ["1", "4", "5", "10"], "correct": 2, "explanation": "In k-fold CV, you train k=5 models, each on a different 80/20 train/validation split.", "topic": "Cross-Validation", "lesson": "cross-validation"},
            {"q": "AUC=0.5 for an ROC curve indicates...", "options": ["Perfect classifier", "Excellent model", "Random guessing", "Severe overfitting"], "correct": 2, "explanation": "AUC=0.5 corresponds to the diagonal line — a model no better than random. AUC=1.0 is perfect.", "topic": "ROC-AUC", "lesson": "roc-auc"},
            {"q": "High bias + high training error typically indicates...", "options": ["Overfitting", "Underfitting", "Good generalization", "Data leakage"], "correct": 1, "explanation": "High bias = model is too simple to capture patterns → underfits both training and test data.", "topic": "Bias-Variance", "lesson": "bias-variance"}
        ]
    },
    "neural-networks": {
        "title": "Neural Networks",
        "questions": [
            {"q": "What is the output of ReLU(-5)?", "options": ["-5", "5", "0", "-1"], "correct": 2, "explanation": "ReLU(x) = max(0, x). For negative inputs, output is always 0.", "topic": "Activation Functions", "lesson": "activation-functions"},
            {"q": "Backpropagation uses which calculus concept?", "options": ["Integration", "Chain Rule", "L'Hôpital's Rule", "Taylor Series"], "correct": 1, "explanation": "Backpropagation applies the chain rule to efficiently compute gradients through each layer.", "topic": "Backpropagation", "lesson": "backpropagation"},
            {"q": "Dropout during training...", "options": ["Removes neurons permanently", "Randomly zeroes out neurons each batch", "Reduces learning rate", "Normalizes weights"], "correct": 1, "explanation": "Dropout randomly sets a fraction of neuron outputs to 0 each forward pass, forcing redundant learning.", "topic": "Regularization", "lesson": "cnn-intro"},
            {"q": "What does the perceptron model mimic?", "options": ["Computer CPU", "Biological neuron", "Decision tree node", "Random forest"], "correct": 1, "explanation": "The perceptron was inspired by biological neurons: weighted inputs → threshold → fire or not.", "topic": "Perceptron", "lesson": "perceptron"},
            {"q": "Why can't we just stack linear layers?", "options": ["It's too slow", "Multiple linear layers collapse to one linear transformation", "Linear layers can't be differentiated", "They require too much memory"], "correct": 1, "explanation": "Composition of linear functions is still linear. Activation functions add non-linearity, enabling complex pattern learning.", "topic": "Architecture", "lesson": "neural-net-arch"},
            {"q": "Max Pooling in CNNs primarily...", "options": ["Increases feature map size", "Adds non-linearity", "Reduces spatial dimensions", "Normalizes activations"], "correct": 2, "explanation": "Max pooling takes the maximum value in each region, reducing height and width of feature maps.", "topic": "CNNs", "lesson": "cnn-intro"}
        ]
    },
    "deep-learning-ai": {
        "title": "Deep Learning & AI",
        "questions": [
            {"q": "L1 regularization tends to produce...", "options": ["Large weights", "Sparse weights (some exactly zero)", "Uniform weight distribution", "Negative weights only"], "correct": 1, "explanation": "L1 penalty's gradient is constant (±λ), driving small weights to exactly zero — useful for feature selection.", "topic": "Regularization", "lesson": "regularization"},
            {"q": "In transformers, what do Q, K, V stand for?", "options": ["Quantity, Kind, Value", "Query, Key, Value", "Quadratic, Kernel, Vector", "Quality, Knowledge, Vision"], "correct": 1, "explanation": "Query, Key, Value — borrowed from database retrieval. Each token computes these to attend to other tokens.", "topic": "Transformers", "lesson": "transformers"},
            {"q": "BERT is an example of which transformer variant?", "options": ["Decoder-only", "Encoder-only", "Encoder-decoder", "No transformer at all"], "correct": 1, "explanation": "BERT uses only the encoder, making it great for understanding tasks (classification, NER) but not text generation.", "topic": "LLMs", "lesson": "llm-basics"},
            {"q": "Cosine similarity of 1.0 between two vectors means...", "options": ["They are perpendicular", "They point in the same direction", "They are identical in length", "They have no similarity"], "correct": 1, "explanation": "cos(θ)=1 when θ=0°, meaning vectors point in exactly the same direction — maximum similarity.", "topic": "Embeddings", "lesson": "embeddings"},
            {"q": "In Reinforcement Learning, the discount factor γ controls...", "options": ["Learning rate decay", "How much future rewards are valued vs immediate", "Neural network depth", "Exploration probability"], "correct": 1, "explanation": "γ close to 1 = agent values long-term rewards. γ close to 0 = agent is myopic, only values immediate rewards.", "topic": "RL", "lesson": "rl-intro"},
            {"q": "What distinguishes GPT from BERT architecturally?", "options": ["GPT uses RNNs, BERT uses CNNs", "GPT is decoder-only, BERT is encoder-only", "GPT uses attention, BERT doesn't", "GPT is smaller than BERT"], "correct": 1, "explanation": "GPT (decoder-only) is designed for generation — it can only attend to previous tokens. BERT attends bidirectionally.", "topic": "Transformers", "lesson": "transformers"}
        ]
    },
    "python-ml-tools": {
        "title": "Python for ML",
        "questions": [
            {"q": "Which is faster for numerical operations on large arrays?", "options": ["Python lists with for loops", "NumPy vectorized operations", "Pandas apply()", "Python map() function"], "correct": 1, "explanation": "NumPy operations are implemented in C and operate on contiguous memory — 100x+ faster than Python loops.", "topic": "NumPy", "lesson": "numpy"},
            {"q": "In Pandas, df.loc[] vs df.iloc[] — what's the difference?", "options": ["loc is faster", "loc uses labels, iloc uses integer positions", "iloc is only for rows", "No difference"], "correct": 1, "explanation": "loc uses label-based indexing (column names, index labels). iloc uses integer position-based indexing.", "topic": "Pandas", "lesson": "pandas"},
            {"q": "Why use sklearn Pipelines?", "options": ["They make code run faster", "They prevent data leakage and make code reproducible", "They automatically choose algorithms", "Required by sklearn"], "correct": 1, "explanation": "Pipelines ensure preprocessing (e.g., StandardScaler) is fit only on training data, preventing leakage into test data.", "topic": "Pipelines", "lesson": "sklearn-pipeline"},
            {"q": "StandardScaler transforms features to have...", "options": ["Range [0, 1]", "Mean=0, Std=1", "Positive values only", "Integer values"], "correct": 1, "explanation": "StandardScaler: x_scaled = (x - mean) / std. Results in zero mean, unit variance.", "topic": "Preprocessing", "lesson": "sklearn-pipeline"},
            {"q": "joblib.dump() is used to...", "options": ["Load a model", "Delete a model file", "Serialize/save a trained model", "Download model weights"], "correct": 2, "explanation": "joblib.dump(model, 'file.pkl') saves the model object to disk. joblib.load() restores it.", "topic": "Deployment", "lesson": "model-deployment"},
            {"q": "Which chart is best for showing correlation between two continuous variables?", "options": ["Bar chart", "Scatter plot", "Pie chart", "Histogram"], "correct": 1, "explanation": "Scatter plots show the relationship between two continuous variables — perfect for visualizing correlation.", "topic": "Visualization", "lesson": "matplotlib"}
        ]
    }
}

# ─────────────────────────────────────────────────────────────
#  HELPER FUNCTIONS
# ─────────────────────────────────────────────────────────────
def get_category(cat_id):
    return next((c for c in CURRICULUM if c['id'] == cat_id), None)

def get_lesson(cat_id, lesson_id):
    cat = get_category(cat_id)
    if not cat:
        return None, None
    lesson = next((l for l in cat['lessons'] if l['id'] == lesson_id), None)
    return cat, lesson

# ─────────────────────────────────────────────────────────────
#  ROUTES
# ─────────────────────────────────────────────────────────────
@app.route('/')
def index():
    stats = {
        'total_lessons': sum(len(c['lessons']) for c in CURRICULUM),
        'total_categories': len(CURRICULUM),
        'total_quizzes': len(QUIZZES)
    }
    return render_template('index.html', curriculum=CURRICULUM, stats=stats)

@app.route('/category/<cat_id>')
def category(cat_id):
    cat = get_category(cat_id)
    if not cat:
        return "Category not found", 404
    return render_template('category.html', category=cat, curriculum=CURRICULUM)

@app.route('/lesson/<cat_id>/<lesson_id>')
def lesson(cat_id, lesson_id):
    cat, les = get_lesson(cat_id, lesson_id)
    if not cat or not les:
        return "Lesson not found", 404

    # Get next/prev lesson
    lesson_ids = [l['id'] for l in cat['lessons']]
    idx = lesson_ids.index(lesson_id)
    prev_lesson = cat['lessons'][idx - 1] if idx > 0 else None
    next_lesson = cat['lessons'][idx + 1] if idx < len(lesson_ids) - 1 else None

    return render_template('lesson.html',
                           category=cat,
                           lesson=les,
                           prev_lesson=prev_lesson,
                           next_lesson=next_lesson,
                           curriculum=CURRICULUM)

@app.route('/quiz/<cat_id>')
def quiz(cat_id):
    cat = get_category(cat_id)
    if not cat or cat_id not in QUIZZES:
        return "Quiz not found", 404
    quiz_data = QUIZZES[cat_id]
    return render_template('quiz.html',
                           category=cat,
                           quiz=quiz_data,
                           curriculum=CURRICULUM)

@app.route('/api/quiz/submit', methods=['POST'])
def submit_quiz():
    data = request.get_json()
    cat_id = data.get('category')
    answers = data.get('answers', [])

    if cat_id not in QUIZZES:
        return jsonify({'error': 'Quiz not found'}), 404

    quiz = QUIZZES[cat_id]
    questions = quiz['questions']
    score = 0
    results = []
    wrong_lessons = {}

    for i, (q, ans) in enumerate(zip(questions, answers)):
        correct = (ans == q['correct'])
        if correct:
            score += 1
        else:
            lesson_id = q.get('lesson', '')
            if lesson_id not in wrong_lessons:
                wrong_lessons[lesson_id] = {
                    'lesson': lesson_id,
                    'topic': q['topic'],
                    'explanation': q['explanation']
                }
        results.append({
            'correct': correct,
            'correct_index': q['correct'],
            'explanation': q['explanation']
        })

    total = len(questions)
    pct = round((score / total) * 100)

    if pct >= 90:
        level = 'excellent'
        msg = "Exceptional work! You've mastered this topic. Ready for the next challenge?"
        emoji = "🏆"
    elif pct >= 70:
        level = 'good'
        msg = "Solid performance! Review the highlighted topics to achieve mastery."
        emoji = "⭐"
    elif pct >= 50:
        level = 'average'
        msg = "Good effort! Revisit the lessons below and try again — you're making progress."
        emoji = "📈"
    else:
        level = 'needs_work'
        msg = "Keep going! Every expert was once a beginner. Review the fundamentals and come back stronger."
        emoji = "💪"

    suggestions = list(wrong_lessons.values())

    return jsonify({
        'score': score,
        'total': total,
        'percentage': pct,
        'level': level,
        'message': msg,
        'emoji': emoji,
        'results': results,
        'suggestions': suggestions
    })

@app.route('/api/curriculum')
def api_curriculum():
    return jsonify(CURRICULUM)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
