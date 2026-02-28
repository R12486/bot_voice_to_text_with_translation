import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
import telebot
from pydub import AudioSegment  # Нужна для конвертации
import os
from googletrans import Translator
import time


# 1. Указываем ПРЯМОЙ путь к папке, где лежат твои .exe файлы
# Если они лежат в m7_u2, то путь такой:
ffmpeg_dir = r"C:\Users\izima\PycharmProjects\telegram_bots_1\m7_u2"
translator = Translator()
# 2. Прописываем пути конкретно для pydub
AudioSegment.converter = os.path.join(ffmpeg_dir, "ffmpeg.exe")
AudioSegment.ffprobe = os.path.join(ffmpeg_dir, "ffprobe.exe")

# 3. Добавляем эту папку в системные пути Windows для этого скрипта
os.environ["PATH"] += os.pathsep + ffmpeg_dir


TOKEN = '8299308815:AAHXPm_I4DAUUKz1aGpcN3WcNUfifR_aIbc'  # <- вставь сюда токен своего бота
bot = telebot.TeleBot(TOKEN)
duration = 5  # секунды записи
sample_rate = 44100
# @bot.message_handler(commands=["start"])
# def start(message):
#     global duration, sample_rate
#     # bot.reply_to(message, "Говори...")
#     # print("Говори...")
#     # recording = sd.rec(
#     #   int(duration * sample_rate), # длительность записи в сэмплах
#     #   samplerate=sample_rate,      # частота дискретизации
#     #   channels=1,                  # 1 — это моно
#     #   dtype="int16")               # формат аудиоданных
#     # sd.wait()  # ждём завершения записи
#     # wav.write("output.wav", sample_rate, recording)
#     # bot.reply_to(message, "Запись завершена, теперь распознаём...")
#     # print("Запись завершена, теперь распознаём...")
#     # 1. Получаем ID голосового сообщения
#     file_id = message.voice.file_id
#
#     # 2. Получаем объект файла через API (ссылку на скачивание)
#     file_info = bot.get_file(file_id)
#     file_path = file_info.file_path
#
#     # 3. Скачиваем файл с серверов Telegram (в байтах)
#     downloaded_file = bot.download_file(file_path)
#
#     # 4. Сохраняем байты в локальный файл output.ogg (режим 'wb' — запись байтов)
#     # Этот метод каждый раз перезаписывает файл новым содержимым
#     with open("output.ogg", 'wb') as new_file:
#         new_file.write(downloaded_file)
#     recognizer = sr.Recognizer()
#     with sr.AudioFile("output.wav") as source:
#         audio = recognizer.record(source)
#     try:
#         text = recognizer.recognize_google(audio, language="RU-ru")
#         bot.reply_to(message, f"Ты сказал:, {text}")
#         print("Ты сказал:", text)
#     except sr.UnknownValueError:
#         bot.reply_to(message, "Не удалось распознать речь.")# - если Google не понял речь (шум, молчание)
#         print("Не удалось распознать речь.")
#     except sr.RequestError as e:
#         bot.reply_to(message, f"Ошибка сервиса: {e}")# - если нет интернета или API недоступен
#         print(f"Ошибка сервиса: {e}")
# 1. Обработка команды /start
@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(message, "Привет! Пришли мне голосовое сообщение, и я превращу его в текст ещё я переведу его с русского на казахский")


@bot.message_handler(content_types=['voice'])
def handle_voice(message):
    # 1. Скачиваем OGG
    file_info = bot.get_file(message.voice.file_id)
    downloaded_file = bot.download_file(file_info.file_path)
    with open("output.ogg", 'wb') as f:
        f.write(downloaded_file)

    # 2. Конвертируем в WAV (теперь ffmpeg точно подцепится)
    audio = AudioSegment.from_file("output.ogg", format="ogg")
    audio.export("output.wav", format="wav")

    # 3. Распознаем
    recognizer = sr.Recognizer()
    with sr.AudioFile("output.wav") as source:
        audio_data = recognizer.record(source)

    text = recognizer.recognize_google(audio_data, language="ru-RU")
    bot.reply_to(message, f"Ты сказал: {text}")
    translated = translator.translate(text, src="ru", dest='kk').text
    bot.reply_to(message, f"Перевод: {translated}")

bot.infinity_polling()
