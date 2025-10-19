document.addEventListener('DOMContentLoaded', () => {
    const dataContainer = document.getElementById('dataInputsContainer');
    const chartForm = document.getElementById('chartForm');
    const addDataButton = document.getElementById('addDataButton');
    const chartDisplay = document.getElementById('chartDisplay');
    const loadCrudDataButton = document.getElementById('loadCrudDataButton');
    const crudDataList = document.getElementById('crudDataList');

    // Función para añadir un par de inputs (Etiqueta y Valor)
    const addDataInputPair = (label = '', value = '', isDeletable = true) => {
        const pairDiv = document.createElement('div');
        pairDiv.className = 'data-input-pair';
        
        // Input Etiqueta (Eje X)
        const labelInput = document.createElement('input');
        labelInput.type = 'text';
        labelInput.name = 'etiqueta';
        labelInput.placeholder = 'Etiqueta (Ej: Ene)';
        labelInput.value = label;
        labelInput.required = true;
        
        // Input Valor (Eje Y)
        const valueInput = document.createElement('input');
        valueInput.type = 'number';
        valueInput.name = 'valor';
        valueInput.placeholder = 'Valor (Ej: 120)';
        valueInput.value = value;
        valueInput.step = 'any'; 
        valueInput.required = true;
        
        pairDiv.appendChild(labelInput);
        pairDiv.appendChild(valueInput);

        // Botón para eliminar el par (solo si es dinámico)
        if (isDeletable) {
            const deleteButton = document.createElement('button');
            deleteButton.type = 'button';
            deleteButton.textContent = 'X';
            deleteButton.className = 'small-button';
            deleteButton.style.backgroundColor = '#dc3545'; // Rojo
            deleteButton.onclick = () => pairDiv.remove();
            pairDiv.appendChild(deleteButton);
        }

        dataContainer.appendChild(pairDiv);
    };

    // Añadir 3 pares iniciales al cargar la página
    addDataInputPair('Ene', 120);
    addDataInputPair('Feb', 580);
    addDataInputPair('Mar', 320);

    // Evento para el botón "Agregar Dato"
    addDataButton.addEventListener('click', () => {
        addDataInputPair();
    });

    // ----------------------------------------------------
    // Lógica para GENERAR EL GRÁFICO
    // ----------------------------------------------------
    chartForm.addEventListener('submit', async (e) => {
        e.preventDefault();

        // 1. Recolectar datos del formulario
        const titulo = document.getElementById('titulo').value;
        const tipoGrafico = document.getElementById('tipo_grafico').value;
        
        const etiquetas = Array.from(document.querySelectorAll('input[name="etiqueta"]')).map(input => input.value);
        const valores = Array.from(document.querySelectorAll('input[name="valor"]')).map(input => input.value);

        // Crear el objeto de datos para enviar al servidor
        const requestData = {
            titulo: titulo,
            tipo_grafico: tipoGrafico,
            etiquetas: etiquetas,
            valores: valores
        };

        chartDisplay.innerHTML = '<p>Generando gráfico... por favor espera.</p>'; 

        try {
            // 2. Enviar los datos al endpoint de Flask
            const response = await fetch('/generar_grafico', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(requestData)
            });

            const result = await response.json();

            // 🚨 Requisito: Mostrar el JSON completo en la consola del navegador
            console.log('Respuesta JSON del Servidor:', result);

            // 3. Mostrar el gráfico o el error
            if (result.success) {
                chartDisplay.innerHTML = `<img src="${result.image_data}" alt="${titulo}">`;
            } else {
                chartDisplay.innerHTML = `<p class="error" style="color: #dc3545;">Error: ${result.error}. Verifica tus datos.</p>`;
            }

        } catch (error) {
            chartDisplay.innerHTML = `<p class="error" style="color: #dc3545;">Error de conexión con el servidor.</p>`;
            console.error('Fetch error:', error);
        }
    });
    
    // ----------------------------------------------------
    // Lógica para CRUD: Cargar datos de la API al formulario
    // ----------------------------------------------------
    loadCrudDataButton.addEventListener('click', async () => {
        crudDataList.innerHTML = '<li>Cargando...</li>';
        try {
            const response = await fetch('/api/registros');
            const data = await response.json();
            
            crudDataList.innerHTML = ''; // Limpiar lista
            dataContainer.innerHTML = ''; // 🚨 Limpiar formulario actual para cargar nuevos datos

            if (data.length === 0) {
                crudDataList.innerHTML = '<li>No hay registros en la API.</li>';
                return;
            }

            // 1. Mostrar la lista de datos en el panel CRUD
            data.forEach(item => {
                const li = document.createElement('li');
                li.textContent = `ID ${item.id}: ${item.etiqueta} (${item.valor})`;
                crudDataList.appendChild(li);

                // 2. Añadir los datos recuperados al formulario de gráficos
                addDataInputPair(item.etiqueta, item.valor);
            });
            
            console.log('Datos CRUD cargados en el formulario:', data);

        } catch (error) {
            crudDataList.innerHTML = '<li>Error al cargar datos del API.</li>';
            console.error('Error al cargar datos CRUD:', error);
        }
    });

});