# Importamos librerias
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

# Creamos DataFrame a partir del CSV proporcionado
df = pd.read_csv('vehicles_us.csv')

# Creamos encabezado 
st.header('Explorador de vehículos usados en EE.UU.')

# Crear un botón en la aplicación Streamlit para histograma
hist_button = st.button('Construir histograma')

# Lógica a ejecutar cuando se hace clic en el botón
if hist_button:
    # Escribir un mensaje en la aplicación
    st.write('Creación de un histograma para el conjunto de datos de anuncios de venta de coches')

    # Crear un histograma utilizando plotly.graph_objects
    # Se crea una figura vacía y luego se añade un rastro de histograma
    fig = go.Figure(data=[go.Histogram(x=df['odometer'])])

    # Se añade título y etiquetas en los ejes
    fig.update_layout(title_text='Distribución del Odómetro', xaxis_title='Odómetro (millas)', yaxis_title= 'Cantidad Vehículos')

    # Mostrar el gráfico Plotly interactivo en la aplicación Streamlit
    # 'width='stretch' ajusta el ancho del gráfico al contenedor
    st.plotly_chart(fig, width='stretch')

# Crear un botón en la aplicación Streamlit para histograma
disp_button = st.button('Construir gráfico de dispersión')

# Lógica a ejecutar cuando se hace clic en el botón
if disp_button:
    # Escribir un mensaje en la aplicación
    st.write('Creación de un gráfico de dispersión para el conjunto de datos de anuncios de venta de coches')

    # Crear un gráfico de dispersión utilizando plotly.graph_objects
    fig = go.Figure(data=[go.Scatter(x=df['odometer'], y=df['price'], mode='markers')])

    # Se añade título y etiquetas en los ejes
    fig.update_layout(title_text='Relación entre Odómetro y Precio', xaxis_title='Odómetro (millas)', yaxis_title='Precio (USD)')

    # Mostrar el gráfico Plotly interactivo en la aplicación Streamlit
    # 'width='stretch' ajusta el ancho del gráfico al contenedor
    st.plotly_chart(fig, width='stretch')

# crear casilla de verificación
build_histogram = st.checkbox('Construir un histograma')
build_disp = st.checkbox('Construir un gráfico de dispersión')

if build_histogram: # si la casilla de verificación está seleccionada
    st.write('Construir un histograma para la columna odómetro')

if build_disp: # si la casilla de verificación está seleccionada
    st.write('Construir un gráfico de dispersión con la relación entre odómetro y precio')