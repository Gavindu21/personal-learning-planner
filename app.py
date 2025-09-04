import streamlit as st
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
import pdfkit
import markdown
import base64

# --- 1. Basic Setup & AI Connection ---
# Load environment variables (like the GOOGLE_API_KEY)
load_dotenv()

# Configure the Gemini AI model
llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash", temperature=0.5)

# Configure pdfkit to point to your wkhtmltopdf installation
# IMPORTANT: Make sure this path is correct for your system!
config = None  # Initialize config to None
try:
    # Try common paths for wkhtmltopdf
    import platform
    system = platform.system()
    
    if system == "Windows":
        possible_paths = [
            r"C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe",
            r"C:\Program Files (x86)\wkhtmltopdf\bin\wkhtmltopdf.exe"
        ]
    elif system == "Linux":
        possible_paths = [
            "/usr/bin/wkhtmltopdf",
            "/usr/local/bin/wkhtmltopdf"
        ]
    elif system == "Darwin":  # macOS
        possible_paths = [
            "/usr/local/bin/wkhtmltopdf",
            "/opt/homebrew/bin/wkhtmltopdf"
        ]
    else:
        possible_paths = []
    
    # Try to find wkhtmltopdf
    for path in possible_paths:
        if os.path.exists(path):
            config = pdfkit.configuration(wkhtmltopdf=path)
            break
    
    # If no path found, try default (no config)
    if config is None:
        # Test if wkhtmltopdf is in PATH
        config = pdfkit.configuration()
        
except Exception as e:
    st.error(f"wkhtmltopdf configuration failed: {e}")
    st.error("Please install wkhtmltopdf or check the installation path.")
    config = None

# --- 2. Streamlit User Interface ---
# Set the page configuration for a better layout
st.set_page_config(page_title="Personal Learning Agent", layout="wide")

# Main title of the application
st.title("🎓 Personal Learning Planner AI")
st.write("Welcome! Fill in the details below, and I'll create a personalized study plan for you.")

# Create a form to get all the user inputs
with st.form("learning_plan_form"):
    st.header("Step 1: Tell Me Your Goal")
    topic = st.text_input("What topic do you want to learn?", "Generative AI")
    col1, col2 = st.columns(2)
    with col1:
        start_level = st.selectbox("What is your current skill level?", ("Beginner", "Intermediate", "Advanced"), index=0)
        total_days = st.number_input("How many days do you have to learn?", min_value=3, max_value=90, value=10, step=1)
    with col2:
        hours_per_day = st.number_input("How many hours can you study per day?", min_value=1, max_value=8, value=2, step=1)
        language = st.text_input("In which language do you want the plan?", "English")

    submitted = st.form_submit_button("🚀 Generate My Plan!")

