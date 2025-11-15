# Phishing Url Detector

A machine learning based web application that detects phishing websites by analyzing URL features. The project focuses on identifying malicious URLs using a trained Random Forest Classifier and a simple Flask-based interface.

---

## Overview

This project helps users check whether a given URL is legitimate or phishing by extracting multiple URL-based features and passing them to a trained machine learning model.
The web interface is clean, minimal, and designed for fast real-time predictions.

---

## Features

* URL analysis using machine learning
* Real-time phishing detection
* Confidence score for predictions
* Multiple URL feature extraction
* Simple and user-friendly web interface

---

## Tech Stack

* Python
* Flask
* Scikit-learn
* HTML, CSS, JavaScript

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd phishing-detector
```

Create a virtual environment:

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

Linux/macOS:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Usage

Start the Flask application:

```bash
python app.py
```

Open the following URL in your browser:

```
http://localhost:5000
```

Enter any URL in the input field and click "Check URL" to analyze it.

---

## How It Works

The application extracts several features from the input URL, such as:

* URL length
* Use of HTTPS
* Presence of IP addresses
* Count of special characters
* Subdomain information
* Suspicious patterns
* Domain-related features

These features are then sent to a Random Forest Classifier which predicts whether the URL is legitimate or phishing.
A confidence score is also generated to show how certain the model is.

---

## Model Training

The current model is trained on a small sample dataset.
To improve accuracy, you can:

* Collect a larger dataset of phishing and legitimate URLs
* Add more feature extraction rules
* Tune the classifier hyperparameters
* Retrain the model with cross-validation

---

## Project Structure

```
phishing-detector/
│── app.py
│── model.pkl
│── feature_extraction.py
│── requirements.txt
│── static/
│── templates/
└── README.md
```

---
