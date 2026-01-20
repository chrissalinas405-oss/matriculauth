import streamlit as st
import pandas as pd
from datetime import datetime

# 1. Configuración de la página
st.set_page_config(page_title="Matrícula UTH", layout="wide")

# 2. Estilo personalizado Verde Musgo y Blanco
st.markdown("""
    <style>
    .main { background-color: #ffffff; }
    .stHeader { background-color: #2e4d23; color: white; padding: 20px; border-radius: 10px; text-align: center; }
    h1 { color: white !important; }
    .stButton>button { background-color: #2e4d23; color: white; border-radius: 5px; width: 100%; }
    .stButton>button:hover { background-color: #3d662f; color: white; border: 1px solid white; }
    </style>
    """, unsafe_allow_html=True)

# 3. Encabezado con Logo y Título
# Reemplaza 'logo_uth.png' con la ruta de tu imagen o una URL
col1, col2, col3 = st.columns([1, 2, 1])
with col2:

    
    st.markdown('<div class="stHeader"><h1>SISTEMA DE MATRÍCULA UTH</h1><p></p></div>', unsafe_allow_html=True)

# 4. Inicializar estado de la sesión para guardar datos
if 'db_matricula' not in st.session_state:
    st.session_state.db_matricula = []

# 5. Formulario de Registro
st.subheader("📝 Registro de Asignatura")
with st.form("form_registro", clear_on_submit=True):
    col_a, col_b = st.columns(2)
    
    with col_a:
        nombre = st.text_input("Nombre de la asignatura")
        codigo = st.text_input("Código de la asignatura")
        maestro = st.text_input("Nombre del Maestro")
        campus = st.selectbox("Campus", ["San Pedro Sula", "Tegucigalpa", "La Ceiba", "Choluteca", "Roatán", "Santa Barbara"])
        
    with col_b:
        fecha_reg = st.date_input("Fecha de Registro", datetime.now())
        h_inicio = st.time_input("Hora de Inicio")
        h_final = st.time_input("Hora Final")
        aula = st.text_input("Aula")

    submit = st.form_submit_button("Matricular Asignatura")

# 6. Lógica de guardado
if submit:
    nuevo_registro = {
        "Asignatura": nombre,
        "Código": codigo,
        "Fecha": fecha_reg.strftime("%d/%m/%Y"),
        "Hora Inicio": h_inicio.strftime("%H:%M"),
        "Hora Final": h_final.strftime("%H:%M"),
        "Aula": aula,
        "Maestro": maestro,
        "Campus": campus
    }
    st.session_state.db_matricula.append(nuevo_registro)
    st.success("¡Asignatura registrada con éxito!")

# 7. Reporte en Tabla con Pandas
if st.session_state.db_matricula:
    st.markdown("---")
    st.subheader("📊 Reporte de Asignaturas Matriculadas")
    
    df = pd.DataFrame(st.session_state.db_matricula)
    
    # Ordenar por Campus
    df = df.sort_values(by="Campus")
    
    # Mostrar tabla con estilo
    st.dataframe(df, use_container_width=True)
    
    # Botón para descargar CSV
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Descargar Reporte (CSV)",
        data=csv,
        file_name="matricula_uth.csv",
        mime="text/csv",
    )
else:
    st.info("Aún no hay asignaturas registradas.")