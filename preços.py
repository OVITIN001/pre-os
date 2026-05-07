import streamlit as st
st.title("Bem-vindo ao calculador de preços para montar um pc 🖥️💵😁")
st.write("preencha os valores dos componetes para calcular o valor total do pc que deseja montar👍🏻")
st.subheader("no final ira aparecer o valor total do pc que deseja montar")

# limite de preço
limite = st.number_input("Digite seu limite de preço 💰")

#preços dos componetes
processador = st.number_input("Valor do Processador👨🏻‍💻")
cooler = st.number_input("Valor do Cooler❄️")
ram = st.number_input("Valor da Memória RAM💾")
fonte = st.number_input("Valor da Fonte🔋")
ssd = st.number_input("Valor do SSD📀")
gabinete = st.number_input("Valor do gabinete🗄️")
teclado = st.number_input("Valor do teclado⌨️")
mouse = st.number_input("Valor do mouse🖲️")
monitor = st.number_input("Valor do monitor🖥️")
fone = st.number_input("Valor do fone🎧")
placa_de_video = st.number_input("Valor da placa de vídeo 🎮")
placa_mãe= st.number_input("Valor da placa mãe 👩🏻‍🍼")

#total
total = (processador + cooler + ram + fonte + ssd + gabinete + teclado + monitor + mouse + fone + placa_de_video)

st.subheader(f"Valor total: R$ {total:.2f}")

if total > limite:
    st.error("⚠️ O valor passou do limite!")
else:
    st.success("✅ O valor está dentro do limite!")

if limite - total <0:
    st.warning(f"⚠️ Você ultrapassou o limite em R$ {limite - total:.2f}!")
else:
    st.info(f"💡 Você ainda tem R$ {limite - total:.2f} para gastar!")