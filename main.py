import sounddevice as sd
import scipy.io.wavfile as wav
import speech_recognition as sr
from deep_translator import GoogleTranslator  # <-- Importação adicionada
import random

duration = 5  # segundos de gravação
sample_rate = 44100

palavras_aleatorias = [
    "abacaxi", "janela", "computador", "correr", "feliz", 
    "montanha", "livro", "esmeralda", "sorriso", "relógio", 
    "cachorro", "voador", "oceano", "teclado", "floresta", 
    "cantar", "espelho", "foguete", "diamante", "lápis", 
    "maravilha", "sombra", "girassol", "pássaro", "viagem"
]

palavra = random.choice(palavras_aleatorias)

print(palavra)

print("Fale agora...")
recording = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype="int16")
sd.wait()
wav.write("output.wav", sample_rate, recording)
print("Gravação concluída, estou reconhecendo...")

recognizer = sr.Recognizer()
with sr.AudioFile("output.wav") as source:
    audio = recognizer.record(source)

try:
    # 1. Reconhece o áudio em Português
    text = recognizer.recognize_google(audio, language="en-US")
    print("Você disse:", text)

    # 2. Traduz o texto com deep-translator (Exemplo: PT para EN)
    tradutor = GoogleTranslator(source='pt', target='en')
    texto_traduzido = tradutor.translate(palavra)

    if text == texto_traduzido:
        print(f"Você acertou {palavra} em inglês é {texto_traduzido}")
    else:
        print(f"Você errou {palavra} em inglês é {texto_traduzido}")

except sr.UnknownValueError:
    print("A fala não pôde ser reconhecida.")
except sr.RequestError as e:
    print(f"Erro no serviço de reconhecimento: {e}")