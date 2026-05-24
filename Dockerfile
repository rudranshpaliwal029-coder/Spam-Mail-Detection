# Use official Python slim image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Copy all project files
COPY app.py .
COPY logistic_regression_model.pkl .
COPY tfidf_vectorizer.pkl .
COPY mail_data.csv .
COPY requirements.txt .

# Upgrade pip and install dependencies
# Use 1.4.2 to avoid needing C++ build tools (binary wheel available)
RUN pip install --upgrade pip && \
    pip install streamlit joblib numpy && \
    pip install scikit-learn==1.4.2 --only-binary=:all:

# Expose Streamlit's default port
EXPOSE 8501

# Run the app
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
