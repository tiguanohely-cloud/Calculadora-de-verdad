import streamlit as st
import pandas as pd
from itertools import product

st.set_page_config(page_title="Tabla de Verdad", layout="centered")

# --------- ESTILO ---------
st.markdown("""
    <style>
    .stApp {
        background-color: #e6ccff;
    }
    h1 {
        color: black;
        text-align: center;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown("<h1>Tabla de Verdad (Binaria)</h1>", unsafe_allow_html=True)

# --------- SELECCIÓN DE VARIABLES ---------
num_vars = st.selectbox("¿Cuántas variables deseas usar?", [1, 2, 3])
variables_disponibles = ["p", "q", "r"][:num_vars]

# --------- ESTADO ---------
if "expr" not in st.session_state:
    st.session_state.expr = ""

# --------- FUNCIONES ---------
def agregar(valor):
    st.session_state.expr += valor

def limpiar():
    st.session_state.expr = ""

# --------- BOTONES ---------
col1, col2, col3 = st.columns(3)

with col1:
    for var in variables_disponibles:
        st.button(var, on_click=agregar, args=(var,))

with col2:
    st.button("∧", on_click=agregar, args=(" ∧ ",))
    st.button("∨", on_click=agregar, args=(" ∨ ",))

with col3:
    st.button("¬", on_click=agregar, args=(" ¬ ",))
    st.button("→", on_click=agregar, args=(" → ",))
    st.button("(", on_click=agregar, args=("(",))
    st.button(")", on_click=agregar, args=(")",))

# --------- ACCIONES ---------
colA, colB = st.columns(2)

with colA:
    st.button("Limpiar", on_click=limpiar)

with colB:
    generar = st.button("Generar tabla")

# --------- MOSTRAR EXPRESIÓN ---------
st.text_input("Expresión:", st.session_state.expr, disabled=True)

# --------- CONVERSIÓN DE SÍMBOLOS ---------
def convertir(expr):
    expr = expr.replace("∧", "and")
    expr = expr.replace("∨", "or")
    expr = expr.replace("¬", "not")
    
    # implicación: p → q  ≡ (not p) or q
    if "→" in expr:
        partes = expr.split("→")
        if len(partes) == 2:
            expr = f"(not ({partes[0]})) or ({partes[1]})"
    return expr

# --------- TABLA ---------
def tabla(expr, variables):
    expr = convertir(expr)

    datos = []
    for valores in product([0,1], repeat=len(variables)):
        contexto = dict(zip(variables, valores))

        try:
            r = eval(expr, {}, contexto)
            r = int(bool(r))
        except:
            r = 0

        datos.append(list(valores) + [r])

    columnas = variables + ["R"]
    return pd.DataFrame(datos, columns=columnas)

# --------- GENERAR ---------
if generar and st.session_state.expr != "":
    df = tabla(st.session_state.expr, variables_disponibles)
    st.dataframe(df, use_container_width=True)