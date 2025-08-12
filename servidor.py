from flask import Flask, request
from flask_cors import CORS  # ⬅️ importar isso
import random
import sys

app = Flask(__name__)
CORS(app)  # ⬅️ habilita CORS para todas as rotas e origens

PORTA = int(sys.argv[1])

@app.route("/pergunta", methods=["POST"])
def responder():
    data = request.get_json()
    pergunta = data.get("pergunta")
    print(f"[PORTA {PORTA}] Pergunta recebida: {pergunta}")
    resposta = random.randint(1, 5)
    return {"porta": PORTA, "resposta": resposta}

if __name__ == "__main__":
    print("🚀 Rodando servidor com HTTP (com CORS habilitado)")
    app.run(host="0.0.0.0", port=PORTA)
