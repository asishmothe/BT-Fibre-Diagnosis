# Use Python 3.12 Linux base image
FROM python:3.12-slim

# Configure Python environment
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Set application working directory
WORKDIR /app

# Copy project dependencies
COPY requirements.txt .

# Install Python libraries and production server
RUN pip install --no-cache-dir -r requirements.txt gunicorn

# Copy application files
COPY app.py .
COPY templates/ templates/
COPY static/ static/
COPY models/ models/

# Create a non-root user for security
RUN useradd --create-home appuser

USER appuser

# Expose application port
EXPOSE 5000

# Start the application using Gunicorn
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "app:app"]