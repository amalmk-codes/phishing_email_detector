# phishing-email-detector
Phishing Email Detector

Overview

Phishing Email Detector is a machine learning-based web application that classifies emails as either Phishing or Safe. The project uses Python, Flask, and Scikit-learn to analyze email content and predict potential phishing attempts.

This project was developed as part of a Cyber Security Internship to demonstrate the practical application of machine learning in email security.

Features

- Detects phishing emails using a trained machine learning model
- User-friendly web interface
- Real-time prediction
- Flask-based web application
- Deployed online using Render

Live Demo

[https://phishing-email-detector-z4jl.onrender.com](https://phishing-email-detector-1-uqdy.onrender.com)

GitHub Repository

https://github.com/amalmk-codes/phishing_email_detector

Technologies Used

- Python
- Flask
- Scikit-learn
- Pandas
- NumPy
- HTML
- CSS
- Render

Project Structure

phishing_email_detector/

├── app.py

├── phishing_model.pkl

├── templates/

├── static/

├── requirements.txt

├── Procfile

├── render.yaml

└── README.md

Installation

1. Clone the repository

git clone https://github.com/amalmk-codes/phishing_email_detector.git

2. Navigate to the project folder

cd phishing_email_detector

3. Install dependencies

pip install -r requirements.txt

4. Run the application

python app.py

5. Open your browser and visit

http://localhost:5000

How It Works

1. User enters email content.
2. The trained machine learning model processes the text.
3. Features are extracted from the email.
4. The model predicts whether the email is Phishing or Safe.
5. The result is displayed instantly on the web interface.

Future Improvements

- Advanced NLP preprocessing
- URL analysis module
- Confidence score display
- Multi-class threat detection
- Email attachment scanning

Author

AMAL M K

BTech Student

Cyber Security Internship Project

License

This project is created for educational and internship purposes.
