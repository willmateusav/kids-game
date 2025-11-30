from gtts import gTTS
import os

numbers = {
    1:"one", 2:"two", 3:"three", 4:"four", 5:"five",
    6:"six", 7:"seven", 8:"eight", 9:"nine", 10:"ten",
    11:"eleven", 12:"twelve", 13:"thirteen", 14:"fourteen", 15:"fifteen",
    16:"sixteen", 17:"seventeen", 18:"eighteen", 19:"nineteen", 20:"twenty"
}

# agregar 21–99 (twenty-one, etc)
tens = {
    20:"twenty", 30:"thirty", 40:"forty", 50:"fifty",
    60:"sixty", 70:"seventy", 80:"eighty", 90:"ninety"
}

# Completa hasta 100
full_dict = {}

for n in range(1,101):
    if n <= 20:
        full_dict[n] = numbers[n]
    elif n < 100:
        if n % 10 == 0:
            full_dict[n] = tens[n]
        else:
            full_dict[n] = tens[n // 10 * 10] + "-" + numbers[n % 10]
    else:
        full_dict[n] = "one hundred"

os.makedirs("audio_numbers", exist_ok=True)

for n,text in full_dict.items():
    tts = gTTS(text=text, lang="en")
    tts.save(f"audio_numbers/{n}.mp3")

print("Audios creados correctamente.")