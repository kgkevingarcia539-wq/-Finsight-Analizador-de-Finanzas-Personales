import streamlit as st
import pandas as pd
import requests

st.title("💰 Analizador de Gastos con API")

archivo = st.file_uploader(
    "Sube tu archivo CSV",
    type=["csv"]
)

# API gratuita
def obtener_tasa():
    try:
        url = "https://open.er-api.com/v6/latest/USD"
        datos = requests.get(url).json()
        return datos["rates"]["COP"]
    except:
        return 4200

tasa = obtener_tasa()

st.info(f"💱 1 USD = {tasa:,.2f} COP")

if archivo:

    df = pd.read_csv(archivo)

    total = abs(df["monto"].sum())

    total_cop = total * tasa

    col1, col2 = st.columns(2)

    col1.metric(
        "Total Gastado (USD)",
        f"${total:,.2f}"
    )

    col2.metric(
        "Total en COP",
        f"${total_cop:,.0f}"
    )

    st.subheader("Movimientos")

    st.dataframe(df)

    top5 = (
        df.groupby("descripcion")["monto"]
        .sum()
        .abs()
        .sort_values(ascending=False)
        .head(5)
    )

    st.subheader("🏆 Top 5 Comercios")

    st.dataframe(top5)

    csv = df.to_csv(index=False).encode()

    st.download_button(
        "📥 Descargar CSV",
        csv,
        "reporte.csv",
        "text/csv"
    )

else:
    st.warning("Sube un archivo CSV")