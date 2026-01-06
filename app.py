import streamlit as st
import simpy
import random
import pandas as pd
import matplotlib.pyplot as plt

# ===================== PAGE =====================
st.set_page_config(page_title="TA14 Call Center", layout="centered")

st.markdown("""
<style>
.block-container {max-width:900px; margin:auto;}
.card {
background:#161b22; padding:18px; border-radius:16px;
box-shadow:0 0 20px rgba(0,255,255,.12); margin-bottom:1rem;
}
</style>
""", unsafe_allow_html=True)

st.title("📞 Simulasi Antrean Call Center Asuransi Y")
st.markdown("**Universitas Bale Bandung — Ardi Kamal Karima | 301230023 | 5C**")

# ===================== SIDEBAR =====================
st.sidebar.header("Kontrol Simulasi")
A = st.sidebar.slider("Jumlah Agen Skenario A",5,20,10)
B = st.sidebar.slider("Jumlah Agen Skenario B",5,20,15)

SIM_TIME=480
ARRIVAL_RATE=1
SERVICE_RATE=1/6

# ===================== MODEL =====================
def customer(env, server, rec):
    arr=env.now
    with server.request() as req:
        yield req
        stt=env.now
        wait=stt-arr
        srv=random.expovariate(SERVICE_RATE)
        yield env.timeout(srv)
        rec.append({"Wait":wait,"System":env.now-arr})

def gen(env, server, rec):
    while True:
        env.process(customer(env,server,rec))
        yield env.timeout(random.expovariate(ARRIVAL_RATE))

def run(cap):
    random.seed(42)
    env=simpy.Environment()
    server=simpy.Resource(env,capacity=cap)
    rec=[]
    env.process(gen(env,server,rec))
    env.run(until=SIM_TIME)
    return pd.DataFrame(rec)

# ===================== RUN =====================
if st.sidebar.button("▶️ Jalankan Simulasi"):
    dfA=run(A)
    dfB=run(B)

    col1,col2=st.columns(2)
    with col1:
        st.subheader(f"Skenario A ({A} Agen)")
        st.metric("Rata-rata Wait",f"{dfA['Wait'].mean():.2f} menit")
        st.metric("Max Wait",f"{dfA['Wait'].max():.2f} menit")
        fig,ax=plt.subplots()
        ax.hist(dfA['Wait'],bins=25)
        st.pyplot(fig,use_container_width=True)

    with col2:
        st.subheader(f"Skenario B ({B} Agen)")
        st.metric("Rata-rata Wait",f"{dfB['Wait'].mean():.2f} menit")
        st.metric("Max Wait",f"{dfB['Wait'].max():.2f} menit")
        fig,ax=plt.subplots()
        ax.hist(dfB['Wait'],bins=25)
        st.pyplot(fig,use_container_width=True)

    st.subheader("📊 Perbandingan Total Waktu Sistem")
    fig,ax=plt.subplots()
    ax.hist(dfA['System'],bins=25,alpha=.6,label='A')
    ax.hist(dfB['System'],bins=25,alpha=.6,label='B')
    ax.legend()
    st.pyplot(fig,use_container_width=True)

    # ===================== DESKRIPSI HASIL =====================
    st.markdown("### 🧾 Interpretasi Hasil Simulasi")

    avgA,avgB=dfA['Wait'].mean(),dfB['Wait'].mean()
    maxA,maxB=dfA['Wait'].max(),dfB['Wait'].max()
    sysA,sysB=dfA['System'].mean(),dfB['System'].mean()

    st.markdown(f"""
Pada **skenario A dengan {A} agen**, sistem melayani sekitar **{len(dfA)} panggilan**
dalam 8 jam kerja. Rata-rata waktu tunggu nasabah adalah **{avgA:.2f} menit**
dengan maksimum **{maxA:.2f} menit**, sedangkan rata-rata total waktu di sistem
sekitar **{sysA:.2f} menit**.

Pada **skenario B dengan {B} agen**, sistem melayani sekitar **{len(dfB)} panggilan**
dengan rata-rata waktu tunggu lebih rendah yaitu **{avgB:.2f} menit** dan maksimum
**{maxB:.2f} menit**. Rata-rata total waktu di sistem sekitar **{sysB:.2f} menit**.

Hasil simulasi ini menunjukkan bahwa **penambahan jumlah agen secara nyata menurunkan waktu tunggu
dan mempercepat alur pelayanan**, sehingga skenario dengan agen lebih banyak memberikan kualitas
layanan yang lebih baik bagi nasabah.
""")
