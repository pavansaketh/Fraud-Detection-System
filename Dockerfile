# 1. Base image
FROM python:3.10-slim

# 2. Prevent Python from writing .pyc files and buffering stdout
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# 3. Set work directory inside container
WORKDIR /app

# 4. Install system dependencies (optional but good for some packages)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# 5. Copy requirements and install Python dependencies
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# 6. Copy the rest of the project (app.py + model file etc.)
COPY . .

# 7. Expose Streamlit default port
EXPOSE 8501

# 8. Run Streamlit when the container starts
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
