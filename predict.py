import joblib

# Load the saved model and label encoder
model = joblib.load('disease_predictor_model.pkl')
le = joblib.load('label_encoder.pkl')

# Define the list of symptoms (in the same order as the features used during model training)

def predict_disease(user_input):
    # Ensure the input has the correct length matching the number of symptoms
    if len(user_input) != 133:
        raise ValueError(f"Expected input with 133 elements, but got {len(user_input)} elements.")
    
    # Make prediction using the trained model
    disease_prediction = model.predict([user_input])
    
    # Decode the predicted disease
    predicted_disease = le.inverse_transform(disease_prediction)
    
    return predicted_disease[0]

# Example usage: Take binary input from the user
def get_user_input_and_predict():
    print(f"Enter the symptoms as a binary list (e.g., [1, 0, 1, 0] for fever, no cough, fatigue, no headache):")
    user_input = input()  # User enters symptoms as a binary list (e.g., [1, 0, 1, 0])
    
    # Convert input string to a list of integers (binary values)
    user_input_list = [int(x) for x in user_input.strip().split()]
    
    # Get the predicted disease
    predicted_disease = predict_disease(user_input_list)
    
    print(f"Predicted Disease: {predicted_disease}")

# Run the function
if __name__ == "__main__":
    get_user_input_and_predict()
