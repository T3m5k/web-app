from flask import Flask
import random
import os
app = Flask(__name__)

@app.route("/")
def index():
    name = "Janek"
    lista = ["jabłko","banan","gruszka"]
    return f'''
            <h1>Hello, {name}!</h1>
            <a href="/facts">Fun Facts</a>
            <ul>
                <li>{lista[0]}</li>
                <li>{lista[1]}</li>
                <li>{lista[2]}</li>
            '''
@app.route("/facts")
def facts():
    lista = [
        "Większość osób cierpiących na uzależnienie technologiczne doświadcza silnego stresu, gdy znajdują się poza zasięgiem sieci lub nie mogą korzystać ze swoich urządzeń.",
        "Według badania przeprowadzonego w 2018 roku ponad 50% osób w wieku od 18 do 34 lat uważa się za zależne od swoich smartfonów.",
        "Badanie zależności technologicznych jest jednym z najważniejszych obszarów współczesnych badań naukowych."
        ]
    return f'''
            <a href="/">Back</a>
            <h1>Fun facts</h1>
            <b>{random.choice(lista)}</b>
            '''
@app.route("/sekret")
def sekret():
    images = os.listdir("web/app1/static")
    rzut = ["orzeł","reszka"]
    symbols = "1234567890qwertyuiopasdfghjklzxcvbnm`-=[];\,./~!@#$%^&*(){}_+:|<>?QWERTYUIOPASDFGHJKLZXCVBNM"
    haslo = ""
    for i in range(12):
        haslo += random.choice(symbols)
    return f'''
            <h1>losowe zdjęcie</h1>
            <p>{random.choice(images)}</p>
            <h1>orzeł reszka</h1>
            <p>{random.choice(rzut)}</p>
            <h1>generator haseł</h1>
            <p>{haslo}</p>
            <h1>zagadka</h1>
            <b>można się przesuwać g w o jedną kratkę w lewo prawo górę dół</b>
            <b>można przesuwać pudełka p</b>
            <b>trzeba uciec bez pudełka</b>
            <p>#########</p>
            <p># . . . . . p .#</p>
            <p># . g . . . p .</p>
            <p># . . . . . p .#</p>
            <p>#########</p>

            '''
app.run(debug=True)