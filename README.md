# ai_engineer

Meus estudos de AI Engineering. Cada pasta é um tema, e cada script responde a uma pergunta.

| Tema | Script | Pergunta | Usa a API? |
|---|---|---|---|
| [01_tokens](01_tokens/) | `01_contar_tokens.py` | Como o texto vira tokens, e como eles se acumulam numa conversa? | Não |
| | `02_uso_de_tokens_na_api.py` | Quantos tokens uma chamada real consome? | Sim |
| [02_saida_estruturada](02_saida_estruturada/) | `01_json_via_prompt.py` | Dá para obter JSON confiável só pedindo no prompt? | Sim |
| [03_sampling](03_sampling/) | `01_temperatura_top_k_top_p.py` | Como temperatura, top-k e top-p mudam o sorteio do próximo token? | Não |

## Como rodar

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python 01_tokens/01_contar_tokens.py
```

Os scripts que usam a API leem a chave da variável de ambiente `ANTHROPIC_API_KEY`.

## Ao criar um experimento novo

1. Escolha o tema, ou crie a próxima pasta: `04_nome_do_tema/`.
2. Dê ao script um nome que diga o que ele testa: `02_o_que_testa.py`.
3. Antes de programar, escreva a pergunta no README do tema.
4. Depois de rodar, anote o que aprendeu e adicione a linha na tabela acima.
