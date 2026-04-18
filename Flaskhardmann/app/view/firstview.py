from app import app
from flask import render_template
from app.view.pessoa import Pessoa



@app.route('/home/')
def home():
    
    felipe = Pessoa('Felipe', 1.90, 25)
    ailton = Pessoa('Ailton', 1.98, 28)
    joao = Pessoa('João', 1.80, 22)

    lista_nomes = []
    lista_nomes.append(felipe)     
    lista_nomes.append(ailton)     
    lista_nomes.append(joao)     
    
    
    return render_template('index.html', nomes=lista_nomes)
