from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from .forms import StudentDataForm
import pandas as pd
import pickle
import os

# 1. Load ML components when the server starts
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_DIR = os.path.join(BASE_DIR, 'predictor', 'ml_models')

with open(os.path.join(MODEL_DIR, 'job_role_model.pkl'), 'rb') as f:
    model = pickle.load(f)
with open(os.path.join(MODEL_DIR, 'scaler.pkl'), 'rb') as f:
    scaler = pickle.load(f)
with open(os.path.join(MODEL_DIR, 'target_encoder.pkl'), 'rb') as f:
    target_encoder = pickle.load(f)
with open(os.path.join(MODEL_DIR, 'feature_encoders.pkl'), 'rb') as f:
    feature_encoders = pickle.load(f)

# 2. Define the view function
def predict_job(request):
    prediction = None
    
    if request.method == 'POST':
        form = StudentDataForm(request.POST)
        if form.is_valid():
            # Get the cleaned data as a dictionary
            input_data = form.cleaned_data
            
            # Convert to DataFrame (must match your exact training column names)
            # NOTE: You must map your form keys to the EXACT column names from your original dataset
            df = pd.DataFrame([input_data])
            df.columns = [  'Acedamic percentage in Operating Systems',
                            'percentage in Algorithms',
                            'Percentage in Programming Concepts',
                            'Percentage in Software Engineering',
                            'Percentage in Computer Networks',
                            'Percentage in Computer Architecture',
                            'Percentage in Mathematics',
                            'Percentage in Communication skills',
                            'Hours working per day',
                            'Logical quotient rating',
                            'hackathons',
                            'olympiads',
                            'coding skills rating',
                            'public speaking points',
                            'can work long time before system?',
                            'self-learning capability?',
                            'Extra-courses did',
                            'certifications',
                            'Interested subjects',
                            'Management or Technical',
                            'hard/smart worker',
                            'worked in teams ever?',
                        ]
            
            # Apply encoders to string columns
            for col in df.select_dtypes(include=['object']).columns:
                if col in feature_encoders:
                    try:
                        df[col] = feature_encoders[col].transform(df[col].astype(str))
                    except ValueError:
                        df[col] = 0 # Handle unexpected/new web inputs safely
            
            # Scale and Predict
            scaled_data = scaler.transform(df)
            pred_encoded = model.predict(scaled_data)
            
            # Decode the result
            prediction = target_encoder.inverse_transform(pred_encoded)[0]
    else:
        form = StudentDataForm()
        
    return render(request, 'index.html', {'form': form, 'prediction': prediction})