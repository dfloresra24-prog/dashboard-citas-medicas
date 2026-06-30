import streamlit as st
import pandas as pd
import plotly.express as px

# Configuración inicial de la página
st.set_page_config(page_title="Dashboard Hospital", layout="wide")

st.title('🏥 Dashboard de Gestión de Citas Médicas - Lima Norte')
st.markdown("Análisis interactivo de rendimiento hospitalario y ausentismo.")

# Cargar dataset
df = pd.read_csv('citas_medicas.csv')

# Conversión de fechas
df['fecha'] = pd.to_datetime(df['fecha'])
df['mes'] = df['fecha'].dt.month

# Layout de dos columnas para los primeros gráficos
col1, col2 = st.columns(2)

with col1:
    st.subheader('⚕️ Citas por Especialidad')
    # Corregido el conteo y asignación para Plotly Express
    df_esp = df['especialidad'].value_counts().reset_index()
    df_esp.columns = ['Especialidad', 'Cantidad']
    fig1 = px.bar(df_esp, x='Especialidad', y='Cantidad', color='Especialidad', template="plotly_white")
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    st.subheader('📊 Estado de las Citas')
    fig2 = px.pie(df, names='estado', hole=0.4, color_discrete_sequence=px.colors.qualitative.Pastel)
    st.plotly_chart(fig2, use_container_width=True)

# Gráfico de línea para la evolución temporal abajo
st.layout = "normal"
st.subheader('📅 Evolución de Citas por Mes')
citas_mes = df.groupby('mes').size().reset_index(name='cantidad')
fig3 = px.line(citas_mes, x='mes', y='cantidad', markers=True, labels={'mes': 'Mes del Año', 'cantidad': 'Total Citas'})
st.plotly_chart(fig3, use_container_width=True)