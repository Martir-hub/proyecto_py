from flask import Blueprint, request, jsonify

# ----------------------------------------------------
# Base de Datos en Memoria (Simple CRUD)
# ----------------------------------------------------
REGISTROS = [
    {"id": 1, "etiqueta": "Ene", "valor": 120},
    {"id": 2, "etiqueta": "Feb", "valor": 580},
]
next_id = 3

# 🚨 ESTA LÍNEA ES LA CLAVE QUE ESTÁS IMPORTANDO EN app.py
api_bp = Blueprint('api', __name__) 

@api_bp.route('/registros', methods=['GET'])
def obtener_registros():
    """Retorna todos los registros (Read)."""
    return jsonify(REGISTROS), 200

@api_bp.route('/registros', methods=['POST'])
def crear_registro():
    """Crea un nuevo registro (Create)."""
    global next_id
    datos = request.get_json()
    if not datos or 'etiqueta' not in datos or 'valor' not in datos:
        return jsonify({"error": "Faltan datos requeridos (etiqueta o valor)"}), 400

    nuevo_registro = {
        "id": next_id,
        "etiqueta": datos['etiqueta'],
        "valor": float(datos['valor'])
    }
    REGISTROS.append(nuevo_registro)
    next_id += 1
    return jsonify(nuevo_registro), 201