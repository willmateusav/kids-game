import cv2
import numpy as np
import mediapipe as mp
import random
import os
import time
import threading
import pygame

# -------------------------------------------
# DETERMINAR RUTA BASE DEL PROYECTO
# -------------------------------------------
# Obtiene la carpeta donde se encuentra este archivo .py sin importar el equipo
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Carpeta que contiene las imágenes y audios del proyecto
PLAY_IMAGES_DIR = os.path.join(BASE_DIR, "play_images")

# Carpeta que contiene los audios de números
AUDIO_NUMBERS_DIR = os.path.join(BASE_DIR, "audio_numbers")

# -------------------------------------------
# INICIALIZAR AUDIO
# -------------------------------------------
pygame.mixer.init()

# Cargar música de fondo desde la carpeta del proyecto
pygame.mixer.music.load(os.path.join(PLAY_IMAGES_DIR, "classical-music-for-children-loop.mp3"))
pygame.mixer.music.set_volume(0.15)
pygame.mixer.music.play(-1)

# Cargar sonido de explosión de burbuja
burst_sound = pygame.mixer.Sound(os.path.join(PLAY_IMAGES_DIR, "bubble-burst-sound.mp3"))
burst_sound.set_volume(0.7)

# -------------------------------------------
# Cargar audios de números
# -------------------------------------------
audio_numbers = {}  # Diccionario para almacenar los audios de 1 al 100

for i in range(1, 101):
    # Construye la ruta del audio, por ejemplo: "audio_numbers/5.mp3"
    path = os.path.join(AUDIO_NUMBERS_DIR, f"{i}.mp3")

    # Verifica si el archivo existe antes de cargarlo
    if os.path.exists(path):
        audio_numbers[i] = pygame.mixer.Sound(path)
        audio_numbers[i].set_volume(1.0)  # Volumen al 100%

# -------------------------------------------
# LISTA DE NÚMEROS EN INGLÉS (1 a 100)
# -------------------------------------------
# Lista que permite mostrar el nombre del número en pantalla
numbers_eng = [
    "ONE","TWO","THREE","FOUR","FIVE","SIX","SEVEN","EIGHT","NINE","TEN",
    "ELEVEN","TWELVE","THIRTEEN","FOURTEEN","FIFTEEN","SIXTEEN","SEVENTEEN","EIGHTEEN","NINETEEN","TWENTY",
    "TWENTY ONE","TWENTY TWO","TWENTY THREE","TWENTY FOUR","TWENTY FIVE","TWENTY SIX","TWENTY SEVEN","TWENTY EIGHT","TWENTY NINE","THIRTY",
    "THIRTY ONE","THIRTY TWO","THIRTY THREE","THIRTY FOUR","THIRTY FIVE","THIRTY SIX","THIRTY SEVEN","THIRTY EIGHT","THIRTY NINE","FORTY",
    "FORTY ONE","FORTY TWO","FORTY THREE","FORTY FOUR","FORTY FIVE","FORTY SIX","FORTY SEVEN","FORTY EIGHT","FORTY NINE","FIFTY",
    "FIFTY ONE","FIFTY TWO","FIFTY THREE","FIFTY FOUR","FIFTY FIVE","FIFTY SIX","FIFTY SEVEN","FIFTY EIGHT","FIFTY NINE","SIXTY",
    "SIXTY ONE","SIXTY TWO","SIXTY THREE","SIXTY FOUR","SIXTY FIVE","SIXTY SIX","SIXTY SEVEN","SIXTY EIGHT","SIXTY NINE","SEVENTY",
    "SEVENTY ONE","SEVENTY TWO","SEVENTY THREE","SEVENTY FOUR","SEVENTY FIVE","SEVENTY SIX","SEVENTY SEVEN","SEVENTY EIGHT","SEVENTY NINE","EIGHTY",
    "EIGHTY ONE","EIGHTY TWO","EIGHTY THREE","EIGHTY FOUR","EIGHTY FIVE","EIGHTY SIX","EIGHTY SEVEN","EIGHTY EIGHT","EIGHTY NINE","NINETY",
    "NINETY ONE","NINETY TWO","NINETY THREE","NINETY FOUR","NINETY FIVE","NINETY SIX","NINETY SEVEN","NINETY EIGHT","NINETY NINE","ONE HUNDRED"
]

# -------------------------------------------
# PNG LOADING
# -------------------------------------------
def load_png(path, size=None):
    """
    Carga una imagen PNG con transparencia.
    Si 'size' se especifica, redimensiona la imagen.
    """
    img = cv2.imread(path, cv2.IMREAD_UNCHANGED) # Cargar con canal alfa
    if size:
        img = cv2.resize(img, size) # Redimensionar si corresponde
    return img

