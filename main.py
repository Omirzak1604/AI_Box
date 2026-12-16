from flask import Flask, render_template, request, session
from dotenv import load_dotenv
from groq import Groq
import os
 
load_dotenv()
 
token_groq = os.getenv("TOKEN_API")
client = Groq(api_key=token_groq)
 
app = Flask(__name__)
app.secret_key = os.getenv("FL SE", "for_student")
 
 
@app.route("/", methods=["GET", "POST"])
def home():
 
    answer = ""
    mode = "low"
    length = "short"
    language = "russian"
    history = session.get("history", [])

    name = session.get("name", "")
 
    if request.method == "POST":
 
        text = request.form.get("quest")
        mode = request.form.get("mode", "low")
        role = request.form.get("role") # берем значение из html
        length = request.form.get("length","short")
        language = request.form.get("language","russian")
 
 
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

        if language == "russian":
            lang_context = "Отвечай на русском языке."
        elif language == "english":
            lang_context = "Отвечай на английском языке."
        elif language == "kazakh":
            lang_context = "Отвечай на казахском языке."
        elif language == "deutsch":
            lang_context = "Отвечай на немецком языке."

        if text.lower().startswith("Меня зовут"):
            name = text[11::].strip()
            session["name"] = name 
        
        if name:
            context += f"Пользователя зовут {name}."

 
        prompt = f"{context}. {text}. {lang_context}"

        

        if length == "short":
            tokens = 500
        elif length == "medium":
            tokens = 1500
        elif length == "long":
            tokens = 4000
        else:
            length = "short"
            tokens =500 
        
        if mode not in ["low", "medium", "high"]:
            mode = "low"
 
        print("Выбранный режим:", mode)
        print("Выбранная длина ответа:", length)
        print(prompt) 

        messages = [{"role": "user", "content": prompt}]
        messages = history + messages 
 
        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=messages,
            reasoning_effort=mode,
            max_completion_tokens = tokens 
        )
        answer = response.choices[0].message.content

        history.append({"role": "user", "content": prompt})
        history.append({"role": "assistant", "content": answer})
        session["history"] = history[-20:] 
        
 
    return render_template(
        "index.html",
        answer=answer,
        mode=mode,
        length=length,
        language=language
    )
 
 
app.run(debug=True)