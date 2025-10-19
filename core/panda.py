import pandas as pd

def process_data(etiquetas: list, valores: list) -> pd.DataFrame:

    # Aseguramos que los valores son numéricos para el análisis
    valores_numericos = [float(v) for v in valores]
    
    # Crea el DataFrame
    df = pd.DataFrame({'Etiqueta': etiquetas, 'Valor': valores_numericos})
    
    # Se podrían añadir aquí funciones para cargar el data.csv y filtrar

    return df