# Forest-Cover-Prediction
EcoType is a machine learning classification project that predicts forest cover type using geospatial and cartographic features such as elevation, slope, soil type, and wilderness areas. Multiple ML models were trained, evaluated, and optimized, with the final model deployed using a Streamlit web application for real-time predictions.

Project Workflow (Step-by-Step)

1. Data Collection

Downloaded the Forest Cover Type dataset and loaded it using Pandas.

Explored dataset structure, column descriptions, and target classes.

2. Data Understanding

Performed basic EDA using .shape, .info(), .describe(), and .value_counts().

Checked for duplicates, missing values, and class distribution.

3. Data Cleaning & Transformation

Handled missing values using median, mean, or mode imputation.

Detected and treated outliers with Z-score or IQR method.

Corrected skewness in continuous variables using log transformations.

4. Feature Engineering

Created derived features and transformed existing features to improve model interpretability.

Label encoded categorical variables and saved encoders for consistent inference.

5. Exploratory Data Analysis (EDA)

Conducted univariate and bivariate analysis to understand feature distributions.

Visualized class imbalance and feature relationships with histograms, boxplots, and heatmaps.

Identified important features using baseline model feature importances.

6. Class Imbalance Handling

Applied RandomOverSampler / SMOTE to balance target classes in training data.

7. Feature Selection

Selected important features using Random Forest importance and correlation analysis.

Dropped low-variance and less relevant features to simplify the model.

8. Model Building & Evaluation

Trained multiple classification models: Random Forest, Decision Tree, Logistic Regression, KNN, and XGBoost.

Evaluated models using Accuracy, Confusion Matrix, and Classification Report.

9. Hyperparameter Tuning

Optimized the best-performing model using GridSearchCV / RandomizedSearchCV to improve accuracy and generalization.

10. Model Finalization & Deployment

Saved the final trained model as a .pkl file.

Built a Streamlit app allowing users to input feature values and get real-time forest cover type predictions.
