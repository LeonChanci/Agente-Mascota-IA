from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# --- LÓGICA DEL AGENTE ---

class AgenteMascota:
    def __init__(self):
        self.percepciones = [] # Historial (Memoria)
        
        # Tabla de reglas: (Secuencia de percepciones) -> Acción/Estado
        # Usamos tuplas porque las listas no pueden ser claves de diccionario
        self.reglas = {
            ('comida',): 'feliz',
            ('comida', 'comida'): 'lleno',
            ('comida', 'comida', 'comida'): 'vomitando',
            
            ('jugar',): 'contento',
            ('jugar', 'jugar'): 'cansado',
            ('jugar', 'jugar', 'jugar'): 'dormido',
            
            ('golpe',): 'triste',
            ('golpe', 'golpe'): 'enojado',
            ('golpe', 'golpe', 'golpe'): 'muerto', 
        }

    def actuar(self, nueva_percepcion):
        # 1. Agregar nueva percepción a la memoria
        self.percepciones.append(nueva_percepcion)
        
        # Limitamos la memoria a los últimos 3 eventos para simplificar el ejemplo
        # (Si no, la lista crece infinito y no tendríamos reglas para todo)
        if len(self.percepciones) > 3:
            self.percepciones.pop(0)

        print(f"Memoria actual: {self.percepciones}") # Para ver en consola

        # 2. Buscar en las reglas basándonos en la historia reciente
        # Convertimos a tupla para buscar en el diccionario
        historial_tuple = tuple(self.percepciones)
        
        # Buscamos coincidencias exactas (historia completa de 3, 2 o 1 paso)
        accion = "neutral" # Estado por defecto
        
        # Intentamos buscar la secuencia completa, si no, intentamos con las últimas
        if historial_tuple in self.reglas:
            accion = self.reglas[historial_tuple]
        
        # Si la secuencia actual no está definida, reiniciamos memoria 
        # (o podrías definir una lógica más compleja de recuperación)
        elif len(self.percepciones) > 0:
             # Fallback simple: miramos solo lo último si la secuencia compleja falló
             ultimo = (self.percepciones[-1],)
             if ultimo in self.reglas:
                 accion = self.reglas[ultimo]
                 # Reiniciamos la secuencia para empezar una nueva cadena lógica
                 self.percepciones = [self.percepciones[-1]] 
        
        return accion

    def reiniciar(self):
        self.percepciones = []

# Instanciamos el agente globalmente
mascota = AgenteMascota()

# --- RUTAS DE FLASK (CONEXIÓN CON HTML) ---

@app.route('/')
def index():
    mascota.reiniciar() # Reiniciar al cargar la página
    return render_template('index.html')

@app.route('/interactuar', methods=['POST'])
def interactuar():
    data = request.json
    percepcion = data.get('percepcion')
    
    # El agente decide qué hacer/sentir
    estado_resultante = mascota.actuar(percepcion)
    
    return jsonify({'estado': estado_resultante, 'memoria': str(mascota.percepciones)})

if __name__ == '__main__':
    app.run(debug=True)