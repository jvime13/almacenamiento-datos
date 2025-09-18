import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Comparación de Almacenamiento", layout="centered")

st.title("📊 Comparación de Tecnologías de Almacenamiento")

# ============================
# 1. Datos base
# ============================
data = {
    "Tecnología": ["HDD", "SSD", "Cinta", "Nube"],
    "Velocidad Lectura (MB/s)": [150, 2500, 300, 300],
    "Velocidad Escritura (MB/s)": [130, 2000, 250, 250],
    "Costo por GB (USD)": [0.025, 0.10, 0.007, 0.02],
    "Fiabilidad (1-5)": [3, 4, 5, 4],
    "Seguridad (1-5)": [3, 4, 2, 5],
    "Escalabilidad (1-5)": [3, 4, 2, 5]
}
df = pd.DataFrame(data)

st.subheader("📋 Tabla Comparativa")
st.dataframe(df, use_container_width=True)

# ============================
# 2. Gráfico de barras – Velocidades
# ============================
st.subheader("⚡ Velocidad de Lectura por Tecnología")
fig, ax = plt.subplots()
ax.bar(df["Tecnología"], df["Velocidad Lectura (MB/s)"])
ax.set_ylabel("MB/s")
st.pyplot(fig)

# ============================
# 3. Gráfico de barras – Coste
# ============================
st.subheader("💰 Costo por GB")
fig2, ax2 = plt.subplots()
ax2.bar(df["Tecnología"], df["Costo por GB (USD)"])
ax2.set_ylabel("USD por GB")
st.pyplot(fig2)

st.success("✅ Versión inicial cargada. La app ya compara velocidades y costos.")
