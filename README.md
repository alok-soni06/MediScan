# 💊 MediScan: AI-Powered Medication Intelligence
**MediScan** is a multimodal healthcare utility designed to bridge the gap between complex medical labeling and patient understanding. Built with Flask and leveraging the cutting-edge **Gemini 2.5 Flash** model, it provides instant, accurate information about medications via text input or label scans.

# 🚀 Key Features
* **Multimodal Analysis:** Identify medicines by either typing their name or uploading a clear photo of the packaging.

* **Intelligent Vision Logic:** Specifically tuned to prioritize text extraction from pharmaceutical labels using Gemini 2.5 Flash.

* **Localized Accessibility:** Generates responses in English, Hindi, and Hinglish (Hindi in Roman script) to cater to diverse linguistic needs in India.

* **Safety-First Design:** Provides structured data on Primary Uses, Common Side Effects, and Critical Contraindications (Warnings).

* **Optimized Performance:** Implements model-switching logic between Flash and Flash-Lite to maximize API efficiency and response speed.

# 🛠️ Technical Stack
* **Backend:** Flask (Python)

* **AI Engine:** Gemini 2.5 Flash & Gemini 2.5 Flash-Lite

* **Frontend:** HTML5, Bootstrap 5, Jinja2

* **API Management:** Structured JSON output via response_mime_type for high-reliability parsing.

# 🛡️ Disclaimer
This project is for practice and informational purposes only. The data provided by the AI is not a substitute for professional medical advice. Always consult a qualified healthcare provider before starting any medication.

# 🛠️ Installation & Setup
Follow these steps to run MediScan locally on your machine:

**1. Clone the Repository**

git clone `https://github.com/alok-soni06/MediScan.git`

cd MediScan

**2. Create a Virtual Environment**
It is recommended to use a virtual environment to keep dependencies organized.


**Windows**

`python -m venv venv`

`venv\Scripts\activate`

**macOS/Linux**

`python3 -m venv venv`

`source venv/bin/activate`

**3. Install Dependencies**
Install Python3 on your Computer then

**Run:** `pip install -r requirements.txt`

**4. Set Up Environment Variables**
Create a file named .env in the root directory and add your keys:

`GEMINI_API_KEY=your_actual_api_key_here`

`FLASK_SECRET_KEY=your_random_secret_string`

**5. Run the Application**

`python app.py`

The app will be available at `http://127.0.0.1:5000`.