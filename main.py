import os
import uuid
from gtts import gTTS
from fastapi import FastAPI,Response,Form
from fastapi .responses import HTMLResponse,FileResponse
import google.generativeai as genai
from dotenv import load_dotenv
#config.env
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
app=FastAPI()
@app.get("/",response_class=HTMLResponse)
async def htmlForm():
    return '''
<html>
<body>
<h2>Text to Audio</h2>
<form action ="/result" method="post">
<textarea cols="50" rows="10"></textarea>
<input type="submit" value="submit audio"/>
</form>
</body>
</html>
'''


#post
@app.post("/result",response_class=HTMLResponse)
async def texttoAudio(text:str=Form(...)):
    model=genai.GenerativeModel("gemini-flash-latest")
    response=model.generate_content(text)
    generate_text=response.text
    #step 2 convert text to audio
    filename=f"{uuid.uuid4().hex}.mp3"
    gtt=gTTS(generate_text,long="en")
    gtt.save(filename)
    



