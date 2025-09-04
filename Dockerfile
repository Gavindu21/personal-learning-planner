# Step 1: Use a stable base image where wkhtmltopdf is available
FROM python:3.9-bullseye

# Step 2: Install wkhtmltopdf directly from the official source
RUN apt-get update && apt-get install -y wkhtmltopdf

# Step 3: Set up the application directory
WORKDIR /app

# Step 4: Install Python dependencies
COPY requirements.txt .
RUN pip install -r requirements.txt

# Step 5: Copy the application code
COPY . .

# Step 6: Expose the port and run the app
EXPOSE 8501
CMD ["streamlit", "run", "app.py"]