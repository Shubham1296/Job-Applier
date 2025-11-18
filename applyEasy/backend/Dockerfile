FROM python:3.11-slim

# Install system deps for Playwright
RUN apt-get update && apt-get install -y curl && rm -rf /var/lib/apt/lists/*

# Install python deps
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Install Playwright and browsers
RUN pip install playwright && playwright install --with-deps chromium

# Copy app
COPY app /app/app

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
