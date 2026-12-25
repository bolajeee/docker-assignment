# 1. Start from the official slim Python 3.13 image
FROM python:3.13-slim
# 2. Work inside /app
WORKDIR /app
# 3. Copy ONLY requirements.txt
COPY requirements.txt .
# 4. Install the requirements
RUN pip install --no-cache-dir -r requirements.txt 
# 5. Copy the rest of the code
COPY . .
# 6. Document that the app listens on port 5000
EXPOSE 5000
# 7. Start the app with python
CMD ["python", "app.py"]
