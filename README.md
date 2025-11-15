# Phishing Website Detector

A machine learning-based web application that detects phishing websites by analyzing URL features.

## Features

- URL analysis using machine learning
- Real-time phishing detection
- Modern and user-friendly interface
- Confidence score for predictions
- Multiple URL features analysis

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd phishing-detector
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Start the Flask application:
```bash
python app.py
```

2. Open your web browser and navigate to:
```
http://localhost:5000
```

3. Enter a URL in the input field and click "Check URL" to analyze it.

## How It Works

The application uses a Random Forest Classifier to analyze various URL features:
- URL length
- Number of special characters
- Presence of IP addresses
- HTTPS usage
- Domain information
- And more...

The model is trained on a dataset of legitimate and phishing URLs to make predictions.

## Note

The current model is trained on a small sample dataset. For better accuracy, you should:
1. Collect a larger dataset of legitimate and phishing URLs
2. Train the model with more diverse examples
3. Fine-tune the feature extraction process

## License

This project is licensed under the MIT License - see the LICENSE file for details. 