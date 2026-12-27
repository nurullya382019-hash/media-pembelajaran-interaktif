import streamlit as st
st.set_page_config(page_title="Ayo Ceritakan Kembali!",page_icon="📚",layout="centered")
titles=["Ayo Ceritakan Kembali!","Tujuan Belajar","Mengenal Teks Narasi","Jenis Teks Narasi","Urutkan Langkah","Malin Kundang","Poin-Poin Penting","Latihan Mandiri","Tips Berbicara","Refleksi"]
colors=["#193a5c","#fac49c","#9acdd9","#b8a5c9","#c7dba8","#dda3a3","#9db9d9","#5d93d5","#96d1d9","#ffd2aa"]
if "page" not in st.session_state:st.session_state.page=0
def go(i):
 st.session_state.page=max(0,min(9,i));st.rerun()
n=st.session_state.page
# Pengaturan warna khusus halaman sampul
# PERBAIKAN WARNA KARTU DAN TEKS
st.markdown("""
<style>

/* Kotak informasi */
div[data-testid="stAlert"] {
    background-color: #FFFFFF !important;
    border: 2px solid #138A86 !important;
    border-radius: 12px !important;
}

/* Tulisan dalam kotak informasi */
div[data-testid="stAlert"] p,
div[data-testid="stAlert"] strong,
div[data-testid="stAlert"] li {
    color: #193A5C !important;
}

/* Kartu materi */
div[data-testid="stExpander"] {
    background-color: #FFFDF8 !important;
    border: 2px solid #138A86 !important;
    border-radius: 14px !important;
}

/* Judul kartu */
div[data-testid="stExpander"] summary,
div[data-testid="stExpander"] summary *,
div[data-testid="stExpander"] summary p {
    color: #193A5C !important;
}

/* Isi kartu */
div[data-testid="stExpanderDetails"],
div[data-testid="stExpanderDetails"] p {
    color: #193A5C !important;
    background-color: #FFFDF8 !important;
}

/* Warna teks input */
.stTextInput input,
.stTextArea textarea {
    color: #193A5C !important;
    background-color: #FFFFFF !important;
}

/* Tulisan tombol */
.stButton button,
.stButton button p {
    color: #FFFFFF !important;
}

</style>
""", unsafe_allow_html=True)
if n == 0:
    st.markdown("""
    <style>

    /* Tulisan pada latar biru tua */
    .stApp [data-testid="stMarkdownContainer"] h3,
    .stApp [data-testid="stMarkdownContainer"] p {
        color: #FFFFFF !important;
    }

    /* Tulisan keterangan penyusun */
    .stApp [data-testid="stCaptionContainer"] p {
        color: #FFE6A7 !important;
    }

    /* Judul pada kartu putih */
    .stApp [data-testid="stMarkdownContainer"] h1 {
        color: #193A5C !important;
    }

    /* Tulisan tombol */
    .stButton button p {
        color: #FFFFFF !important;
    }

    </style>
    """, unsafe_allow_html=True)
st.markdown("""
<style>

/* Warna tulisan utama */
.stApp p,
.stApp label,
.stApp li,
.stApp h1,
.stApp h2,
.stApp h3 {
    color: #193A5C;
}

/* Kartu materi */
[data-testid="stExpander"] {
    background-color: #FFFDF8 !important;
    border: 2px solid #138A86 !important;
    border-radius: 14px !important;
}

/* Tulisan dalam kartu */
[data-testid="stExpander"] p,
[data-testid="stExpander"] label,
[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary * {
    color: #193A5C !important;
}

/* Bagian isi kartu */
[data-testid="stExpanderDetails"] {
    background-color: #FFFDF8 !important;
    color: #193A5C !important;
}

/* Tombol interaktif */
.stButton button {
    background-color: #138A86 !important;
    color: #FFFFFF !important;
    border-radius: 12px !important;
}

.stButton button p {
    color: #FFFFFF !important;
}

/* Kotak informasi */
[data-testid="stAlert"] p {
    color: #193A5C !important;
}

</style>
""", unsafe_allow_html=True)
st.markdown("<style>.stApp{background:"+colors[n]+"}.block-container{max-width:900px;padding-top:2rem}.stButton button{background:#138a86;color:white;border-radius:13px;min-height:46px;font-weight:bold}.stButton button:hover{background:#0e6c68;color:white}[data-testid=stExpander]{background:#fffdf8;border-radius:15px}[data-testid=stSidebar]{background:#f2f8f9}</style>",unsafe_allow_html=True)
st.markdown("<div style='background:#ffffffed;border-radius:18px;padding:22px;color:#193a5c;box-shadow:0 5px 0 #193a5c22'><small><b>BAHASA INDONESIA • KELAS IV FASE B • "+str(n+1)+"/10</b></small><h1 style='color:#193a5c;margin:8px 0'>"+titles[n]+"</h1></div>",unsafe_allow_html=True)
st.write("")
with st.sidebar:
 st.header("📚 Menu Belajar")
 for i,t in enumerate(titles):
  if st.button(str(i+1)+". "+t,key="menu"+str(i),use_container_width=True):go(i)
   # PERBAIKAN WARNA KARTU DAN TEKS
