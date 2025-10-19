import matplotlib.pyplot as plt
import io
import base64
import pandas as pd

def generar_grafico_base64(df: pd.DataFrame, tipo_grafico: str, titulo: str) -> str:
    """
    Genera un gráfico Matplotlib a partir de un DataFrame y lo codifica en Base64.
    """
    plt.figure(figsize=(10, 5))
    
    # Definición del gráfico basado en el tipo solicitado
    if tipo_grafico == 'linea':
        plt.plot(df['Etiqueta'], df['Valor'], marker='o', linestyle='-', color='blue')
    elif tipo_grafico == 'barra':
        plt.bar(df['Etiqueta'], df['Valor'], color='skyblue')
    elif tipo_grafico == 'dispersion':
        plt.scatter(df['Etiqueta'], df['Valor'], color='green')
    else:
        plt.plot(df['Etiqueta'], df['Valor']) # Opción por defecto

    plt.title(titulo)
    plt.xlabel("Etiquetas")
    plt.ylabel("Valores")
    plt.grid(True)

    # Guardar la imagen en un buffer de memoria
    img_buffer = io.BytesIO()
    plt.savefig(img_buffer, format='png')
    plt.close() # Cierra la figura para liberar memoria
    img_buffer.seek(0)

    # Codificar la imagen para HTML
    img_base64 = base64.b64encode(img_buffer.read()).decode('utf-8')
    return f"data:image/png;base64,{img_base64}"