//mostrar mensajes
function mostrarMensaje(texto, tipo) {
    const mensaje = document.createElement('div');
    mensaje.className = 'mensaje ' + (tipo || 'exito');
    mensaje.textContent = texto;
    
    const container = document.querySelector('.container');
    container.prepend(mensaje);
    
    setTimeout(() => mensaje.remove(), 3000);
}

// registrar equipo
document.getElementById('formEquipo').addEventListener('submit', async function(e) {
    e.preventDefault();
    
    const equipo = {
        nombre: document.getElementById('nombre').value,
        ciudad: document.getElementById('ciudad').value,
        nivelAtaque: parseInt(document.getElementById('ataque').value),
        nivelDefensa: parseInt(document.getElementById('defensa').value)
    };
    
    try {
        const response = await fetch('/equipos', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify(equipo)
        });
        
        if (response.ok) {
            const data = await response.json();
            mostrarMensaje('Equipo registrado: ' + data.nombre);
            document.getElementById('formEquipo').reset();
            cargarEquipos();
        } else {
            mostrarMensaje('Error al registrar', 'error');
        }
    } catch (error) {
        mostrarMensaje('Error de conexión', 'error');
    }
});

// cargar equipos
async function cargarEquipos() {
    const listaDiv = document.getElementById('listaEquipos');
    listaDiv.innerHTML = 'Cargando...';
    
    try {
        const response = await fetch('/equipos');
        if (response.ok) {
            const equipos = await response.json();
            
            if (equipos.length === 0) {
                listaDiv.innerHTML = 'No hay equipos';
                return;
            }
            
            let html = '';
            equipos.forEach(equipo => {
                html += `
                <div class="equipo-card">
                    <h3>${equipo.nombre}</h3>
                    <p>ID: ${equipo.id}</p>
                    <p>Ciudad: ${equipo.ciudad}</p>
                    <span class="nivel ataque">Ataque: ${equipo.nivelAtaque}</span>
                    <span class="nivel defensa">Defensa: ${equipo.nivelDefensa}</span>
                </div>
                `;
            });
            
            listaDiv.innerHTML = html;
        }
    } catch (error) {
        listaDiv.innerHTML = 'Error';
    }
}

//buscar equipo
async function buscarEquipo() {
    const id = document.getElementById('buscarId').value;
    const resultadoDiv = document.getElementById('resultadoBusqueda');
    
    if (!id) {
        resultadoDiv.innerHTML = 'Ingresa un ID';
        return;
    }
    
    resultadoDiv.innerHTML = 'Buscando...';
    
    try {
        const response = await fetch('/equipos/' + id);
        if (response.ok) {
            const equipo = await response.json();
            resultadoDiv.innerHTML = `
                <div class="equipo-card">
                    <h3>${equipo.nombre}</h3>
                    <p>ID: ${equipo.id}</p>
                    <p>Ciudad: ${equipo.ciudad}</p>
                    <span class="nivel ataque">Ataque: ${equipo.nivelAtaque}</span>
                    <span class="nivel defensa">Defensa: ${equipo.nivelDefensa}</span>
                </div>
            `;
        } else {
            resultadoDiv.innerHTML = 'Equipo no encontrado';
        }
    } catch (error) {
        resultadoDiv.innerHTML = 'Error';
    }
}

// buscar con la telcaa enter
document.getElementById('buscarId').addEventListener('keypress', function(e) {
    if (e.key === 'Enter') buscarEquipo();
});

// inicializamos
document.addEventListener('DOMContentLoaded', cargarEquipos);