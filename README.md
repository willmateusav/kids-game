# 🎮 Kids Interactive Game – Bubble Numbers  
### Hand Tracking + Audio Learning Experience

Este proyecto es un juego interactivo diseñado para apoyar el aprendizaje temprano de los niños mediante una experiencia visual y auditiva envolvente.  
Combina **visión por computadora**, **detección de manos en tiempo real**, **audio educativo** y una interfaz animada basada en burbujas interactivas.

---

## 🎯 Objetivo del Juego

El objetivo principal de este repositorio es proporcionar un juego educativo donde los niños puedan aprender los números del **1 al 100 en inglés** mientras interactúan físicamente con la pantalla.

El sistema funciona así:

- Utiliza la **cámara del equipo** para detectar los movimientos de las manos.
- Muestra en pantalla múltiples **burbujas animadas** que contienen números.
- El jugador rompe las burbujas moviendo sus manos frente a la cámara.
- Cada vez que una burbuja explota:
  - Se **muestra el número** en pantalla.
  - Se **reproduce en inglés** mediante audio local.
- Todo está diseñado para fomentar el aprendizaje activo, la coordinación y la retención auditiva.

---

## 🧠 ¿Qué Aprenden los Niños?

- Números del **1 al 100** en inglés.  
- Coordinación mano-ojo.  
- Reconocimiento visual y auditivo.  
- Asociación entre movimiento, sonido y símbolo numérico.  

Este juego ha sido creado pensando en el desarrollo cognitivo temprano y en hacer del aprendizaje un proceso divertido.

---

## 📦 Instalación de Dependencias

Las librerías necesarias para ejecutar el proyecto se encuentran en el archivo:

Para instalarlas, ejecuta:

````  
pip install -r requirements.txt
````

## 🧪 Crear y Activar un Entorno Virtual (Muy Recomendado)

Para evitar conflictos con otras librerías de Python, crea un entorno virtual antes de la instalación.

🔵 Windows (PowerShell / CMD)
````
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
````

🟢 Linux / macOS
````
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
````

## ▶️ Ejecutar el Juego

Una vez instalado el entorno y dependencias, puedes iniciar el juego con:

python juego_niños.py

En Linux/macOS también puedes usar:

python3 juego_niños.py

## 📁 Estructura Recomendada del Proyecto
````
kids_game/
│── juego_niños.py
│── requirements.txt
│── play_images/
│── audio_numbers/
│── README.md
└── .venv/  (opcional, no se incluye en repositorio)
````

## 🖥️ Requisitos del Sistema

*Python 3.8 o superior
* Cámara web funcional
* Audio habilitado
* Sistema operativo Windows, Linux o macOS
* Librerías especificadas en requirements.txt

## 🚀 Tecnologías Utilizadas

* OpenCV (procesamiento de imágenes)
* MediaPipe (detector de manos en tiempo real)
* NumPy
* Pygame (gestión de sonidos y música)
* Threading y módulos estándar de Python

## 📝 Notas Finales

Este juego está diseñado para ser educativo, seguro y divertido.
Es ideal para uso pedagógico, sesiones de aprendizaje en casa, o actividades en instituciones educativas.

Si deseas ampliar las funcionalidades, agregar nuevos modos de juego, mejorar la detección o incluir retos adicionales, puedo ayudarte a extender el proyecto.

## 🤝 Contribuciones

Las contribuciones son bienvenidas.
Si deseas proponer mejoras, puedes abrir un Issue o un Pull Request en el repositorio.