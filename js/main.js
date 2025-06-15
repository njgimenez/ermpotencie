// Datos de ejemplo de alimentos
const alimentos = [
    {
        nombre: 'Leche Deslactosada Santa Clara',
        porcion: '100 ml',
        calorias: 50,
        categoria: 'Lácteos'
    },
    {
        nombre: 'Leche Deslactosada Light Santa Clara',
        porcion: '100 ml',
        calorias: 36,
        categoria: 'Lácteos'
    },
    // Más alimentos aquí...
];

// Función para mostrar los alimentos
function mostrarAlimentos(alimentos) {
    const foodList = document.getElementById('foodList');
    foodList.innerHTML = '';

    alimentos.forEach(alimento => {
        const alimentoCard = document.createElement('div');
        alimentoCard.className = 'col-md-4 mb-4 fade-in';
        alimentoCard.innerHTML = `
            <div class="card h-100">
                <div class="card-body">
                    <h5 class="card-title">${alimento.nombre}</h5>
                    <p class="card-text">
                        <strong>Porción:</strong> ${alimento.porcion}<br>
                        <strong>Calorías:</strong> ${alimento.calorias} kcal
                    </p>
                </div>
            </div>
        `;
        foodList.appendChild(alimentoCard);
    });
}

// Función para buscar alimentos
function buscarAlimentos(termino) {
    return alimentos.filter(alimento => 
        alimento.nombre.toLowerCase().includes(termino.toLowerCase())
    );
}

// Event Listeners
document.addEventListener('DOMContentLoaded', () => {
    // Mostrar todos los alimentos al cargar la página
    mostrarAlimentos(alimentos);

    // Configurar el buscador
    const searchInput = document.querySelector('input[type="text"]');
    const searchButton = document.querySelector('.btn-primary');

    searchButton.addEventListener('click', () => {
        const termino = searchInput.value.trim();
        if (termino) {
            const resultados = buscarAlimentos(termino);
            mostrarAlimentos(resultados);
        } else {
            mostrarAlimentos(alimentos);
        }
    });

    // Buscar al presionar Enter
    searchInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            searchButton.click();
        }
    });
});

// Función para manejar la navegación por categorías
document.querySelectorAll('.list-group-item').forEach(item => {
    item.addEventListener('click', (e) => {
        e.preventDefault();
        const categoria = e.target.textContent;
        const alimentosFiltrados = alimentos.filter(alimento => 
            alimento.categoria === categoria
        );
        mostrarAlimentos(alimentosFiltrados);
    });
}); 