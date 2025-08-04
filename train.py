import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import GridSearchCV
import joblib
import pickle

# Example of large dataset (for illustration purposes, assuming it's a CSV file)
# In practice, you would load a large dataset like so:
# df = pd.read_csv('large_symptoms_dataset.csv')

# Example data (replace with actual data for a large dataset)


# In practice, load the dataset with a larger scale, here is a small example
df = pd.read_csv('training_data.csv')

# Encoding the target variable 'disease'
le = LabelEncoder()
df['prognosis'] = le.fit_transform(df['prognosis'])

# Features (symptoms) and target (disease)
X = df.drop('prognosis', axis=1)
X=X.drop("Unnamed: 133",axis=1)
y = df['prognosis']

# Split the dataset into training and testing sets

# Create a Random Forest Classifier model with parallel processing
model = RandomForestClassifier(n_estimators=20, random_state=42, n_jobs=-1,max_depth=10)

# Training the model
model.fit(X, y)
with open("disease_predictor_model.pkl", "wb") as file:
    pickle.dump(model, file)
with open("label_encoder.pkl", "wb") as file:
    pickle.dump(le, file)