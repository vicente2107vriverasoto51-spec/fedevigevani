# Temporizador Web con Flask

Una aplicación web simple de temporizador construida con Python Flask y HTML/CSS/JavaScript.

## Características

- ⏰ Interfaz de temporizador intuitiva
- 🎨 Diseño moderno y responsivo
- ▶️ Iniciar, detener y reiniciar el temporizador
- 📊 Barra de progreso visual
- ⚡ Actualización en tiempo real
- 🔄 API REST para control del temporizador

## Instalación

1. Asegúrate de tener Python instalado en tu sistema
2. Instala las dependencias:
```bash
pip install -r requirements.txt
```

## Uso

1. Ejecuta la aplicación:
```bash
python app.py
```

2. Abre tu navegador y ve a: `http://localhost:5000`

3. Configura el tiempo deseado en minutos y segundos
4. Haz clic en "Iniciar" para comenzar el temporizador
5. Usa "Detener" para pausar o "Reiniciar" para volver al tiempo original

## Estructura del Proyecto

```
fedevigevani/
├── app.py              # Aplicación Flask principal
├── requirements.txt    # Dependencias de Python
├── README.md          # Este archivo
└── templates/
    └── index.html     # Template HTML del temporizador
```

## API Endpoints

- `GET /` - Página principal
- `POST /start` - Iniciar temporizador
- `POST /stop` - Detener temporizador
- `POST /reset` - Reiniciar temporizador
- `GET /status` - Obtener estado actual

## Tecnologías Utilizadas

- **Backend**: Python Flask
- **Frontend**: HTML5, CSS3, JavaScript
- **Estilo**: CSS Grid y Flexbox para diseño responsivo

