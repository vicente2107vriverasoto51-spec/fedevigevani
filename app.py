from flask import Flask, render_template, request, jsonify
import time
import threading

app = Flask(__name__)

# Variable global para almacenar el estado del temporizador
timer_state = {
    'is_running': False,
    'time_left': 0,
    'total_time': 0
}

def countdown():
    """Función que ejecuta la cuenta regresiva"""
    global timer_state
    while timer_state['is_running'] and timer_state['time_left'] > 0:
        time.sleep(1)
        timer_state['time_left'] -= 1
    
    if timer_state['time_left'] <= 0:
        timer_state['is_running'] = False
        timer_state['time_left'] = 0

@app.route('/')
def index():
    """Página principal con el temporizador"""
    return render_template('index.html')

@app.route('/instagram')
def instagram_login():
    """Página falsa de login de Instagram"""
    return render_template('instagram.html')

@app.route('/instagram/login', methods=['POST'])
def instagram_process_login():
    """Procesa el login de Instagram (solo para demostración)"""
    data = request.get_json()
    username = data.get('username', '')
    password = data.get('password', '')
    
    # Solo para demostración - en una app real esto sería peligroso
    print(f"Intento de login - Usuario: {username}, Contraseña: {password}")
    
    return jsonify({
        'success': False,
        'message': 'Credenciales incorrectas. Intenta de nuevo.'
    })

@app.route('/start', methods=['POST'])
def start_timer():
    """Inicia el temporizador con el tiempo especificado"""
    global timer_state
    
    data = request.get_json()
    minutes = int(data.get('minutes', 0))
    seconds = int(data.get('seconds', 0))
    
    total_seconds = minutes * 60 + seconds
    
    if total_seconds > 0:
        timer_state['total_time'] = total_seconds
        timer_state['time_left'] = total_seconds
        timer_state['is_running'] = True
        
        # Iniciar el hilo de cuenta regresiva
        timer_thread = threading.Thread(target=countdown)
        timer_thread.daemon = True
        timer_thread.start()
        
        return jsonify({'status': 'started', 'time_left': timer_state['time_left']})
    
    return jsonify({'status': 'error', 'message': 'Tiempo inválido'})

@app.route('/stop', methods=['POST'])
def stop_timer():
    """Detiene el temporizador"""
    global timer_state
    timer_state['is_running'] = False
    return jsonify({'status': 'stopped'})

@app.route('/reset', methods=['POST'])
def reset_timer():
    """Reinicia el temporizador al tiempo original"""
    global timer_state
    timer_state['is_running'] = False
    timer_state['time_left'] = timer_state['total_time']
    return jsonify({'status': 'reset', 'time_left': timer_state['time_left']})

@app.route('/status')
def get_status():
    """Obtiene el estado actual del temporizador"""
    return jsonify({
        'is_running': timer_state['is_running'],
        'time_left': timer_state['time_left'],
        'total_time': timer_state['total_time']
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
