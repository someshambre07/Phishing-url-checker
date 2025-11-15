from flask import Flask, render_template, request, jsonify
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
import joblib
import requests
from tld import get_tld
import re
import os
from urllib.parse import urlparse

app = Flask(__name__)

def get_final_url(url):
    try:
        # Follow redirects to get the final URL
        response = requests.head(url, allow_redirects=True, timeout=5)
        return response.url
    except:
        return url

# Features extraction functions
def extract_features(url):
    features = []
    
    # Get final URL if it's a shortened URL
    final_url = get_final_url(url)
    
    # URL length
    features.append(len(final_url))
    
    # Number of dots
    features.append(final_url.count('.'))
    
    # Number of hyphens
    features.append(final_url.count('-'))
    
    # Number of underscores
    features.append(final_url.count('_'))
    
    # Number of slashes
    features.append(final_url.count('/'))
    
    # Number of question marks
    features.append(final_url.count('?'))
    
    # Number of equals
    features.append(final_url.count('='))
    
    # Number of @ symbols
    features.append(final_url.count('@'))
    
    # Number of & symbols
    features.append(final_url.count('&'))
    
    # Number of digits
    features.append(sum(c.isdigit() for c in final_url))
    
    # Check if URL contains IP address
    features.append(1 if re.match(r'^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$', final_url) else 0)
    
    # Check if URL uses HTTPS
    features.append(1 if final_url.startswith('https://') else 0)
    
    # Get domain information
    try:
        domain = get_tld(final_url, as_object=True)
        features.append(len(domain.domain))
        features.append(len(domain.tld))
    except:
        features.append(0)
        features.append(0)
    
    return features, final_url

# Load or train model
def get_model():
    if os.path.exists('phishing_model.joblib'):
        return joblib.load('phishing_model.joblib')
    else:
        # Load dataset (you would need to provide your own dataset)
        # For now, we'll create a simple model with some example data
        X = np.array([
            extract_features('https://www.google.com')[0],
            extract_features('https://www.facebook.com')[0],
            extract_features('https://www.phishing-example.com')[0],
            extract_features('https://www.secure-bank.com')[0],
        ])
        y = np.array([0, 0, 1, 0])  # 0 for legitimate, 1 for phishing
        
        model = RandomForestClassifier(n_estimators=100)
        model.fit(X, y)
        joblib.dump(model, 'phishing_model.joblib')
        return model

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    url = request.form['url']
    features, final_url = extract_features(url)
    model = get_model()
    prediction = model.predict([features])[0]
    probability = model.predict_proba([features])[0][1]
    
    result = {
        'is_phishing': bool(prediction),
        'probability': float(probability),
        'url': url,
        'final_url': final_url if url != final_url else None
    }
    
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True) 