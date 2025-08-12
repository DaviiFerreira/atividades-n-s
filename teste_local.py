import subprocess
import time
import requests
import ssl
from collections import Counter

PORTAS = [5001, 5002, 5003, 5004, 5005]
IP_PC = "127.0.0.1"  # Substitua pelo IP correto do seu PC na rede

# 1️⃣ Iniciar todos os nós como subprocessos
processos = []
for porta in PORTAS:
    proc = subprocess.Popen(["python", "servidor.py", str(porta)])
    processos.append(proc)

time.sleep(2)  # Aguarda servidores iniciarem

# 2️⃣ Enviar pergunta para todos
ssl._create_default_https_context = ssl._create_unverified_context
pergunta = "Qual a resposta correta? (1 a 5)"
respostas = []  # agora cada item será (porta, resposta)

print("📨 Enviando pergunta para todos os nós...")
for porta in PORTAS:
    try:
        url = f"https://{IP_PC}:{porta}/pergunta"
        r = requests.post(url,
                          json={"pergunta": pergunta},
                          verify=False,
                          timeout=3)
        if r.status_code == 200:
            resp_json = r.json()
            respostas.append((porta, resp_json["resposta"]))
            print(f"✅ Nó {porta} respondeu: {resp_json['resposta']}")
    except Exception as e:
        print(f"❌ Erro no nó {porta}: {e}")

# 3️⃣ Votação por maioria com detecção de empate
if respostas:
    respostas_somente_valores = [resp for _, resp in respostas]
    contagem = Counter(respostas_somente_valores)
    max_votos = max(contagem.values())
    vencedores = [resp for resp, qtd in contagem.items() if qtd == max_votos]

    print("\n📋 Detalhe das respostas por nó:")
    for porta, resp in respostas:
        print(f" - Nó {porta}: resposta {resp}")

    if len(vencedores) > 1:
        print(f"\n⚠ Empate! Respostas empatadas: {', '.join(vencedores)} "
              f"com {max_votos} votos cada.")
        print("❌ Nenhuma resposta vencedora.")
    else:
        print(f"\n🏆 Resposta vencedora pela maioria: {vencedores[0]} "
              f"com {max_votos} votos.")
else:
    print("\n⚠ Nenhuma resposta recebida.")

# 4️⃣ Encerrar todos os nós
for proc in processos:
    proc.terminate()
