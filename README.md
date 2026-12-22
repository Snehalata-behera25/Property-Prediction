# EstateIQ - AI-Powered Property Price Prediction

EstateIQ is a machine learning web application that predicts estimated residential property prices using property details.

## Features
- Property price prediction
- Random Forest Regression model
- FastAPI backend
- Interactive web dashboard
- REST API documentation
- Docker containerization

## Input Features
- Area (square feet)
- Number of bedrooms
- Number of bathrooms
- Property age

## Technologies
- Python
- Pandas and NumPy
- Scikit-learn
- FastAPI
- HTML, CSS and JavaScript
- Docker

## Project Structure

- frontend/ - Web application files
- main.py - FastAPI backend
- train_model.py - Model training script
- model.pkl - Saved machine learning model
- requirements.txt - Python dependencies
- Dockerfile - Docker configuration

## Run Locally

Install dependencies:

    pip install -r requirements.txt

Start the application:

    uvicorn main:app --reload

Open http://127.0.0.1:8000

## Run with Docker

Build:

    docker build -t estateiq .

Run:

    docker run -d -p 8000:8000 --name estateiq-container estateiq

Open http://localhost:8000

## API Documentation

Visit http://localhost:8000/docs

## Disclaimer

This educational project uses a small manually created sample dataset. Predictions are illustrative and are not reliable real-world property valuations.

## Future Scope
- Use larger real-world datasets.
- Improve prediction accuracy.
- Add location-based analysis.
- Deploy on AWS.

Developed as a Machine Learning and Cloud Deployment project.
