import json
usuario={
    "Prof.Gui": 12345
}

with open("dados.json", "w", encoding="utf-8") as arquivo:
    json.dump(usuario,arquivo)