import string

#Lista de stopwords ig
stopwords = [
    "como", "más", "pero", "sus", "le", "ya", "o", "este",
    "sí", "porque", "esta", "entre", "cuando", "muy", "sin" "maldito"
]
stopwords_malas = [
    "idiota", "estupido", "estúpido", "imbecil", "imbécil","pendejo","pendeja",
    "mierda","carajo", "puta","puto",  "maldito", "maldita","cabron", "cabrón","zorra", "perra","coño","joder", "chingar"
]

#Texto original
textoOriginal = input("Escribe un texto: ")

#Mostrar texto original
print("\nTexto original:")
print(textoOriginal)

#Texto en minúscula
textoMinusculas = textoOriginal.lower()
print("\nTexto en minúscula (lower):")
print(textoMinusculas)

#Texto sin puntuación
textosSinPuntuacion = textoMinusculas
for signo in string.punctuation:
    textosSinPuntuacion = textosSinPuntuacion.replace(signo, "")

print("\nTexto sin puntuación (string.punctuation):")
print(textosSinPuntuacion)

#Eliminar espacios en blanco extra
textosSinPuntuacion = " ".join(textosSinPuntuacion.split())

#Texto tokenizado
fraseTokenizada = textosSinPuntuacion.split()
print("\nTexto tokenizado (split):")
print(fraseTokenizada)

#Eliminar stopwords
fraseSinStopwords = []

for palabra in fraseTokenizada:
    if palabra not in stopwords and palabra not in stopwords_malas:
        fraseSinStopwords.append(palabra)

print("\nTexto tokenizado sin stopwords:")
print(fraseSinStopwords)

#Unir nuevamente la frase
fraseFinal = " ".join(fraseSinStopwords)

print("\nTexto final limpio (join):")
print(fraseFinal)