# -------------------------------------------
# CARGAR IMÁGENES PNG DESDE CARPETA play_images
# -------------------------------------------
bubble = load_png(os.path.join(PLAY_IMAGES_DIR, "png_bubble.png"), (120,120))
bubble_burst = load_png(os.path.join(PLAY_IMAGES_DIR, "png_bubble_burst.png"), (120,120))
hand_png = load_png(os.path.join(PLAY_IMAGES_DIR, "png_hand.png"), (120,120))

# -------------------------------------------
# Overlay PNG
# -------------------------------------------
def overlay_png(frame, png, x, y):
    h, w = png.shape[:2]
    x1, y1 = max(0, x), max(0, y)
    x2, y2 = min(frame.shape[1], x + w), min(frame.shape[0], y + h)
    if x1 >= x2 or y1 >= y2:
        return
    px1 = x1 - x
    px2 = px1 + (x2 - x1)
    py1 = y1 - y
    py2 = py1 + (y2 - y1)
    rgb = png[py1:py2, px1:px2, :3]
    alpha = png[py1:py2, px1:px2, 3:] / 255.0
    frame[y1:y2, x1:x2] = (1 - alpha) * frame[y1:y2, x1:x2] + alpha * rgb

# -------------------------------------------
# CONFIG
# -------------------------------------------
ANCHO, ALTO = 1920, 1080
NUM_BURBUJAS = 5
VELOCIDAD_MIN = 4
VELOCIDAD_MAX = 8

contador = 0

def crear_burbuja():
    return {
        "pos": [random.randint(0, ANCHO - 120), random.randint(-400, -120)],
        "speed": random.randint(VELOCIDAD_MIN, VELOCIDAD_MAX),
        "burst": False,
        "burst_time": None,
        "show_number_time": None
    }

bubbles = [crear_burbuja() for _ in range(NUM_BURBUJAS)]

# -------------------------------------------
# MEDIAPIPE
# -------------------------------------------
mp_pose = mp.solutions.pose
pose = mp_pose.Pose(min_detection_confidence=0.5)

# -------------------------------------------
# VIDEO
# -------------------------------------------
cap = cv2.VideoCapture(0)
# url = "https://192.168.40.75:8080/video" # Aquí se ajuste el HTTPS para conetar cámara externa
# cap = cv2.VideoCapture(url)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, ANCHO)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, ALTO)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    frame = cv2.resize(frame, (ANCHO, ALTO))
    fondo = np.ones_like(frame) * 255

    # Pose
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = pose.process(rgb)

    body_x, body_y = None, None
    if result.pose_landmarks:
        lm = result.pose_landmarks.landmark[mp_pose.PoseLandmark.RIGHT_INDEX]
        body_x = int(lm.x * ANCHO)
        body_y = int(lm.y * ALTO)
        overlay_png(fondo, hand_png, body_x - 60, body_y - 60)

    # Burbuja loop
    for b in bubbles:

        # Mostrar explosión
        if b["burst"]:
            if time.time() - b["burst_time"] < 0.25:
                overlay_png(fondo, bubble_burst, b["pos"][0], b["pos"][1])
                continue
            else:
                b["burst"] = False
                b["show_number_time"] = time.time()
                continue

        # Mostrar número en pantalla
        if b["show_number_time"]:
            if time.time() - b["show_number_time"] < 1.2:
                idx = contador - 1
                texto = f"{contador}   {numbers_eng[idx]}"
                cv2.putText(fondo, texto, (50, 100), cv2.FONT_HERSHEY_DUPLEX, 2.7, (0,0,0), 6)
                continue
            else:
                b.update(crear_burbuja())
                continue

        # Movimiento normal
        b["pos"][1] += b["speed"]
        if b["pos"][1] > ALTO:
            b.update(crear_burbuja())

        overlay_png(fondo, bubble, b["pos"][0], b["pos"][1])

        # Colisión mano - burbuja
        if body_x and body_y:
            x, y = b["pos"]
            if x <= body_x <= x+120 and y <= body_y <= y+120:

                contador += 1
                if contador > 100:
                    contador = 1

                burst_sound.play()
                if contador in audio_numbers:
                    audio_numbers[contador].play()

                b["burst"] = True
                b["burst_time"] = time.time()

    cv2.imshow("JUEGO", fondo)
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
pygame.mixer.quit()