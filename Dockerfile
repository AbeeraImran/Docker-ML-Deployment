# 1. Use a Python base image [cite: 18]
FROM python:3.9-slim

# Set the working directory inside the container
WORKDIR /app

# 2. Copy project files into the container [cite: 19]
COPY . /app

# 3. Install dependencies [cite: 20]
RUN pip install --no-cache-dir -r requirements.txt

# 4. Expose API port [cite: 21]
EXPOSE 8000

# 5. Run the application [cite: 22]
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]