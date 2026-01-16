import os
from flask import Flask, render_template, request, jsonify,json, flash
from google import genai
from google.genai import types # type: ignore
from dotenv import load_dotenv # type: ignore
load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY")

def gemini(prompt, language, photo=None):
    API_KEY = os.getenv("GEMINI_API_KEY")
    
    try:

        content = [f"""You are an AI medical assistant. 
        Identify the medicine from: "{prompt}". 
        If an image is provided, prioritize the text found on the label.
        
        Provide details in {language} for these keys:
        - MedicineName: The official name.
        - primaryUse: Detailed explanation of what it does.
        - sideEffects: Common side effects.
        - warnings: Who should avoid it.
        
        Return ONLY a valid JSON object. 
        If the input is totally unrelated to health/medicine, use ONLY the "Something_else" key.
        Include a warning if the image is blurry.
        
        Format:
        {{
            "MedicineName": "...",
            "primaryUse": "...",
            "sideEffects": "...",
            "warnings": "..."
        }}"""]   

        if photo:
            image_bytes = photo.read()
            content.append(
            types.Part.from_bytes(data=image_bytes, mime_type=photo.content_type)
        )

        client = genai.Client(api_key=API_KEY)
        selected_model = "gemini-2.5-flash" if photo else "gemini-2.5-flash-lite"
        response = client.models.generate_content(
        model=selected_model,
        contents=content,
        config=types.GenerateContentConfig(
                response_mime_type="application/json" # Forces JSON output
            )
        )

        return {"success": True, "data": response.text.strip('```json')}

    except Exception as e:
        print(f"An error occurred: {e}")
        return {"success": False, "error": str(e)} 


@app.route('/',methods = ['GET','POST'])
def home():
    response = ""
    if request.method == 'POST':
        prompt = request.form.get("prompt")
        language = request.form.get("language")
        photo = request.files.get('photo')
        if photo:
            print("phtot")

        data = {"success":False}
        if not prompt and not photo:
            flash(f"Please enter a photo or Medicine name", "warning")
            return render_template('MediScan.html')

        response = gemini(prompt, language, photo)
        data = {"success":False}
        print(response,"--------------------------------------------------------------------------")
        if response.get("success"):
            try:
                clean_data = json.loads( response['data'])
                data = {"success":True, "data":clean_data}
            
            except Exception as e:
                flash(f"Error: {e}", "danger")
                return render_template('MediScan.html', context=data)

        return render_template('MediScan.html',context = data)

    return render_template('MediScan.html')
    
if __name__ == "__main__":
    app.run(debug=True)