# --- 3. Logic to run AFTER the button is clicked ---
if submitted:
    # Check if wkhtmltopdf is available
    if config is None:
        st.warning("⚠️ PDF generation is not available. wkhtmltopdf is not properly configured.")
        st.info("You can still generate the learning plan and view it below, but PDF download won't be available.")
        
        # Ask user if they want to continue without PDF
        continue_without_pdf = st.checkbox("Continue without PDF generation")
        if not continue_without_pdf:
            st.stop()

    # Show a spinner animation while the AI is working
    with st.spinner("🧠 The AI is thinking... Please wait while I generate your personalized plan..."):
        
        # Step A: Build the detailed prompt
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
        1. Create a detailed and unique plan for EVERY SINGLE DAY for the entire {total_days} day period.
        2. DO NOT summarize or group days together. You must provide a full plan for each day individually.
        3. The entire plan, including all notes, topics, and key points, MUST be in the specified output language: '{language}'.
        4. The output MUST be formatted using Markdown. Use proper Markdown syntax for headings, bold text, bullet points, and hyperlinks.

        ### REQUIRED OUTPUT STRUCTURE FOR EACH DAY (in Markdown) ###
        **Day [Day Number]: [Topic of the Day]**

        * **Notes:**
            [Detailed notes for the day, written in {language}. Explain the concepts clearly.]

        * **YouTube Links:**
            * [Link Text 1](https://www.youtube.com/watch?v=VIDEO_ID_1) - [Short description]
            * [Link Text 2](https://www.youtube.com/watch?v=VIDEO_ID_2) - [Short description]
            (Ensure actual, working YouTube links with descriptive text.)

        * **Key Points:**
            * [First key takeaway for the day]
            * [Second key takeaway for the day]
            * [Third key takeaway for the day]

        Repeat this exact structure for all {total_days} days, from Day 1 to Day {total_days}.
        """

        # Step B: Invoke the AI model
        try:
            response = llm.invoke(prompt_template)
            final_plan_markdown = response.content

            # Display the plan in Streamlit first
            st.success("✅ Your personalized learning plan has been generated!")
            st.balloons()
            
            # Display the markdown content
            st.subheader("📚 Your Learning Plan")
            st.markdown(final_plan_markdown)

            # Step C: Only try PDF generation if config is available
            if config is not None:
                try:
                    # Convert the Markdown response to HTML
                    html_body_content = markdown.markdown(final_plan_markdown)

                    # Create the full HTML content with CSS for styling
                    html_content = f"""
                    <html>
                    <head>
                        <meta charset="UTF-8">
                        <title>Personalized Learning Plan for {topic}</title>
                        <style>
                            @import url('https://fonts.googleapis.com/css2?family=Noto+Sans+Sinhala&display=swap');
                            body {{
                                font-family: 'Noto Sans Sinhala', 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                                background-color: #eef2f7;
                                color: #333;
                                line-height: 1.8;
                                margin: 0;
                                padding: 20px;
                            }}
                            .container {{
                                width: 85%;
                                max-width: 900px;
                                margin: 30px auto;
                                background: #ffffff;
                                padding: 40px;
                                border-radius: 12px;
                                box-shadow: 0 6px 20px rgba(0, 0, 0, 0.08);
                            }}
                            h1 {{
                                color: #2c3e50;
                                text-align: center;
                                font-size: 2.5em;
                                margin-bottom: 25px;
                                border-bottom: 2px solid #3498db;
                                padding-bottom: 10px;
                            }}
                            h2, h3, h4 {{
                                color: #34495e;
                            }}
                            strong {{
                                color: #2c3e50;
                            }}
                            a {{
                                color: #007bff;
                                text-decoration: none;
                            }}
                            a:hover {{
                                text-decoration: underline;
                            }}
                        </style>
                    </head>
                    <body>
                        <div class="container">
                            <h1>Your Personalized Learning Plan for: {topic}</h1>
                            {html_body_content}
                        </div>
                    </body>
                    </html>
                    """
                    
                    # Generate the PDF from the HTML string
                    pdf_filename = f"{topic.replace(' ', '_')}_study_plan.pdf"
                    pdfkit.from_string(html_content, pdf_filename, configuration=config, options={"enable-local-file-access": ""})
                    
                    st.success(f"✅ PDF '{pdf_filename}' has been generated!")

                    # Provide the Download Button
                    with open(pdf_filename, "rb") as pdf_file:
                        pdf_bytes = pdf_file.read()

                    st.download_button(
                        label="📥 Download Your Plan (PDF)",
                        data=pdf_bytes,
                        file_name=pdf_filename,
                        mime="application/pdf"
                    )

                    # Display the PDF in the app
                    st.subheader("📄 PDF Preview")
                    base64_pdf = base64.b64encode(pdf_bytes).decode('utf-8')
                    pdf_display = f'<iframe src="data:application/pdf;base64,{base64_pdf}" width="100%" height="800" type="application/pdf"></iframe>'
                    st.markdown(pdf_display, unsafe_allow_html=True)

                except Exception as e:
                    st.error(f"Failed to create PDF: {e}")
                    st.info("The learning plan is still available above. You can copy the content manually if needed.")
            else:
                st.info("📋 PDF generation is not available, but your learning plan is displayed above.")
                
        except Exception as e:
            st.error(f"Failed to generate learning plan: {e}")
            st.error("Please check your AI model configuration and API key.")