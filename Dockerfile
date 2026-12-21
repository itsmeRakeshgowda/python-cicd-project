# 1. Base image: lightweight Linux with Python 3.11 pre-installed
FROM python:3.11-slim

# 2. Create and switch to the /app directory inside the container
WORKDIR /app

# 3. Copy only requirements.txt first (for Docker layer caching)
COPY requirements.txt .

# 4. Install Python dependencies during the image build
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy the rest of your app code (app.py, test_app.py, etc.) into /app
COPY . .

# 6. Document the port Flask listens on
EXPOSE 5000

# 7. Command that runs when the container starts
CMD ["python", "app.py"]