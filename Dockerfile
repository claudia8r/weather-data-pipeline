# Python image
FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install -r requirements.txt

# Copy all the files
COPY . .

# Execute
CMD ["python", "src/pipeline.py"]