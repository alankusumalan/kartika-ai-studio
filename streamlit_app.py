
# ==========================================
# KARTIKA AI VERSI 0.9
# CREATIVE WEB STUDIO
# ==========================================

import json
import hmac
from datetime import datetime, timezone

import streamlit as st
from groq import Groq


# 1. IDENTITAS APLIKASI
NAMA_APLIKASI = "Kartika AI"
NAMA_DEVELOPER = "Kusuma co"

st.set_page_config(
    page_title="Kartika AI Studio",
    page_icon="💜",
    layout="wide"
)


# 2. MEMBACA API KEY DAN PASSWORD
try:
    api_key = st.secrets["GROQ_API_KEY"]
    app_password = st.secrets["APP_PASSWORD"]
except Exception:
    st.error("Secrets belum dikonfigurasi.")
    st.stop()

if not api_key or not app_password:
    st.error("API key atau password belum diisi.")
    st.stop()


# 3. HALAMAN LOGIN SEDERHANA
st.sidebar.title("💜 Kartika AI")
st.sidebar.caption("Creative Content Studio")

password = st.sidebar.text_input(
    "Password Demo",
    type="password"
)

if not hmac.compare_digest(password, app_password):
    st.title("💜 Selamat datang di Kartika AI")
    st.info("Masukkan password demo pada sidebar.")
    st.stop()


# 4. MENYIAPKAN RIWAYAT SESI
if "konten" not in st.session_state:
    st.session_state.konten = []

if "hasil_terakhir" not in st.session_state:
    st.session_state.hasil_terakhir = None


# 5. MENU NAVIGASI
halaman = st.sidebar.radio(
    "Navigasi",
    [
        "🏠 Dashboard",
        "✨ AI Generator",
        "📚 Content Library",
        "👤 About Developer"
    ]
)

st.sidebar.divider()
st.sidebar.caption("Kartika AI Studio • Version 0.9")


# 6. FUNCTION MEMBUAT KONTEN AI
def buat_konten_ai(jenis, topik, gaya):

    instruksi_jenis = {
        "Ide Konten": (
            "Buat 3 ide konten kreatif. "
            "Berikan judul dan penjelasan singkat."
        ),
        "Caption Instagram": (
            "Buat caption Instagram menarik. "
            "Sertakan pembuka, isi, CTA, "
            "dan 3 hashtag yang relevan."
        ),
        "Skrip Video Pendek": (
            "Buat skrip video sekitar 30 detik. "
            "Gunakan HOOK, ISI, dan CTA."
        )
    }

    prompt = f"""
    Kamu membantu pengguna Kartika AI Studio.

    Jenis konten: {jenis}
    Topik: {topik}
    Gaya bahasa: {gaya}

    Tugas:
    {instruksi_jenis[jenis]}

    Gunakan bahasa Indonesia.
    Buat konten kreatif dan mudah dipahami.
    Hindari mengarang fakta spesifik.
    """

    client = Groq(api_key=api_key)

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "system",
                "content": (
                    "Kamu adalah Kartika AI, "
                    "asisten kreatif profesional."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        max_completion_tokens=800
    )

    jawaban = response.choices[0].message.content

    if not jawaban or not jawaban.strip():
        raise ValueError("AI tidak menghasilkan jawaban.")

    return jawaban.strip()


# ==========================================
# HALAMAN DASHBOARD
# ==========================================

if halaman == "🏠 Dashboard":

    st.title("💜 Kartika AI Studio")
    st.subheader("Create. Imagine. Inspire.")

    st.write(
        "Selamat datang di Kartika AI! "
        "Asisten kreatif yang membantu kamu "
        "mengembangkan ide dan membuat konten."
    )

    st.divider()

    kolom1, kolom2, kolom3 = st.columns(3)

    with kolom1:
        with st.container(border=True):
            st.subheader("💡 Ide Konten")
            st.write("Temukan inspirasi konten baru.")

    with kolom2:
        with st.container(border=True):
            st.subheader("✍️ Caption")
            st.write("Buat caption media sosial.")

    with kolom3:
        with st.container(border=True):
            st.subheader("🎬 Skrip Video")
            st.write("Buat skrip video pendek.")

    st.info(
        "Pilih AI Generator pada sidebar "
        "untuk mulai membuat konten."
    )