st.markdown("""
<style>

/* Kotak informasi */
div[data-testid="stAlert"] {
    background-color: #FFFFFF !important;
    border: 2px solid #138A86 !important;
    border-radius: 12px !important;
}

/* Tulisan dalam kotak informasi */
div[data-testid="stAlert"] p,
div[data-testid="stAlert"] strong,
div[data-testid="stAlert"] li {
    color: #193A5C !important;
}

/* Kartu materi */
div[data-testid="stExpander"] {
    background-color: #FFFDF8 !important;
    border: 2px solid #138A86 !important;
    border-radius: 14px !important;
}

/* Judul kartu */
div[data-testid="stExpander"] summary,
div[data-testid="stExpander"] summary *,
div[data-testid="stExpander"] summary p {
    color: #193A5C !important;
}

/* Isi kartu */
div[data-testid="stExpanderDetails"],
div[data-testid="stExpanderDetails"] p {
    color: #193A5C !important;
    background-color: #FFFDF8 !important;
}

/* Warna teks input */
.stTextInput input,
.stTextArea textarea {
    color: #193A5C !important;
    background-color: #FFFFFF !important;
}

/* Tulisan tombol */
.stButton button,
.stButton button p {
    color: #FFFFFF !important;
}

</style>
""", unsafe_allow_html=True)
if n==0:
 st.subheader("🌟 Selamat datang, Pencerita Hebat!")
 st.write("Mari belajar memahami teks narasi dan menceritakan kembali cerita dengan runtut dan menarik.")
 st.caption("Disusun oleh: Almas Husna Choirunnisa")
 if st.button("🚀 Mulai Belajar"):go(1)
elif n==1:
 for a,b in [("Tujuan 1","Memahami isi cerita yang dibaca atau didengar."),("Tujuan 2","Menggunakan kata-kata yang tepat dan menarik.")]:
  with st.expander("🎯 "+a):st.info(b)
elif n==2:
 st.info("Teks narasi adalah cerita yang menceritakan suatu peristiwa. Klik lima unsur berikut!")
 for a,b in [("Tokoh","Pelaku dalam cerita. Contoh: Malin Kundang dan Ibunya."),("Waktu","Kapan peristiwa terjadi. Contoh: Pada zaman dahulu."),("Tempat","Lokasi cerita. Contoh: Desa Pesisir."),("Peristiwa","Kejadian penting. Contoh: Malin merantau lalu tidak mengakui Ibunya."),("Alur Cerita","Urutan kejadian dari awal, tengah, hingga akhir.")]:
  with st.expander("📖 "+a):st.write(b)
elif n==3:
 a,b=st.columns(2)
 a.info("**Narasi Fiksi**: Dongeng, legenda, cerita rakyat.")
 b.info("**Narasi Nonfiksi**: Sejarah dan biografi.")
 st.subheader("🎯 Tebak Cepat!")
 st.write("Kisah Malin Kundang termasuk jenis teks narasi apa?")
 answer=st.radio("Pilih jawaban",["Narasi Fiksi","Narasi Nonfiksi"],index=None)
 if st.button("Periksa Jawaban"):
  if answer is None:st.warning("Pilih jawaban terlebih dahulu.")
  elif answer=="Narasi Fiksi":st.success("Benar! Malin Kundang merupakan legenda atau cerita rakyat.")
  else:st.error("Belum tepat. Narasi nonfiksi adalah kisah nyata. Coba lagi!")
