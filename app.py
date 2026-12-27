import streamlit as st
from pathlib import Path
st.set_page_config(page_title='Ayo Ceritakan Kembali!',page_icon='📚',layout='wide',initial_sidebar_state='collapsed')
T=['Ayo Ceritakan Kembali!','Apa yang Akan Kita Pelajari Hari Ini?','Mengenal Teks Narasi','Jenis Teks Narasi','Langkah-Langkah Menceritakan Kembali','Malin Kundang','Poin-Poin Penting Teks','Latihan: Menceritakan Kembali','Jadilah Pencerita Hebat!','Refleksi']
B=['#193A5C','#FBC39A','#94CEDB','#B6A2C7','#C7DDA8','#DEA3A3','#9DB9DA','#5D93D5','#97D1D9','#FBC99C']
if 'page' not in st.session_state: st.session_state.page=0
n=st.session_state.page
def go(x): st.session_state.page=x;st.rerun()
st.markdown('''<style>.block-container{max-width:1150px;padding-top:1.4rem}.stApp{color:#183A5C} .stButton button{background:#138A86!important;color:white!important;border-radius:10px;min-height:45px;font-weight:700;border:1px solid #fff}.stButton button p{color:white!important} [data-testid="stExpander"]{background:#fffefb;border:1px solid #198a87;border-radius:12px} [data-testid="stExpander"] *{color:#183A5C!important} [data-testid="stAlert"]{background:#fffdf8!important} [data-testid="stAlert"] *{color:#183A5C!important} [data-testid="stTextArea"] textarea{background:white!important;color:#183A5C!important} [data-testid="stSidebar"]{background:#f4f8fa} .card{background:#fffdf8;border:1px solid #168b86;border-radius:12px;padding:17px;margin:10px 0;color:#183A5C;font-weight:600}.top{display:flex;justify-content:space-between;align-items:center;gap:15px}.badge{background:#fff5d5;padding:7px 14px;border:1px solid #e5b44a;border-radius:4px;font-size:13px;font-weight:800}.count{background:#d8f4ee;padding:7px 13px;border:1px solid #138a86;border-radius:5px}.title{font-size:clamp(25px,3.4vw,42px);font-weight:850;color:#183A5C;margin:12px 0 20px}.cover-title{font-size:clamp(31px,5vw,58px);font-weight:850;color:white;text-align:center;margin:55px 0 10px}.cover-sub{text-align:center;color:#fff4d6;font-weight:600}.note{color:#526779;font-size:13px;text-align:center;margin-top:15px}</style>''',unsafe_allow_html=True)
st.markdown('<style>.stApp{background:'+B[n]+'!important}</style>',unsafe_allow_html=True)
with st.sidebar:
 st.header('📚 Menu Belajar')
 for i,t in enumerate(T):
  if st.button(f'{i+1}. {t}',key=f'm{i}',use_container_width=True):go(i)
if n==0:
 st.markdown('<div class="top"><span class="badge">Bahasa Indonesia • Kelas 4 Fase B</span></div><div class="cover-title">Ayo Ceritakan Kembali!</div><div class="cover-sub">Disusun Oleh: Almas Husna Choirunnisa</div>',unsafe_allow_html=True)
 a,b,c=st.columns([2,1,2])
 with b:
  if st.button('Mulai Belajar ▶',use_container_width=True):go(1)
else:
 st.markdown(f'<div class="top"><span class="badge">{["","TUJUAN BELAJAR","MATERI INTI","KUIS CEPAT","URUTKAN LANGKAH","CONTOH TEKS NARASI","RINGKASAN UNSUR","LATIHAN MANDIRI","TIPS BERBICARA","REFLEKSI KELAS"][n]}</span><span class="count">{n+1} / 10</span></div><div class="title">{T[n]}</div>',unsafe_allow_html=True)
if n==1:
 for i,v in enumerate(['Memahami isi cerita yang dibaca atau didengar.','Menggunakan kata-kata yang tepat dan menarik.']):
  with st.expander(f'Tujuan {i+1} (Klik)'):st.markdown('<div class="card">'+v+'</div>',unsafe_allow_html=True)
elif n==2:
 st.markdown('<div class="card">Teks narasi adalah cerita yang menceritakan suatu peristiwa. Klik lima unsur di bawah ini untuk melihat contohnya.</div>',unsafe_allow_html=True)
 data=[('Tokoh','Pelaku yang mengalami peristiwa dalam cerita. Contoh: Malin Kundang dan Ibunya.'),('Waktu','Kapan peristiwa terjadi. Contoh: Pada zaman dahulu.'),('Tempat','Lokasi terjadinya cerita. Contoh: Desa Pesisir.'),('Peristiwa','Kejadian penting yang dialami tokoh. Contoh: Malin merantau lalu tidak mengakui Ibunya.'),('Alur Cerita','Urutan kejadian dari awal, tengah, hingga akhir cerita.')]
 for k,v in data:
  with st.expander(k):st.markdown('<div class="card">'+v+'</div>',unsafe_allow_html=True)
