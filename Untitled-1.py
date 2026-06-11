frase = input("Escriba una frase: ")
palabras = frase.split(" ")

diccionario = {}

for palabra in palabras:
    if(palabra in diccionario):
        diccionario[palabra] += 1
    else:
        diccionario[palabra] = 1

print(diccionario)