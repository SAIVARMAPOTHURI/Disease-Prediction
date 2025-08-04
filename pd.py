import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.preprocessing import LabelEncoder

# Load dataset
df = pd.read_csv('training_data.csv')

# Encoding the target variable 'prognosis'
le = LabelEncoder()
df['prognosis'] = le.fit_transform(df['prognosis'])

# Features (symptoms) and target (disease)
X = df.drop(columns=['prognosis', 'Unnamed: 133'], errors='ignore')
y = df['prognosis']

# Split the dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Create a Random Forest Classifier model with parallel processing
model = RandomForestClassifier(n_estimators=20, random_state=42, n_jobs=-1, max_depth=10)

# Train the model
model.fit(X_train, y_train)

# Make predictions
y_pred = model.predict(X_test)

# Calculate accuracy
accuracy = accuracy_score(y_test, y_pred)
print(f'Model Accuracy: {accuracy*100:.2f}')
