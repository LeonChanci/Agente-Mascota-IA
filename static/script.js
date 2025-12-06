// Diccionario para mapear el texto del estado con emojis de mascota
const visuales = {
    'neutral': '🐶',            // Perro normal
    'feliz': '😋 ... 🦴',       // Contento con un hueso
    'lleno': '🥣',              // Plato lleno / satisfecho
    'vomitando': '🤢 ... 🤮',   // Vomitandoo
    'contento': '😄 ... 🎾',    // Jugando con pelota
    'cansado': '😓 ... 🐕‍🦺',     // Perro sentado/cansado
    'dormido': '😴 ... 💤',     // Durmiendo
    'triste': '🥺 ... 😢',      // Cara triste
    'enojado': '😡 ... 👿',    // Enojado
    'muerto': '💀'              // Calavera
};

function enviarPercepcion(tipo) {
    fetch('/interactuar', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({ percepcion: tipo })
    })
    .then(response => response.json())
    .then(data => {
        const estado = data.estado;
        // Si el estado es "muerto", podemos hacer algo extra en la interfaz si quieres
        if (estado === 'muerto') {
             //Deshabilitar botones si muere
             document.querySelector('.controls').style.pointerEvents = 'none';
             document.querySelector('.controls').style.opacity = '0.5';
             alert("¡Oh no! Has matado a tu mascota virtual. Debes reiniciarla.");
        }

        const emoji = visuales[estado] || '❓';
        
        document.getElementById('mascota-estado').innerText = estado.toUpperCase();
        document.getElementById('mascota-img').innerText = emoji;
        document.getElementById('log-memoria').innerText = data.memoria;
    })
    .catch(error => console.error('Error:', error));
}