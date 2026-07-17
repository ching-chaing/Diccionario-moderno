meme_dict = {"LOL": "una respuesta a algo gracioso", "CRINGE": "algo raro o embarazoso", "ROLF": "una respuesta a una broma",}
word = input("que palabra no entiendas? (con mayusculas por favor)")
if word in meme_dict.keys():
    print(meme_dict[word])
else:
    print("desconocemos esa palabra por ahora")
