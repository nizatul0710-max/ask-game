import streamlit as st

# Tajuk App
st.title("🤖 Siapa Saya Dalam Dunia ASK")
st.subheader("Game Orientasi — Chat Tanya & Jawab (YA / TIDAK)")

# Bilangan peserta default
n = 15

# Senarai peserta
peserta_list = [f"Peserta {i+1}" for i in range(n)]

# Simpan status peserta
if "status" not in st.session_state or len(st.session_state.status) != n:
    st.session_state.status = ["❌"] * n

# Simpan chat (soalan & jawapan)
if "chat" not in st.session_state:
    st.session_state.chat = []

st.write("""
💬 Setiap peserta boleh tanya sebarang soalan berkaitan kad mereka.  
Rakan lain boleh jawab YA atau TIDAK.  
Bila dah yakin dengan jawapan sebenar, tekan Complete ✅
""")

st.markdown("---")

# 🗨️ Chat Bahagian
st.markdown("### 💬 Chat Peserta")

col1, col2 = st.columns([2, 1])

# Ruang input soalan/jawapan
with col1:
    penghantar = st.selectbox("Pilih peserta:", peserta_list)
    mesej = st.text_input("Tulis soalan atau jawapan (contoh: Saya komputer ke?)", key="chat_input")
with col2:
    if st.button("Hantar"):
        if mesej.strip():
            st.session_state.chat.append(f"{penghantar}: {mesej}")
            st.experimental_rerun()

# Papar semua mesej chat
st.markdown("#### 🗨️ Ruang Sembang")
for msg in st.session_state.chat:
    st.write(msg)

st.markdown("---")

# 📋 Status Peserta
st.markdown("### 📋 Status Peserta")
for i in range(n):
    col1, col2 = st.columns([3, 1])
    with col1:
        st.write(f"{peserta_list[i]}: {st.session_state.status[i]}")
    with col2:
        if st.session_state.status[i] != "✅":
            if st.button(f"Complete {i+1}", key=f"btn{i}"):
                st.session_state.status[i] = "✅"
                st.success(f"{peserta_list[i]} telah Complete!")

st.markdown("---")

# 🎉 Tamat Permainan
if all(s == "✅" for s in st.session_state.status):
    st.balloons()
    st.success("🎉 Semua peserta telah Complete! Sistem berjaya ✅")
else:

    st.info("Masih ada peserta yang belum Complete.")
