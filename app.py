import streamlit as st
st.title("Mi primera aplicacion en Python")
st.sidebar.title("Parámetros")
valor = st.number_input("Ingrese un valor")
lista = list(range(int(valor)))
st.write(lista)

import Funciones as fun
st.title("Aplicacion de Funciones")
capital = st.number_input("Ingrese el capital:",100,10000,1000)
tiempo = st.number_input("Ingrese el tiempo:",value=12)
tasa = st.number_input("Ingrese la tasade interes:",value=0.05)
interes = fun.interes_simple(capital_inicial=capital,tiempo_meses=tiempo,tasa_interes=tasa)
st.write("El interes simple es:",int(interes))




