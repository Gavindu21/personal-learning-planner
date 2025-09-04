# Personalized Learning Planner AI

This is an AI-powered application that generates personalized, day-by-day study plans on any topic. The application is built with Python and Streamlit, and is fully containerized using Docker.

## ✨ Features

* Generates custom study plans based on topic, skill level, and duration.
* Provides detailed notes and key takeaways for each day.
* Suggests relevant YouTube videos.
* Exports the final plan as a beautifully styled PDF document.

## 🚀 How to Run with Docker

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/Gavindu21/personal-learning-planner.git](https://github.com/Gavindu21/personal-learning-planner.git)
    cd personal-learning-planner
    ```

2.  **Build the Docker image:**
    ```bash
    docker build -t learning-planner-app .
    ```

3.  **Run the Docker container:**
    (Replace `"YOUR_API_KEY_HERE"` with your actual Google Gemini API key)
    ```bash
    docker run -p 8501:8501 -e GOOGLE_API_KEY="YOUR_API_KEY_HERE" learning-planner-app
    ```

4.  Open your web browser and go to `http://localhost:8501`.

## 🛠️ Technologies Used

* Python
* Streamlit
* LangChain
* Google Gemini API
* Docker