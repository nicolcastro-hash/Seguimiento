import streamlit as st
import pandas as pd
from datetime import datetime

DB_FILE = "database.csv"

# ----------------------------------
# CARGA / GUARDADO DE BASE DE DATOS
# ----------------------------------
def load_db():
    try:
        return pd.read_csv(DB_FILE)
    except:
        return pd.DataFrame(columns=[
            "tipo","id","kam","institucion","rut","cierre",
            "presupuesto_bruto","presupuesto_neto",
            "producto","cotizacion","estado","resultado",
            "motivo","neto_postulado","precio_competencia",
            "ganador","orden_compra","comentario","fecha"
        ])

def save_db(df):
    df.to_csv(DB_FILE, index=False)

# -------------------------------
# CONFIG STREAMLIT
# -------------------------------
st.set_page_config(page_title="Gestor", layout="wide")
st.title("📄 Sistema de Gestión")

menu = st.sidebar.selectbox(
    "Menú",
    ["Agregar Compra Ágil", "Ver/Editar Compra Ágil"]
)

df = load_db()

# -----------------------------------------
# MODULO 1: AGREGAR COMPRA ÁGIL
# -----------------------------------------
if menu == "Agregar Compra Ágil":

    st.header("➕ Agregar Compra Ágil")

    col1, col2 = st.columns(2)

    with col1:
        cot_id = st.text_input("Número de Cotización *")

        kam = st.selectbox("KAM *", [
            "Daniela González", "Felipe", "Gastón", "Kevin"
        ])

        institucion = st.text_input("Institución *")

        rut = st.text_input("RUT *")

        producto = st.text_area("Producto")

        presupuesto_bruto = st.number_input(
            "Presupuesto BRUTO ($)",
            min_value=0,
            value=0,
            format="%d"
        )

        # NETO AUTOMÁTICO
        presupuesto_neto = int(presupuesto_bruto * 0.84)
        st.write(f"**Presupuesto NETO (84%):** ${presupuesto_neto:,}".replace(",", "."))

    with col2:
        cierre = st.date_input("Fecha Cierre")

        cotizacion = st.text_input("Código Cotización *")

        estado = st.selectbox("Estado", [
            "Sin empezar", "Perdida", "Dudas",
            "En proceso", "Postulada", "No postulada"
        ])

        resultado = st.selectbox("Resultado", [
            "En espera", "Ganada", "Perdida",
            "Desierta", "Revocada", "Cancelada",
            "Segundo llamado"
        ])

        motivo = st.selectbox("Motivo", [
            "-", "EETT", "Precio", "Ambas",
            "Reputación", "Plazo de entrega",
            "No ofertar el total de los ítems"
        ])

        neto_postulado = st.number_input("P. NETO POSTULADO ($)", min_value=0, format="%d")
        precio_competencia = st.number_input("Precio Competencia BRUTO ($)", min_value=0, format="%d")

        ganador = st.text_input("Ganador")
        orden_compra = st.text_input("Orden de Compra")
        comentario = st.text_area("Comentario")

    if st.button("Guardar Compra Ágil"):
        if cot_id == "" or rut == "" or institucion == "" or kam == "":
            st.error("Debes completar todos los campos obligatorios (*)")
        else:
            nueva_fila = {
                "tipo": "compra_agil",
                "id": cot_id,
                "kam": kam,
                "institucion": institucion,
                "rut": rut,
                "cierre": str(cierre),
                "presupuesto_bruto": presupuesto_bruto,
                "presupuesto_neto": presupuesto_neto,
                "producto": producto,
                "cotizacion": cotizacion,
                "estado": estado,
                "resultado": resultado,
                "motivo": motivo,
                "neto_postulado": neto_postulado,
                "precio_competencia": precio_competencia,
                "ganador": ganador,
                "orden_compra": orden_compra,
                "comentario": comentario,
                "fecha": datetime.now().strftime("%Y-%m-%d %H:%M")
            }

            df = pd.concat([df, pd.DataFrame([nueva_fila])], ignore_index=True)
            save_db(df)
            st.success("Compra Ágil guardada correctamente.")

