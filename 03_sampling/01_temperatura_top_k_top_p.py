import random

def sortear(probs, temperatura=1.0, top_k=None, top_p=None):
    # 1. temperatura: muda o peso de cada token
    pesos = {t: p ** (1 / temperatura) for t, p in probs.items()}
    total = sum(pesos.values())
    fila = sorted(((t, p / total) for t, p in pesos.items()),
                  key=lambda x: x[1], reverse=True)
    # 2. top-k: fica só com os k primeiros
    if top_k:
        fila = fila[:top_k]
        total = sum(p for _, p in fila)
        fila = [(t, p / total) for t, p in fila]
    # 3. top-p: fica com os primeiros até a soma chegar em p
    if top_p:
        nucleo, soma = [], 0
        for t, p in fila:
            nucleo.append((t, p))
            soma += p
            if soma >= top_p:
                break
        fila = nucleo
    # 4. sorteio entre os que sobraram
    tokens, chances = zip(*fila)
    return random.choices(tokens, weights=chances)[0]
cores = {"azul": 0.40, "verde": 0.25, "vermelho": 0.15,
         "roxo": 0.10, "preto": 0.06, "bege": 0.04}
print(sortear(cores, temperatura=0.8, top_k=5, top_p=0.9))