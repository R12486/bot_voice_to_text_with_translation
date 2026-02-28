import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from pygments.lexer import words
import random
from googletrans import Translator


translator = Translator()
word = None
errors = []

####### главные параметры #############
#######################################
mode = ""                            # режим
num = 5                               # количество слов
duration = 5                          # секунды записи
#######################################
counters = 0
sample_rate = 44100
words_e = [
    "я", "ты", "он", "она", "мы", "вы", "они",
    "привет", "пока", "спасибо", "пожалуйста",
    "да", "нет",
    "мама", "папа", "брат", "сестра", "друг",
    "кот", "пёс", "птица", "рыба",
    "дом", "школа", "класс", "учитель",
    "книга", "ручка", "карандаш",
    "стол", "стул", "окно", "дверь",
    "яблоко", "банан", "хлеб", "молоко",
    "вода", "чай", "сок",
    "красный", "синий", "зелёный", "жёлтый",
    "большой", "маленький", "хороший", "плохой"
]
words_m = [
    "здоровье", "счастье", "природа", "культура", "история", "политика", "экономика", "образование", "технология", "информация",
    "общество", "возможность", "решение", "развитие", "качество", "количество", "традиция", "система", "программа", "результат",
    "процесс", "организация", "управление", "безопасность", "поведение", "отношение", "общение", "внимание", "память", "мышление",
    "влияние", "способность", "уверенность", "интерес", "уважение", "свобода", "энергия", "характер", "привычка", "правило",
    "опыт", "знание", "талант", "цель", "задача", "успех", "поддержка", "ответственность", "общественность", "эффективность"
]
words_h = [
    "достопримечательность", "предпринимательство", "взаимопонимание", "мировоззрение", "саморазвитие",
    "конкурентоспособность", "производительность", "информационный", "многофункциональный", "неудовлетворительный",
    "предрасположенность", "взаимодействие", "последовательность", "самореализация", "профессионализм",
    "коммуникабельность", "некомпетентность", "целеустремлённость", "самостоятельность", "взаимозависимость",
    "рационализация", "интернационализация", "глобализация", "специализация", "интеграция",
    "дифференциация", "модернизация", "децентрализация", "стандартизация", "автоматизация",
    "оптимизация", "синхронизация", "координация", "реорганизация", "переориентация",
    "трансформация", "приватизация", "либерализация", "унификация", "классификация",
    "идентификация", "сертификация", "верификация", "имплементация", "комплаентность",
    "устойчивость", "многонациональность", "персонализация", "цифровизация", "регламентирование"
]

def rech(w):
    global counters, duration, sample_rate, words_e, words_m, words_h, errors
    print("Говори...")
    recording = sd.rec(
      int(duration * sample_rate), # длительность записи в сэмплах
      samplerate=sample_rate,      # частота дискретизации
      channels=1,                  # 1 — это моно
      dtype="int16")               # формат аудиоданных
    sd.wait()  # ждём завершения записи
    wav.write("output.wav", sample_rate, recording)
    print("Запись завершена, теперь распознаём...")
    recognizer = sr.Recognizer()
    with sr.AudioFile("output.wav") as source:
        audio = recognizer.record(source)
    try:
        text = recognizer.recognize_google(audio, language="en-US")
        text = text.lower()
        print("Ты сказал:", text)
        if text == w:
            counters += 1
            print("правильно, плюс одно очко, всего их " + str(counters))
        else:
            print(f"к сожелению ты сказал неверное произношение слова {word}")
            errors.append(w)
    except sr.UnknownValueError:             # - если Google не понял речь (шум, молчание)
        print("Не удалось распознать речь.")
        print(f"к сожелению ты сказал неверное произношение слова {word}")
        errors.append(w)
    except sr.RequestError as e:             # - если нет интернета или API недоступен
        print(f"Ошибка сервиса: {e}")
level = input("выбери уровень сложности(простой, средний, сложный)")
ENTER = input("нажми ENTER чтобы продолжить")
if level == "простой":
    for i in range(num):
        word = random.choice(words_e)
        print(f"слово                                {word.upper()}")
        word = translator.translate(word, src='ru', dest='en').text
        word = word.lower()
        if mode == "h":
            ENTER = input("нажми ENTER чтобы продолжить")
        rech(word)
    print("ошибки были в словах " + str(errors))
    print(f"{counters} балов из {num}")
elif level == "средний":
    for i in range(num):
        word = random.choice(words_m)
        print(f"слово                                {word.upper()}")
        word = translator.translate(word, src='ru', dest='en').text
        word = word.lower()
        if mode == "h":
            ENTER = input("нажми ENTER чтобы продолжить")
        rech(word)
    print("ошибки были в словах " + str(errors))
    print(f"{counters} балов из {num}")
elif level == "сложный":
    for i in range(num):
        word = random.choice(words_h)
        print(f"слово                                {word.upper()}")
        word = translator.translate(word, src='ru', dest='en').text
        word = word.lower()
        if mode == "h":
            ENTER = input("нажми ENTER чтобы продолжить")
        rech(word)
    print("ошибки были в словах " + str(errors))
    print(f"{counters} балов из {num}")