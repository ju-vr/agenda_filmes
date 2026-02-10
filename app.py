from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    lista = [
        "Interestelar",
        "Breaking Bad",
        "The Last of Us",
        "vis a vis",
        "the vapire diares",
        "H2O meninas sereias",
        "50 tons de cinza",
        "bob esponja",
        "pica-pau",
        "pernalonga",
        "Divergente",
        "truque de mestre",
        "Prison brack"


    ]
    return render_template('index.html', lista=lista)

app.run(debug=True)
