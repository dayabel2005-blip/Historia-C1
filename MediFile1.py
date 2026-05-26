import streamlit as st
import pandas as pd
from datetime import date

st.set_page_config(
    page_title="Dashboard Médico del Paciente",
    page_icon="🩺",
    layout="wide"
)

st.markdown("""
<style>
.main {
    background-color: #f7f9fc;
}
.card {
    background-color: white;
    padding: 18px;
    border-radius: 14px;
    box-shadow: 0px 2px 8px rgba(0,0,0,0.08);
    margin-bottom: 15px;
}
.title {
    font-size: 30px;
    font-weight: 700;
    color: #1f4e79;
}
.subtitle {
    font-size: 18px;
    color: #555;
}
.alerta {
    background-color: #fff3cd;
    padding: 12px;
    border-radius: 10px;
    border-left: 5px solid #ffc107;
}
</style>
""", unsafe_allow_html=True)

paciente = {
    "Nombre": "Juan Carlos Pérez Ramírez",
    "Edad": 45,
    "Sexo": "Masculino",
    "DNI": "45879632",
    "Tipo de sangre": "O+",
    "Teléfono": "987 654 321",
    "Dirección": "Pucallpa, Ucayali",
    "Seguro": "EsSalud",
    "Médico tratante": "Dra. Mariana Torres"
}

diagnosticos = pd.DataFrame({
    "Fecha": ["2024-02-15", "2024-08-10", "2025-01-20", "2025-05-12"],
    "Diagnóstico": ["Hipertensión arterial", "Gastritis crónica", "Control cardiológico", "Dislipidemia"],
    "Especialidad": ["Cardiología", "Gastroenterología", "Cardiología", "Medicina Interna"],
    "Estado": ["En tratamiento", "Controlado", "Seguimiento", "En tratamiento"]
})

medicamentos = pd.DataFrame({
    "Medicamento": ["Losartán", "Omeprazol", "Atorvastatina"],
    "Dosis": ["50 mg", "20 mg", "20 mg"],
    "Frecuencia": ["1 vez al día", "1 vez al día", "1 vez por la noche"],
    "Indicaciones": ["Tomar por la mañana", "Tomar antes del desayuno", "Tomar después de la cena"]
})

citas = pd.DataFrame({
    "Fecha": ["2025-06-02", "2025-06-15", "2025-07-01"],
    "Especialidad": ["Cardiología", "Laboratorio", "Medicina Interna"],
    "Motivo": ["Control de presión", "Perfil lipídico", "Revisión general"],
    "Estado": ["Pendiente", "Pendiente", "Programada"]
})

examenes = pd.DataFrame({
    "Fecha": ["2024-12-10", "2025-03-18", "2025-05-10"],
    "Examen": ["Hemograma completo", "Perfil lipídico", "Glucosa en ayunas"],
    "Resultado": ["Normal", "Colesterol elevado", "Normal"],
    "Observación": ["Sin alteraciones", "Requiere control alimenticio", "Dentro del rango"]
})

signos_vitales = pd.DataFrame({
    "Fecha": pd.date_range(start="2025-05-01", periods=7, freq="7D"),
    "Presión sistólica": [135, 138, 132, 140, 136, 130, 128],
    "Presión diastólica": [85, 88, 82, 90, 86, 80, 78],
    "Frecuencia cardíaca": [78, 80, 76, 82, 79, 75, 74]
})

alergias = ["Penicilina", "Mariscos"]

st.sidebar.title("🩺 Panel del Paciente")
seccion = st.sidebar.radio(
    "Selecciona una sección:",
    [
        "Resumen general",
        "Historial médico",
        "Medicamentos",
        "Citas médicas",
        "Exámenes",
        "Signos vitales",
        "Observaciones"
    ]
)

st.sidebar.markdown("---")
st.sidebar.info("Dashboard informativo para consulta del historial médico del paciente.")

st.markdown('<div class="title">Dashboard Informativo del Historial Médico</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Consulta organizada del estado clínico, tratamientos y controles del paciente.</div>', unsafe_allow_html=True)
st.markdown("---")

if seccion == "Resumen general":
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Edad", f"{paciente['Edad']} años")
    col2.metric("Tipo de sangre", paciente["Tipo de sangre"])
    col3.metric("Diagnósticos", len(diagnosticos))
    col4.metric("Medicamentos activos", len(medicamentos))

    st.subheader("👤 Datos del paciente")

    col_a, col_b = st.columns(2)

    with col_a:
        st.markdown(f"""
        <div class="card">
        <b>Nombre:</b> {paciente['Nombre']}<br>
        <b>DNI:</b> {paciente['DNI']}<br>
        <b>Sexo:</b> {paciente['Sexo']}<br>
        <b>Teléfono:</b> {paciente['Teléfono']}
        </div>
        """, unsafe_allow_html=True)

    with col_b:
        st.markdown(f"""
        <div class="card">
        <b>Dirección:</b> {paciente['Dirección']}<br>
        <b>Seguro:</b> {paciente['Seguro']}<br>
        <b>Médico tratante:</b> {paciente['Médico tratante']}<br>
        <b>Fecha de consulta:</b> {date.today().strftime('%d/%m/%Y')}
        </div>
        """, unsafe_allow_html=True)

    st.subheader("⚠️ Alertas importantes")
    st.markdown(f"""
    <div class="alerta">
    <b>Alergias registradas:</b> {", ".join(alergias)}<br>
    <b>Nota:</b> Verificar alergias antes de indicar nuevos medicamentos.
    </div>
    """, unsafe_allow_html=True)

elif seccion == "Historial médico":
    st.subheader("📋 Historial de diagnósticos")
    st.dataframe(diagnosticos, use_container_width=True)

    st.subheader("Diagnósticos por especialidad")
    conteo = diagnosticos["Especialidad"].value_counts()
    st.bar_chart(conteo)

elif seccion == "Medicamentos":
    st.subheader("💊 Medicación activa")
    st.dataframe(medicamentos, use_container_width=True)

    st.warning("Recordar que la medicación debe ser supervisada por el médico tratante.")

elif seccion == "Citas médicas":
    st.subheader("📅 Próximas citas médicas")
    st.dataframe(citas, use_container_width=True)

    pendientes = citas[citas["Estado"].isin(["Pendiente", "Programada"])]
    st.metric("Citas pendientes/programadas", len(pendientes))

elif seccion == "Exámenes":
    st.subheader("🧪 Resultados de exámenes")
    st.dataframe(examenes, use_container_width=True)

    st.info("Los resultados deben ser interpretados por un profesional de salud.")

elif seccion == "Signos vitales":
    st.subheader("❤️ Evolución de signos vitales")

    st.write("Presión arterial")
    st.line_chart(
        signos_vitales.set_index("Fecha")[["Presión sistólica", "Presión diastólica"]]
    )

    st.write("Frecuencia cardíaca")
    st.line_chart(
        signos_vitales.set_index("Fecha")[["Frecuencia cardíaca"]]
    )

    st.dataframe(signos_vitales, use_container_width=True)

elif seccion == "Observaciones":
    st.subheader("📝 Observaciones médicas")

    observacion = st.text_area(
        "Registrar observación:",
        placeholder="Ejemplo: Paciente refiere mejoría, continuar tratamiento y control en 30 días."
    )

    if st.button("Guardar observación"):
        if observacion.strip():
            st.success("Observación registrada correctamente.")
            st.write("**Observación ingresada:**")
            st.write(observacion)
        else:
            st.error("Debe ingresar una observación antes de guardar.")

st.markdown("---")
st.caption("Este dashboard es informativo y no reemplaza la evaluación de un profesional médico.")
