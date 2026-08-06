import streamlit as st

#------------------------------SIDEBAR
st.sidebar.title("Style Speed Locadora")

carros = ["Porche GT3","Bugatti Veyron","Ferrari F8","Lamborghini Veneno"]

carro = st.sidebar.selectbox("Escolha seu carro", carros)

#-----------------------------BODY
st.title("Style Speed Locadora")
st.image(f"{carro}.png")
st.write(f"Você alugou o {carro}")

dias = st.text_input(f"Quantos dias você ficou com o {carro}?")
km = st.text_input(f"Quantos km você rodou com o {carro}?")

if carro == "Porche GT3":
    diaria = 25000

elif carro == "Bugatti Veyron":
    diaria = 25000

elif carro == "Ferrari F8":
    diaria = 750000

elif carro == "Lamborghini Veneno":
    diaria = 6000000

if st.button("Calcular"):
    dias = int(dias)
    km = float(km)

    total = (diaria * dias) + (km * 100)

    st.warning(f"Você alugou o {carro} por dias e rodou {km} km. O total a pagar é R${total}.")