# -----------------------------------------
# MODULO 2: VER / EDITAR COMPRA ÁGIL
# -----------------------------------------
if menu == "Ver/Editar Compra Ágil":

    st.header("📊 Compras Ágiles registradas")

    df_agil = df[df["tipo"] == "compra_agil"].copy()

    st.dataframe(df_agil, use_container_width=True)

    st.subheader("✏️ Editar Compra Ágil")

    editar_id = st.text_input("ID de cotización a editar")

    if editar_id in df_agil["id"].values:
        registro = df_agil[df_agil["id"] == editar_id].iloc[0]

        col1, col2 = st.columns(2)

        with col1:
            nuevo_kam = st.selectbox("KAM", [
                "Daniela González", "Felipe", "Gastón", "Kevin"
            ], index=["Daniela González", "Felipe", "Gastón", "Kevin"].index(registro["kam"]))

            nueva_institucion = st.text_input("Institución", registro["institucion"])
            nuevo_rut = st.text_input("RUT", registro["rut"])
            nuevo_producto = st.text_area("Producto", registro["producto"])

            nuevo_presupuesto_bruto = st.number_input(
                "Presupuesto BRUTO ($)",
                min_value=0,
                value=int(registro["presupuesto_bruto"]),
                format="%d"
            )
            nuevo_presupuesto_neto = int(nuevo_presupuesto_bruto * 0.84)
            st.write(f"Presupuesto NETO actualizado: ${nuevo_presupuesto_neto:,}".replace(",", "."))

        with col2:
            nueva_cot = st.text_input("Cotización", registro["cotizacion"])
            nuevo_estado = st.selectbox("Estado", [
                "Sin empezar", "Perdida", "Dudas",
                "En proceso", "Postulada", "No postulada"
            ], index=[
                "Sin empezar", "Perdida", "Dudas",
                "En proceso", "Postulada", "No postulada"
            ].index(registro["estado"]))

            nuevo_resultado = st.selectbox("Resultado", [
                "En espera", "Ganada", "Perdida",
                "Desierta", "Revocada", "Cancelada",
                "Segundo llamado"
            ], index=[
                "En espera", "Ganada", "Perdida",
                "Desierta", "Revocada", "Cancelada",
                "Segundo llamado"
            ].index(registro["resultado"]))

            nueva_motivo = st.selectbox("Motivo", [
                "-", "EETT", "Precio", "Ambas",
                "Reputación", "Plazo de entrega",
                "No ofertar el total de los ítems"
            ], index=[
                "-", "EETT", "Precio", "Ambas",
                "Reputación", "Plazo de entrega",
                "No ofertar el total de los ítems"
            ].index(registro["motivo"]))

            nuevo_neto_postulado = st.number_input("P. NETO POSTULADO", value=int(registro["neto_postulado"]))
            nuevo_competencia = st.number_input("Precio Competencia BRUTO", value=int(registro["precio_competencia"]))
            nuevo_ganador = st.text_input("Ganador", registro["ganador"])
            nuevo_oc = st.text_input("Orden de Compra", registro["orden_compra"])
            nuevo_coment = st.text_area("Comentario", registro["comentario"])

        if st.button("Guardar cambios"):
            df.loc[df["id"] == editar_id, ["kam","institucion","rut","producto",
                                           "presupuesto_bruto","presupuesto_neto",
                                           "cotizacion","estado","resultado",
                                           "motivo","neto_postulado",
                                           "precio_competencia","ganador",
                                           "orden_compra","comentario"]] = [
                nuevo_kam, nueva_institucion, nuevo_rut, nuevo_producto,
                nuevo_presupuesto_bruto, nuevo_presupuesto_neto,
                nueva_cot, nuevo_estado, nuevo_resultado,
                nueva_motivo, nuevo_neto_postulado,
                nuevo_competencia, nuevo_ganador,
                nuevo_oc, nuevo_coment
            ]

            save_db(df)
            st.success("Registro actualizado correctamente.")
    else:
        if editar_id != "":
            st.warning("ID no encontrado.")
