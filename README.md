# Handwritten Digit Classification

An end-to-end Machine Learning project that classifies handwritten digits (0–9) using the **MNIST dataset**. This project explores classical Machine Learning algorithms, NumPy-based implementations, model evaluation, and deployment using Flask.

## Project Overview

The project follows a complete Machine Learning workflow:

- Load and explore the MNIST dataset.
- Preprocess and normalize handwritten digit images.
- Train and compare multiple classical ML algorithms.
- Experiment with algorithm implementations using NumPy.
- Evaluate models using accuracy, precision, recall, F1-score, and confusion matrices.
- Save the trained model and integrate it into a Flask web application.

## Algorithms Implemented

| Algorithm | Implementation |
|---|---|
| K-Nearest Neighbors (KNN) | Scikit-learn |
| Logistic Regression | Scikit-learn |
| Support Vector Machine (SVM) | NumPy and Scikit-learn |
| Random Forest | Scikit-learn |

## Model Performance

The final Random Forest model was trained on 54,000 MNIST training samples and evaluated on the untouched 10,000-image test set.

| Metric | Result |
|---|---:|
| Test Accuracy | **96.96%** |
| Macro F1-score | **0.97** |
| Weighted F1-score | **0.97** |

## Technologies Used

- **Language:** Python
- **Data Processing:** NumPy, Pandas
- **Visualization:** Matplotlib
- **Machine Learning:** Scikit-learn
- **Model Serialization:** Joblib
- **Image Processing:** Pillow
- **Deployment:** Flask

## Project Structure

```text
Digit Classification/
├── app/
│   ├── app.py
│   ├── templates/
│   │   └── index.html
│   └── static/
├── dataset/
├── models/
├── notebooks/
│   └── digit_classification.ipynb
├── src/
├── .gitignore
├── requirements.txt
└── README.md
```

## Running the Project

1. Clone the repository:

   ```bash
   git clone https://github.com/yashSP2604/handwritten-digit-classification.git
   cd handwritten-digit-classification
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   ```

   Windows:

   ```bash
   venv\Scripts\activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Generate the trained model:

Open and run notebooks/digit_classification.ipynb to train the Random Forest model and generate the saved model artifact.

Note: The trained model (random_forest_model.pkl) is not included in this repository. You must generate it before launching the Flask application.

5. Start the Flask application:

   ```bash
   cd app
   python app.py
   ```

6. Open `http://127.0.0.1:5000` in your browser and upload a handwritten digit image.

## Current Status

- [x] MNIST data exploration and preprocessing
- [x] Classical ML model comparison
- [x] NumPy-based algorithm implementation
- [x] Final Random Forest evaluation
- [x] Model serialization
- [x] Basic Flask prediction pipeline
- [ ] Improve image preprocessing for different handwriting styles
- [ ] Enhance web interface and prediction display

## Future Improvements

- Improve digit centering, scaling, and image preprocessing.
- Improve prediction reliability across different handwriting styles.
- Build a more interactive web interface.