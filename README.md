# Phishing Url Detector

This project is a simple machine learning-based system that identifies whether a given URL is safe or potentially a phishing link. The application uses Flask on the backend and a trained Random Forest model to make predictions based on several URL-level features.

---

## Introduction

Phishing attacks are one of the most common cyber threats. To experiment with detection techniques, I built this lightweight tool that analyses different components of a URL and classifies it as either legitimate or phishing.

The focus of the project is on extracting useful features from URLs, training a model on them, and providing a minimal web interface to test predictions.

---

## Key Features

* Machine learning model for URL classification
* Extraction of multiple URL-based features
* Prediction with confidence score
* Simple, fast, browser-based interface
* Works locally without external dependencies or API calls

---

## Technologies Used

* Python
* Flask
* Scikit-learn
* HTML, CSS, JavaScript

---

## Setup Instructions

Clone the repository:

```bash
git clone <repository-url>
cd phishing-detector
```

Create and activate a virtual environment:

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

Install all required packages:

```bash
pip install -r requirements.txt
```

---

## Running the Project

Start the application:

```bash
python app.py
```

Once the server starts, open the browser and visit:

```
http://localhost:5000
```

Enter a URL and submit it to see whether it is considered phishing or not.

---

## How the Detection Works

The system analyses a given URL by converting it into a set of numeric features. Some examples include:

* Length of the URL
* Presence of an IP address
* Number of special symbols
* Whether HTTPS is used
* Depth and length of the domain/subdomains
* Basic lexical patterns

These features are passed into a Random Forest Classifier, which outputs the final prediction and a confidence score.

---

## Improving the Model

The current version of the model was trained on a small dataset for demonstration. For better performance, the following can be improved:

* Use a larger and more diverse URL dataset
* Add domain reputation or WHOIS data
* Implement more advanced feature engineering
* Experiment with additional ML algorithms

---

## Directory Layout

```
phishing-detector/
│── app.py
│── model.pkl
│── feature_extraction.py
│── requirements.txt
│── templates/
│── static/
└── README.md
```

---
