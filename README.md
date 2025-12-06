# 🐶 Agente Basado en Percepciones: Mascota Virtual

## 📄 Ficha Técnica Académica

| Campo | Información |
|-------|-------------|
| **Universidad** | Politénico Colombiano Jaime Isaza Cadavid 🏫 |
| **Facultad** | Facultad de Ingeniería 📚 |
| **Programa Académico** | Ingeniería Informática 🎓 |
| **Asignatura** | Inteligencia Artificial 🤖 |
| **Docente** | Jorge Eliecer Giraldo Plaza 🧑 |
| **Estudiante** | León Ángel Chancí Guzmán 👨‍🎓 |
| **Año** | 2025 |

## 🚀 Descripción

Este proyecto implementa un **Agente Inteligente Basado en Percepciones** (con memoria/estado interno) simulando el comportamiento de una mascota virtual. A diferencia de un agente reactivo simple, este sistema recuerda el historial de interacciones recientes para determinar su estado emocional.

## 📋 Descripción del Agente

El agente ha sido diseñado siguiendo el modelo **PEAS**:
* **Entorno:** Interfaz Web (HTML/JS).
* **Sensores:** Botones de interacción (Comida, Juego, Golpe).
* **Actuadores:** Cambios de estado visual (Emojis) y mensajes de texto.
* **Medida de Rendimiento:** Mantener el bienestar de la mascota (evitar la muerte).

### Lógica de Percepciones (Memoria)
El agente almacena una secuencia de eventos. El estado cambia según la acumulación de acciones:

| Secuencia (Historial) | Estado Resultante | Explicación |
| :--- | :--- | :--- |
| `comida` | **Feliz** 🦴 | Estado positivo inicial. |
| `comida`, `comida` | **Lleno** 🥣 | La mascota se sacia. |
| `comida`, `comida`, `comida` | **Vomitando** 🤢 | Exceso de alimentación. |
| `jugar` | **Contento** 🎾 | Estado positivo inicial. |
| `jugar`, `jugar` | **Cansado** 🐕‍🦺 | Fatiga por actividad. |
| `jugar`, `jugar`, `jugar` | **Dormido** 💤 | Agotamiento total. |
| `golpe` | **Triste** 🥺 | Reacción al maltrato. |
| `golpe`, `golpe` | **Enojado** 👿 | Reacción defensiva. |
| `golpe`, `golpe`, `golpe` | **Muerto** 💀 | **Estado terminal.** |

## 🛠️ Tecnologías Utilizadas

* **Python 3:** Lógica del agente y gestión de memoria.
* **Flask:** Framework web para conectar el backend con la interfaz.
* **HTML5 / CSS3 / JavaScript:** Interfaz de usuario dinámica.

## 🚀 Instalación y Ejecución

1.  **Clonar el repositorio:**
    ```bash
    git clone [https://github.com/LeonChanci/Agente-Mascota-IA.git](https://github.com/LeonChanci/Agente-Mascota-IA.git)
    cd Agente-Mascota-IA
    ```

2.  **Crear un entorno virtual (opcional pero recomendado):**
    ```bash
    python -m venv venv
    # En Windows:
    venv\Scripts\activate
    # En Mac/Linux:
    source venv/bin/activate
    ```

3.  **Instalar dependencias:**
    ```bash
    pip install flask
    ```

4.  **Ejecutar la aplicación:**
    ```bash
    python app.py
    ```

5.  **Abrir en el navegador:**
    Ve a `http://127.0.0.1:5000`

## 📁 Estructura del Proyecto

```
Agente-Mascota-IA/
├── app.py              # Lógica del servidor
├── README.md           # Este archivo (Documentación del proyecto)
├── .gitignore 
└── templates/          
    ├── index.html      # Interfaz de usuario
└── static/
    ├── style.css       # Estilos de la interfaz de usuario
    ├── script.js       # JS
```

## 👨‍💻 Autor
León Ángel Chancí Guzmán

Estudiante de Ingeniería Informática

Politécnico Colombiano Jaime Isaza Cadavid