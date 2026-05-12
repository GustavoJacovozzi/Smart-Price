print("🔥 CODIGO  RODANDO 🔥")
import json
from fastapi import FastAPI
from pydantic import BaseModel
from openai import OpenAI
import os
from dotenv import load_dotenv
   
load_dotenv()
print("CHAVE:", os.getenv("OPENAI_API_KEY"))
app = FastAPI()
def carregar_historico():
    try:
        with open ("historico.json", "r") as file:
            return json.load(file)
    except:
        return{}
    
def salvar_historico():
    with open("historico.json", "w") as file:
        json.dump (historico, file, indent=4)

historico = carregar_historico()

class Question(BaseModel):
    question: str
class Preco(BaseModel):
    produto: str
    preco_atual: float
    

@app.post("/analisar")
def analisar(data: Preco):

    if data.produto not in historico:
        historico[data.produto] = []

    historico[data.produto].append(data.preco_atual)
    salvar_historico()

    preco_medio = sum(historico[data.produto]) / len(historico[data.produto])

    resultado = analise(preco_medio, data.preco_atual)

    return {
        "produto": data.produto,
        "preco_atual": data.preco_atual,
        "preco_medio": preco_medio,
        "historico": historico[data.produto],
        "analise": resultado,
        "teste": "novo_codigo"
    }
@app.get("/historico")

def ver_historico():
    return historico

@app.get("/historico/{produto}")
def buscar_produto(produto: str):
    if produto not in historico:
        return{
            "error:" "produto não encontrado"
        }
    return {
        "produto":produto,
        "historico":historico[produto]
        
    }



def analise(preco_medio, preco_atual):
    diferenca = (preco_medio - preco_atual) / preco_medio
    if diferenca >=0.2:
        return {
            "status": "muito_barato",                                   
            "mensagem": "Preço abaixo do padrão, vale a pena comprar!",
            "diferenca": diferenca
        }

    elif diferenca >=0:
        return {
            "status": "normal",
            "mensagem": "Preço dentro da média, pode comprar!",
            "diferenca": diferenca
        }
    
    else:
        return {
            "status": "caro",
            "mensagem": "Valor acima da média, melhor esperar",
            "diferenca": diferenca
        }

@app.post("/ask-ai")
def ask_ai(data: Question):
    pass