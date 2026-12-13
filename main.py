from flask import Flask, render_template, request
from dotenv import load_dotenv
from groq import Groq
import os
 
load_dotenv()
 
token_groq = os.getenv("TOKEN_API")
client = Groq(api_key=token_groq)
 
app = Flask(__name__)
 
 
@app.route("/", methods=["GET", "POST"])
def home():
 
    answer = ""
    mode = "low"
 
    if request.method == "POST":
 
        text = request.form.get("quest")
        mode = request.form.get("mode", "low")
        role = request.form.get("role") # берем значение из html
 
 
        if role == 'programming':
            context = 'Ты сейчас в роли профессионального программиста'
        elif role == "language":
            context = 'Ты сейчас у нас в роли профессионального профессора языков'
        elif role == "idea":
            context = 'Ты сейчас у нас в роли профессионального креатора идей'
        elif role == "teacher":
            context = 'Ты сейчас у нас в роли профессионального профссора всего земного шара'
        elif role == "Calendar":
            context = "Ты сейчас у нас в роли профессионального редактора событий"    
        elif role == "Map":
            context = "Ты сейчас у нас в роли профессионального мастера карт местностей"
        else:
            context =("Сделай глубокий анализ перед отправкой сообщения ")
 
        promt = f"{context}. {text}"
        
        if mode not in ["low", "medium", "high"]:
            mode = "low"
 
        print("Выбранный режим:", mode)
 
        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {"role": "user", "content": promt}
            ],
            reasoning_effort=mode
        )
        print(promt)
        answer = response.choices[0].message.content
 
    return render_template(
        "index.html",
        answer=answer,
        mode=mode
    )
 
 
app.run(debug=True)