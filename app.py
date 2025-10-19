from flask import Flask, render_template, request, jsonify

# Importamos los módulos de Core
from core.api import api_bp
from core.panda import process_data 
from core.Matplotlib import generar_grafico_base64

def create_app():
    # 1. Inicialización de la Aplicación Flask
    app = Flask(__name__, template_folder='view')

    # Configuración
    app.config['SECRET_KEY'] = 'una_clave_secreta_muy_dificil'
    # Si quieres ver la lista de tipos de gráficos en el frontend
    app.config['TIPOS_GRAFICO'] = ['linea', 'barra', 'dispersion'] 

    # ----------------------------------------------------
    # 2. Rutas de Visualización (Frontend)
    # ----------------------------------------------------
    @app.route('/')
    def index():
        """Página de inicio."""
        return render_template('index.html')

    @app.route('/dashboard')
    def dashboard():
        """Página principal de gráficos."""
        return render_template('dashboard.html', 
                               tipos_grafico=app.config['TIPOS_GRAFICO'])

    # ----------------------------------------------------
    # 3. Ruta de Generación de Gráfico (Lógica Principal)
    # ----------------------------------------------------
    @app.route('/generar_grafico', methods=['POST'])
    def generar_grafico():
        """Recibe datos del formulario, los procesa y genera el gráfico."""
        datos = request.get_json()

        etiquetas = datos.get('etiquetas', [])
        valores = datos.get('valores', [])
        tipo = datos.get('tipo_grafico', 'linea')
        titulo = datos.get('titulo', 'Gráfico Generado')

        try:
            # 1. Procesar los datos con Pandas
            df = process_data(etiquetas, valores)
            
            # 2. Generar el gráfico con Matplotlib
            imagen_base64 = generar_grafico_base64(df, tipo, titulo)
            
            return jsonify({
                'success': True,
                'image_data': imagen_base64
            })
        except Exception as e:
            # Captura y reporta cualquier error (ej. datos no numéricos)
            return jsonify({
                'success': False,
                'error': f"Error al generar el gráfico: {str(e)}"
            }), 500

    # ----------------------------------------------------
    # 4. Registro del Blueprint de la API REST
    # ----------------------------------------------------
    app.register_blueprint(api_bp, url_prefix='/api')

    return app

# ----------------------------------------------------
# 5. Ejecución
# ----------------------------------------------------
if __name__ == '__main__':
    # Crea la instancia de la aplicación antes de ejecutarla
    app = create_app()
    app.run(debug=True)