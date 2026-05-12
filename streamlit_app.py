import streamlit as st
st.markdown("""
<style>
    p{
        font-size: 30px !important;
    }
    .stApp {
        margin-top:-6rem;
        margin-bottom: 0rem;
    }
        
    div[data-baseweb="select"] input {
        pointer-events: none; 
    }
    div[data-baseweb="select"] {
        height: 70px;
        font-size: 20px !important;
    }
            
    
</style>
""",unsafe_allow_html=True)

st.set_page_config(page_title="Conteo cajas")


st.markdown("""<h1 style=" text-align: center;">Conteo de Cajas</h1>""",unsafe_allow_html=True)
st.divider()


###Empiezan las monedas ###


st.header("Monedas",text_alignment="center")
st.space()
numeros = list(range(101))

e2 = st.selectbox(options=numeros, label="2 Euros: ",index=0, placeholder="", key="2e")*2
e1 = st.selectbox(options=numeros, label="1 Euros: ", placeholder="",key="1e")*1
c50 = st.selectbox(options=numeros, label="50 Céntimos: ",  placeholder="",key="50c")*0.5
c20 = st.selectbox(options=numeros, label="20 Céntimos: ",  placeholder="",key="20c")*0.2
c10 = st.selectbox(options=numeros, label="10 Céntimos: ",  placeholder="",key="10c")*0.1
c5 = st.selectbox(options=numeros, label="5 Céntimos: ",  placeholder="",key="5c")*0.05
c2 = st.selectbox(options=numeros, label="2 Céntimos: ", placeholder="",key="2c")*0.02
c1 = st.selectbox(options=numeros, label="1 Céntimo: ",  placeholder="",key="1c")*0.01


###Empieza los billetes####


st.divider()
st.header("Billetes",text_alignment="center")
st.space()




b50 = st.selectbox(options=numeros, label="50 Euros: ",  placeholder="", key="50b")*50
b20 = st.selectbox(options=numeros, label="20 Euros: ",  placeholder="",key="20b")*20
b10 = st.selectbox(options=numeros, label="10 Euros: ",  placeholder="",key="10b")*10
b5 = st.selectbox(options=numeros, label="5 Euros: ", placeholder="",key="5b")*5

total = e2 + e1 + c50 + c20 + c10 + c5 + c2 + c1 + b50 + b20 + b10 + b5
declarar = total - 100
def reset_cajas():
    limpiar = ["2e","1e","50c","20c","10c","5c","2c","1c","50b","20b", "10b", "5b"]
    for key in limpiar:
        st.session_state[key]=0

st.divider()
st.space()

###Empiezan los botones ###

left, right = st.columns(2)
contar = left.button(label="Contar", type="primary", width="stretch")
reset = right.button(label="Reset", type="secondary",on_click=reset_cajas, width="stretch" )

if contar: 
    st.write(f"El total de la caja es: **{total:.2f}** euros")
    st.write(f"Total a declarar: **{declarar:.2f}** euros")
