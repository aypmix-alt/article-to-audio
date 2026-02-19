from newspaper import Article
from gtts import gTTS


def convertir_articulo_a_voz(url):
    try:
        articulo = Article(url)
        articulo.download()
        articulo.parse()

        texto = f"Título: {articulo.title}. {articulo.text}"

        tts = gTTS(text=texto, lang="es")
        tts.save("audio_articulo.mp3")

        print("\nAudio generado correctamente: audio_articulo.mp3")

    except Exception as e:
        print("\nOcurrió un error:")
        print(e)


if __name__ == "__main__":
    url = input("Ingresá la URL del artículo: ")
    convertir_articulo_a_voz(url)

