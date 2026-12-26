# Tokens

## 01_contar_tokens.py
**Pergunta:** como o texto vira tokens, e como eles se acumulam numa conversa?

**O que faz:** divide frases em inglês e português com o `tiktoken` e simula uma conversa em que o histórico é contado de novo a cada pergunta.

## 02_uso_de_tokens_na_api.py
**Pergunta:** quantos tokens uma chamada real consome?

**O que faz:** envia uma pergunta ao Claude e mostra os tokens de entrada, os de saída e o motivo de parada.

**Próximo teste:** mudar a `temperature` (já está comentada no código).