elif n==4:
 st.write("Urutkan langkah dengan memilih nomor yang benar.")
 steps=["Baca dan dengarkan dengan cermat.","Pahami tokoh, tempat, waktu, dan kejadian utama.","Catat poin-poin penting dalam teks.","Ceritakan kembali dengan runtut dan jelas."]
 answers={}
 for i in [2,0,3,1]:answers[i]=st.selectbox(steps[i],["Pilih nomor",1,2,3,4],key="step"+str(i))
 if st.button("Periksa Urutan"):
  if any(x=="Pilih nomor" for x in answers.values()):st.warning("Isi semua nomor terlebih dahulu.")
  elif all(answers[i]==i+1 for i in range(4)):st.success("Hebat! Urutannya benar.")
  else:st.error("Belum tepat. Coba lagi!")
elif n==5:
 st.info("Pada zaman dahulu, hiduplah seorang pemuda bernama Malin Kundang yang tinggal bersama Ibunya di Desa Pesisir. Karena ingin mengubah nasib, Malin pergi merantau ke kota. Bertahun-tahun kemudian, ia menjadi kaya raya dan menikah dengan seorang wanita cantik. Namun ketika kembali ke desanya, Malin tidak mengakui Ibunya yang miskin dan tua. Sang Ibu yang terluka hatinya berdoa agar Malin diberi pelajaran. Doanya terkabul, dan Malin berubah menjadi batu setelah terkena kutukan. Hingga kini, batu itu dikenal sebagai Batu Malin Kundang.")
 for a,b in [("Waktu","Pada zaman dahulu"),("Tokoh","Malin Kundang dan Ibunya"),("Tempat","Desa Pesisir"),("Kejadian","Malin tidak mengakui Ibunya hingga berubah menjadi batu")]:
  with st.expander("🔎 Sorot "+a):st.write(b)
elif n==6:
 for a,b in [("Tokoh Utama","Malin dan Ibunya."),("Tempat","Desa Pesisir."),("Waktu","Zaman dahulu."),("Kejadian Utama","Anak durhaka berubah menjadi batu karena kutukan ibunya.")]:
  with st.expander("Buka "+a):st.write(b)
 st.success("Pesan moral: Pentingnya berbakti kepada orang tua.")
elif n==7:
 st.write("Ceritakan kembali kisah Malin Kundang dengan poin-poin yang telah dicatat.")
 st.text_area("✍️ Tuliskan ceritamu",height=180,key="story")
 with st.expander("Lihat Contoh Jawaban"):
  st.write("Dulu, ada seorang anak bernama Malin yang pergi merantau. Ketika sudah kaya, ia lupa dengan Ibunya. Ketika Ibunya datang menemuinya, Malin marah dan mengusir Ibunya. Karena durhaka, Malin dikutuk oleh Ibunya menjadi batu.")
 st.caption("Jawaban hanya tersimpan selama sesi browser, belum dikirim ke guru.")
elif n==8:
 st.write("Centang setelah mempraktikkan setiap tips.")
 tips=["Gunakan bahasa yang mudah dipahami.","Utarakan dengan jelas dan lantang.","Gunakan intonasi yang sesuai."]
 for i,t in enumerate(tips):st.checkbox("✅ "+t,key="tip"+str(i))
 count=sum(bool(st.session_state.get("tip"+str(i),False)) for i in range(3))
 st.progress(count/3,text=str(count)+" dari 3 tips dipraktikkan")
else:
 questions=["Apa saja yang sudah kalian pelajari hari ini?","Apa yang paling kalian sukai dari kegiatan hari ini?","Bagian mana yang menurutmu paling sulit?","Apa yang ingin kalian pelajari lagi tentang teks narasi?"]
 for i,q in enumerate(questions):
  with st.expander("💌 Kartu "+str(i+1)):st.text_area(q,key="ref"+str(i))
 if st.button("↺ Kembali ke Awal"):go(0)
st.divider()
a,b=st.columns(2)
with a:
 if n>0 and st.button("◀ Sebelumnya"):go(n-1)
with b:
 if n<9 and st.button("Berikutnya ▶"):go(n+1)
