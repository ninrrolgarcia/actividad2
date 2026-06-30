import streamlit as st
import pandas as pd
from api_url import obtener_clima

st.set_page_config(page_title="Clima App", page_icon="☁️")

st.title("Aplicación de Clima con Botón")
st.write("Selecciona una ciudad y presiona el botón para consumir la API.")

ciudades = {
    "Tegucigalpa": {"lat": 14.0818, "lon": -87.2068},
    "San Pedro Sula": {"lat": 15.5042, "lon": -88.0250},
    "Madrid": {"lat": 40.4165, "lon": -3.7026},
    "Miami": {"lat": 25.7743, "lon": -80.1937}
}

ciudad_seleccionada = st.selectbox("Selecciona una ciudad:", list(ciudades.keys()))

lat = ciudades[ciudad_seleccionada]["lat"]
lon = ciudades[ciudad_seleccionada]["lon"]

st.write("---")

if st.button("Consumir API"):
    with st.spinner("Conectando con la API de Open-Meteo"):
        clima = obtener_clima(lat, lon)
        
    if clima is not None:
        temp = clima["temperature_2m"]
        humedad = clima["relative_humidity_2m"]
        viento = clima["wind_speed_10m"]
        
        st.success(f"¡Datos obtenidos con éxito para {ciudad_seleccionada}!")
        
        col1, col2, col3 = st.columns(3)
        col1.metric(label="Temperatura", value=f"{temp} °C")
        col2.metric(label="Humedad", value=f"{humedad} %")
        col3.metric(label="Viento", value=f"{viento} km/h")
        
        df_resumen = pd.DataFrame({
            "Parámetro": ["Latitud", "Longitud", "Temperatura", "Humedad", "Velocidad del Viento"],
            "Valor": [lat, lon, f"{temp} °C", f"{humedad} %", f"{viento} km/h"]
        })
        st.subheader("Tabla Resumen del Consumo")
        st.table(df_resumen)
    else:
        st.error("Error al conectar con la API. Verifica tu conexión a internet.")
else:
    st.info("Presiona el botón de arriba para cargar los datos climáticos en tiempo real.")