# ==========================================
# HALAMAN AI CONTENT GENERATOR
# ==========================================

elif halaman == "✨ AI Generator":

    st.title("✨ AI Content Generator")

    st.write("Buat konten sesuai kebutuhanmu.")

    with st.form("form_generator"):

        jenis = st.selectbox(
            "Jenis Konten",
            [
                "Ide Konten",
                "Caption Instagram",
                "Skrip Video Pendek"
            ]
        )

        topik = st.text_area(
            "Topik Konten",
            placeholder="Contoh: Baju pesta elegan"
        )

        gaya = st.selectbox(
            "Gaya Bahasa",
            ["Profesional", "Santai", "Elegan"]
        )

        tombol = st.form_submit_button(
            "✨ Generate Content",
            type="primary"
        )

    if tombol:

        if not topik.strip():
            st.warning("Topik tidak boleh kosong!")

        else:
            with st.spinner(
                "Kartika AI sedang membuat konten..."
            ):

                try:
                    hasil = buat_konten_ai(
                        jenis,
                        topik.strip(),
                        gaya
                    )

                    konten_baru = {
                        "jenis": jenis,
                        "topik": topik.strip(),
                        "gaya": gaya,
                        "hasil": hasil,
                        "tanggal": datetime.now(
                            timezone.utc
                        ).isoformat()
                    }

                    st.session_state.konten.append(
                        konten_baru
                    )

                    st.session_state.hasil_terakhir = (
                        konten_baru
                    )

                    st.success(
                        "Konten berhasil dibuat!"
                    )

                except Exception as error:
                    st.error(
                        "Gagal membuat konten: "
                        + type(error).__name__
                    )

    # Menampilkan hasil terbaru
    if st.session_state.hasil_terakhir:

        data = st.session_state.hasil_terakhir

        st.divider()
        st.subheader("💜 Hasil Kartika AI")
        st.write(data["hasil"])

        st.download_button(
            "⬇️ Download Konten",
            data=data["hasil"],
            file_name="kartika_ai_konten.txt",
            mime="text/plain"
        )


# ==========================================
# HALAMAN CONTENT LIBRARY
# ==========================================

elif halaman == "📚 Content Library":

    st.title("📚 My Content Library")

    riwayat = st.session_state.konten

    st.metric("Total Konten Sesi Ini", len(riwayat))

    if not riwayat:
        st.info("Belum ada konten pada sesi ini.")

    else:
        for nomor, item in enumerate(
            reversed(riwayat),
            start=1
        ):

            judul = (
                f"{nomor}. {item['jenis']} "
                f"— {item['topik']}"
            )

            with st.expander(judul):
                st.write("Gaya:", item["gaya"])
                st.write(item["hasil"])

        # Backup riwayat ke JSON
        data_json = json.dumps(
            riwayat,
            ensure_ascii=False,
            indent=4
        )

        st.download_button(
            "⬇️ Download Semua Konten (JSON)",
            data=data_json,
            file_name="kartika_ai_library.json",
            mime="application/json"
        )

        if st.button("🗑️ Hapus Riwayat Sesi"):
            st.session_state.konten = []
            st.session_state.hasil_terakhir = None
            st.rerun()


# ==========================================
# HALAMAN ABOUT DEVELOPER
# ==========================================


elif halaman == "👤 About Developer":

    st.title("👤 About Developer")

    st.subheader("Kusuma co")

    st.markdown(
        "**Aspiring AI Engineer | "
        "Python & Generative AI Enthusiast**"
    )

    st.write(
        "Saya adalah calon AI Engineer yang sedang "
        "belajar Python, Large Language Model (LLM), "
        "dan pengembangan aplikasi AI."
    )

    st.write(
        "Saya membangun Kartika AI Studio sebagai "
        "proyek portofolio pribadi untuk menerapkan "
        "integrasi Groq API, prompt engineering, "
        "dan pengembangan antarmuka Streamlit."
    )

    st.info(
        "Kartika AI terus saya kembangkan sebagai "
        "bagian dari perjalanan belajar AI Engineering."
    )

    st.markdown(
        "**Tech Stack:** Python • Streamlit • "
        "Groq API • GPT-OSS • JSON"
    )



# FOOTER
st.divider()
st.caption("💜 Kartika AI Studio • Create. Imagine. Inspire.")
