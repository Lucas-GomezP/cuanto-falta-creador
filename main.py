import streamlit as st

st.set_page_config(
  page_title="CUANTO FALTA - Creador",
  page_icon="🧾",
)

st.title("⏳ CUANTO FALTA - Creador")
st.text("Esta es una app muy sencilla para crear los archivos markdown que se usan como contendio en la app CUANTO FALTA!.")
i1, i2, i3 = st.columns(3)
with i1:
  st.text("Si deseas saber mas de la app, puedes visitarla en:")
  st.link_button("🌐 CUANTO FALTA - APP", "https://cuanto-falta-nine.vercel.app")
with i2:
  st.text("Para ver el repositorio de la app, puedes visitarla en:")
  st.link_button("🐱‍👤 CUANTO FALTA - REPOSITORIO", "https://github.com/Lucas-GomezP/cuanto-falta")
with i3:
  st.text("Mi instagram personal:")
  st.link_button("📷 INSTAGRAM", "https://www.instagram.com/lucas.gomezp?igsh=NWg0YzVkdXJ3OW5i")
st.markdown("---")

# ---
# titulo: "One Piece - Temporada 2"
# anio: 2026
# mes: 4
# dia: 5
# hora: 0
# minuto: 0
# segundo: 0
# descripcion: "El regresode los mugis."
# ---
# Tras un breve receso, la serie regresa con un formato estacional, prometiendo una animación mejorada y un ritmo más rápido al adaptarse a la tierra de los gigantes.

titulo = st.text_input("Título")
f1, f2, f3 = st.columns(3)
with f1:
  anio = st.number_input("Año", min_value=2026, max_value=3000, value=2026)
with f2:
  mes = st.number_input("Mes", min_value=1, max_value=12, value=4)
with f3:
  dia = st.number_input("Día", min_value=1, max_value=31, value=5)
h1, h2, h3 = st.columns(3)
with h1:
  hora = st.number_input("Hora", min_value=0, max_value=23, value=0)
with h2:
  minuto = st.number_input("Minuto", min_value=0, max_value=59, value=0)
with h3:
  segundo = st.number_input("Segundo", min_value=0, max_value=59, value=0)
descripcion = st.text_input("Descripción")
contenido = st.text_area("Contenido")

st.markdown("---")

# Validación de campos
campos_completos = (
  titulo.strip() != "" and
  descripcion.strip() != "" and
  contenido.strip() != ""
)

if not campos_completos:
  st.warning("Completa todos los campos para habilitar la descarga.")
else:
  md_content = f"""---
titulo: "{titulo}"
anio: {anio}
mes: {mes}
dia: {dia}
hora: {hora}
minuto: {minuto}
segundo: {segundo}
descripcion: "{descripcion}"
---

{contenido}
"""

  st.download_button(
    label="Descargar el archivo",
    data=md_content,
    file_name=f"{titulo}.md",
    mime="text/markdown",
    width="stretch",
  )