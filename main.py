import markdown
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
import pdfkit


load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash", temperature=0.5)

print("The AI Brain is ready.")

print("\nWelcome to the Personalized Learning Planner Agent!")

print("Please provide the following details to generate your custom study plan.")

topic = input("What topic do you want to learn? (e.g., Econ, Animal behavior, Generative AI,...): ")
start_level = input("What is your current skill level? (e.g., Beginner, Intermediate): ")
total_days = input("How many days do you have to learn? (e.g., 5,10,20...): ")
hours_per_day = input("How many hours can you study per day? (e.g., 2, 5, 8...): ")
language = input("In which language do you want the plan? (e.g., English, Sinhala, Tamil, Hindi...): ")

# Confirm the inputs back to the user
print("\n--- Generating a plan with the following details ---")
print(f"Topic: {topic}")
print(f"Level: {start_level}")
print(f"Duration: {total_days} days")
print(f"Daily Commitment: {hours_per_day} hours")
print(f"Language: {language}")
print("--------------------------------------------------\n")



# =======================================================================
# Step 2: Build the detailed prompt to send to the AI (Version 3 - Markdown Output)
# =======================================================================

prompt_template = f"""
You are an expert curriculum designer and a world-class teacher. 
Your task is to create a highly personalized, day-by-day learning plan for a student.

### STUDENT'S GOAL ###
- Topic to Learn: {topic}
- Current Skill Level: {start_level}
- Total Duration: {total_days} days
- Daily Commitment: {hours_per_day} hours per day
- Output Language: {language}

### YOUR INSTRUCTIONS ###
1.  Create a detailed and unique plan for **EVERY SINGLE DAY** for the entire `{total_days}` day period.
2.  **DO NOT** summarize or group days together. You must provide a full plan for each day individually.
3.  The entire plan, including all notes, topics, and key points, MUST be in the specified output language: '{language}'.
4.  The output **MUST** be formatted using **Markdown**. Use proper Markdown syntax for headings, bold text, bullet points, and hyperlinks.

### REQUIRED OUTPUT STRUCTURE FOR EACH DAY (in Markdown) ###
**Day [Day Number]: [Topic of the Day]**

* **Notes:**
    [Detailed notes for the day, written in {language}. Explain the concepts clearly as if to a beginner.]

* **YouTube Links:**
    * [Link Text](https://www.youtube.com/watch?v=VIDEO_ID_1) - [Short description]
    * [Link Text](https://www.youtube.com/watch?v=VIDEO_ID_2) - [Short description]
    (Ensure actual, working YouTube links with descriptive text. e.g., [Introduction to AI](https://www.youtube.com/watch?v=whatisAI))

* **Key Points:**
    * [First key takeaway for the day]
    * [Second key takeaway for the day]
    * [Third key takeaway for the day]

Repeat this exact structure for all `{total_days}` days, from Day 1 to Day `{total_days}`.
"""

# =======================================================================
# Step 3: Invoke the AI and save the final plan
# =======================================================================

print("🤖 Sending your request to the AI model. This might take a moment...")

# This is where we send our complete prompt to the Gemini model.
# The AI will read the prompt and generate the study plan.
response = llm.invoke(prompt_template)

# The actual text content from the AI's response is extracted.
final_plan = response.content

print("✅ Study plan generated successfully!")

# --- Saving the output to a text file ---

# Create a dynamic filename based on the topic.
# e.g., "Generative AI_study_planner.txt"
filename = f"{topic.replace(' ', '_')}_study_planner.txt"

try:
    # Write the final plan to the new text file.
    # encoding="utf-8" is important for languages like Sinhala.
    with open(filename, "w", encoding="utf-8") as f:
        f.write(final_plan)
    
    # Notify the user that the file has been saved.
    print(f"\n--- 💾 Study plan successfully saved to '{filename}' ---")

except Exception as e:
    print(f"\n--- ❌ Error saving file: {e} ---")


# =======================================================================
# Step 4: Generate a beautiful PDF report from the plan (Enhanced Styling)
# =======================================================================
import pdfkit

# --- IMPORTANT: Make sure this path is correct for your wkhtmltopdf installation ---
# Note the 'r' before the string, it's important for Windows paths.
path_to_wkhtmltopdf = r"C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe"
config = pdfkit.configuration(wkhtmltopdf=path_to_wkhtmltopdf)

# Convert the Markdown plan from AI to HTML
# This automatically handles headings, bold text, bullet points, and hyperlinks.
html_body_content = markdown.markdown(final_plan)

# Create the full HTML content for the PDF with custom CSS for beautiful styling
html_content = f"""
<html>
<head>
    <meta charset="UTF-8"> <title>Personalized Learning Plan for {topic}</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; /* Modern, readable font */
            background-color: #eef2f7; /* Light background */
            color: #333;
            line-height: 1.8; /* Increased line height for readability */
            margin: 0;
            padding: 20px;
        }}
        .container {{
            width: 85%;
            max-width: 900px;
            margin: 30px auto;
            background: #ffffff;
            padding: 40px;
            border-radius: 12px; /* Smoother corners */
            box-shadow: 0 6px 20px rgba(0, 0, 0, 0.08); /* Softer shadow */
        }}
        h1 {{
            color: #2c3e50; /* Darker blue for heading */
            text-align: center;
            font-size: 2.5em; /* Larger heading */
            margin-bottom: 25px;
            border-bottom: 2px solid #3498db; /* Blue underline */
            padding-bottom: 10px;
        }}
        h2 {{
            color: #34495e; /* Slightly lighter heading */
            font-size: 1.8em;
            margin-top: 30px;
            margin-bottom: 15px;
        }}
        h3 {{ /* For Day headings generated by Markdown */
            color: #2980b9; /* Distinct blue for day headings */
            font-size: 1.5em;
            margin-top: 25px;
            margin-bottom: 10px;
            border-left: 5px solid #3498db;
            padding-left: 10px;
        }}
        p {{
            margin-bottom: 10px;
        }}
        ul {{
            list-style-type: disc; /* Standard bullets */
            margin-left: 25px;
            margin-bottom: 15px;
        }}
        ul li {{
            margin-bottom: 8px;
        }}
        a {{
            color: #007bff; /* Standard blue for links */
            text-decoration: none; /* No underline by default */
        }}
        a:hover {{
            text-decoration: underline; /* Underline on hover */
        }}
        strong {{
            color: #2c3e50; /* Stronger color for bold text */
        }}
        /* Specific styling for the 'Notes', 'YouTube Links', 'Key Points' sections */
        .section-heading {{
            font-weight: bold;
            color: #5d6d7e; /* Greyish color for section headings */
            margin-top: 15px;
            margin-bottom: 5px;
            font-size: 1.1em;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>Your Personalized Learning Plan for: {topic}</h1>
        {html_body_content} </div>
</body>
</html>
"""

# Create a dynamic filename for the PDF
pdf_filename = f"{topic.replace(' ', '_')}_study_plan.pdf"

try:
    # Generate the PDF from the HTML string
    pdfkit.from_string(html_content, pdf_filename, configuration=config, options={"enable-local-file-access": ""})
    print(f"--- 🎨 Beautiful PDF report saved to '{pdf_filename}' ---")

except Exception as e:
    print(f"--- ❌ Error creating PDF: {e} ---")
    print("--- 💡 Tip: Make sure you have installed 'wkhtmltopdf' and the path in the script is correct. ---")
    print(f"Detailed Error: {e}")