elif n==3:
 a,b=st.columns(2)
 a.markdown('<div class="card">Narasi Fiksi<br>Dongeng, legenda, cerita rakyat.</div>',unsafe_allow_html=True)
 b.markdown('<div class="card">Narasi Nonfiksi<br>Cerita sejarah, biografi.</div>',unsafe_allow_html=True)
 st.markdown('<div class="card">Tebak Cepat: Kisah “Malin Kundang” termasuk jenis teks narasi apa?</div>',unsafe_allow_html=True)
 x=st.radio('Pilih jawaban',['Narasi Fiksi','Narasi Nonfiksi'],index=None)
 if st.button('Periksa Jawaban'):
  if x is None:st.warning('Pilih jawaban terlebih dahulu.')
  elif x=='Narasi Fiksi':st.success('Benar! Malin Kundang adalah legenda, termasuk narasi fiksi.')
  else:st.error('Belum tepat. Narasi nonfiksi berisi kisah nyata seperti sejarah dan biografi.')
elif n==4:
 st.write('Susun urutan langkah menceritakan kembali.')
 steps=['Baca dan dengarkan dengan cermat.','Pahami tokoh, tempat, waktu, dan kejadian utama.','Catat poin-poin penting dalam teks.','Ceritakan kembali dengan runtut dan jelas.']
 answers={i:st.selectbox(steps[i],['Pilih urutan',1,2,3,4],key=f'ord{i}') for i in [2,0,3,1]}
 if st.button('Periksa Urutan'):
  if all(answers[i]==i+1 for i in range(4)):st.success('Hebat, urutan sudah benar!')
  else:st.warning('Belum tepat. Coba lagi!')
elif n==5:
 st.markdown('<div class="card">Pada zaman dahulu, hiduplah seorang pemuda bernama Malin Kundang yang tinggal bersama Ibunya di Desa Pesisir. Karena ingin mengubah nasib, Malin pergi merantau ke kota. Bertahun-tahun kemudian, ia menjadi kaya raya dan menikah. Namun ketika kembali ke desanya, Malin tidak mengakui Ibunya yang miskin dan tua. Sang Ibu berdoa agar Malin diberi pelajaran. Doanya terkabul dan Malin berubah menjadi batu setelah terkena kutukan.</div>',unsafe_allow_html=True)
 for k,v in [('Waktu','Pada zaman dahulu'),('Tokoh','Malin Kundang dan Ibunya'),('Tempat','Desa Pesisir'),('Kejadian','Malin tidak mengakui Ibunya hingga berubah menjadi batu')]:
  with st.expander('Sorot '+k):st.markdown('<div class="card">'+v+'</div>',unsafe_allow_html=True)
elif n==6:
 for k,v in [('Tokoh Utama','Malin dan Ibunya.'),('Tempat','Desa Pesisir.'),('Waktu','Zaman dahulu.'),('Kejadian Utama','Anak durhaka berubah menjadi batu karena kutukan ibunya.')]:
  with st.expander('Buka '+k):st.markdown('<div class="card">'+v+'</div>',unsafe_allow_html=True)
 st.markdown('<div class="card">Cerita ini mengajarkan pentingnya berbakti kepada orang tua.</div>',unsafe_allow_html=True)
elif n==7:
 st.markdown('<div class="card">Ceritakan kembali kisah “Malin Kundang” dengan menggunakan poin-poin yang telah dicatat.</div>',unsafe_allow_html=True)
 st.text_area('Tuliskan ceritamu',height=130)
 with st.expander('Lihat Contoh Jawaban'):st.markdown('<div class="card">Dulu, ada seorang anak bernama Malin yang pergi merantau. Ketika sudah kaya, ia lupa dengan Ibunya. Ketika Ibunya datang menemuinya, Malin marah dan mengusir Ibunya. Karena durhaka, Malin dikutuk oleh Ibunya menjadi batu.</div>',unsafe_allow_html=True)
elif n==8:
 for t in ['Gunakan bahasa yang mudah dipahami.','Utarakan dengan jelas dan lantang.','Gunakan intonasi yang sesuai.']:st.checkbox(t)
elif n==9:
 for i,q in enumerate(['Apa saja yang sudah kalian pelajari hari ini?','Apa yang paling kalian sukai dari kegiatan hari ini?','Bagian mana yang menurutmu paling sulit?','Apa yang ingin kalian pelajari lagi tentang teks narasi?']):
  with st.expander(f'Kartu {i+1}'):st.text_area(q,key=f'r{i}')
 if st.button('Kembali ke Awal ↺'):go(0)
st.divider()
a,b=st.columns(2)
with a:
 if n>0 and st.button('◀ Sebelumnya'):go(n-1)
with b:
 if n<9 and st.button('Berikutnya ▶'):go(n+1)
