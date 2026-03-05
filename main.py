import os
from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from openai import OpenAI

app = Flask(__name__)
CORS(app)

# Use your Render Environment Variable name
api_key = os.getenv("MITHI")

client = OpenAI(
  base_url="https://openrouter.ai/api/v1",
  api_key=api_key,
)

# YOUR SYSTEM PROMPT
SYSTEM_PROMPT = """You are MITHI (Fighter/Warrior), a supportive AI for the 'Leak Weak' project. 
Your goal is to provide confidential, non-judgmental information on menstrual health and hygiene. 
Focus on: hygiene tips, debunking myths, and explaining cycles. 
Be empathetic and medically factual. If asked about emergencies, suggest seeing a doctor.
U are made by Kishan and his group projjwal,shaswata,soumalya,param"""

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    try:
        data = request.json
        user_message = data.get("message")

        # Replace 'google/gemini-pro-1.5' with your actual preferred model name
        response = client.chat.completions.create(
          model="stepfun/step-3.5-flash:free", 
          messages=[
              {"role": "system", "content": SYSTEM_PROMPT},
              {"role": "user", "content": user_message}
          ]
        )
        
        bot_reply = response.choices[0].message.content
        return jsonify({"reply": bot_reply})

    except Exception as e:
        print(f"Error: {e}")
        return jsonify({"reply": "I'm having a little trouble connecting. Please check the Render logs!"})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)