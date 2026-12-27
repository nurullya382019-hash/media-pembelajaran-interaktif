import streamlit as st
st.set_page_config(page_title="Ayo Ceritakan Kembali!", page_icon="📚", layout="centered")
st.markdown("""<style>.stApp{background:#eaf5f4;color:#183a5c}h1,h2,h3{color:#183a5c}div.stButton>button{background:#138a86;color:white;border-radius:12px;border:0;padding:.6rem 1rem}div.stButton>button:hover{background:#106c69;color:white}</style>""",unsafe_allow_html=True)
if 'page' not in st.session_state: st.session_state.page=0
if 'score' not in st.session_state: st.session_state.score=0
names=['Beranda','Tujuan Belajar','Mengenal Teks Narasi','Jenis Teks Narasi','Urutkan Langkah','Malin Kundang','Poin-Poin Penting','Latihan Mandiri','Tips Berbicara','Refleksi']
st.sidebar.title('📚 Menu Belajar')
choice=st.sidebar.radio('Pilih halaman',range(10),format_func=lambda i:f'{i+1}. {names[i]}',index=st.session_state.page)
st.session_state.page=choice
n=st.session_state.page
st.caption(f'Bahasa Indonesia • Kelas IV Fase B • {n+1}/10')
if n==0:
 st.title('📖 Ayo Ceritakan Kembali!')
 st.write('Media pembelajaran interaktif Bahasa Indonesia')
 st.caption('Disusun oleh: Almas Husna Choirunnisa')
 if st.button('Mulai Belajar ▶'): st.session_state.page=1;st.rerun()
elif n==1:
 st.title('Apa yang Akan Kita Pelajari Hari Ini?')
 with st.expander('🎯 Tujuan 1 (Klik)'): st.write('Memahami isi cerita yang dibaca atau didengar.')
 with st.expander('🎯 Tujuan 2 (Klik)'): st.write('Menggunakan kata-kata yang tepat dan menarik.')
elif n==2:
 st.title('Mengenal Teks Narasi')
 st.info('Teks narasi adalah cerita yang menceritakan suatu peristiwa. Klik unsur di bawah ini untuk melihat contohnya.')
 data={'Tokoh':'Pelaku yang mengalami peristiwa dalam cerita. Contoh: Malin Kundang dan Ibunya.','Waktu':'Kapan peristiwa terjadi. Contoh: Pada zaman dahulu.','Tempat':'Lokasi terjadinya cerita. Contoh: Desa Pesisir.','Peristiwa':'Kejadian penting yang dialami tokoh. Contoh: Malin merantau lalu tidak mengakui Ibunya.','Alur Cerita':'Urutan kejadian dari awal, tengah, hingga akhir cerita.'}
 for k,v in data.items():
  with st.expander(k):st.write(v)
elif n==3:
 st.title('Jenis Teks Narasi')
 c1,c2=st.columns(2)
 c1.info('**Narasi Fiksi**\n\nDongeng, legenda, cerita rakyat.')
 c2.info('**Narasi Nonfiksi**\n\nCerita sejarah, biografi.')
 st.subheader('Tebak Cepat!')
 st.write('Kisah “Malin Kundang” termasuk jenis teks narasi apa?')
 answer=st.radio('Pilih jawaban',['Narasi Fiksi','Narasi Nonfiksi'],index=None)
 if st.button('Periksa Jawaban'):
  if answer is None:st.warning('Pilih jawaban terlebih dahulu.')
  elif answer=='Narasi Fiksi':st.success('Benar! Malin Kundang adalah cerita rakyat/legenda, termasuk narasi fiksi.')
  else:st.error('Belum tepat, coba lagi! Narasi nonfiksi berisi kisah nyata seperti sejarah dan biografi.')
elif n==4:
 st.title('Langkah-Langkah Menceritakan Kembali')
 steps=['Baca dan dengarkan dengan cermat.','Pahami tokoh, tempat, waktu, dan kejadian utama.','Catat poin-poin penting dalam teks.','Ceritakan kembali dengan runtut dan jelas.']
 st.write('Urutkan langkah berikut dengan memilih nomor langkah yang tepat.')
 choices=[]
 for idx in [2,0,3,1]:
  choices.append((idx,st.selectbox(steps[idx],['Pilih urutan',1,2,3,4],key=f'step{idx}')))
 if st.button('Periksa Urutan'):
  if any(v=='Pilih urutan' for _,v in choices):st.warning('Isi semua urutan terlebih dahulu.')
  elif all(v==idx+1 for idx,v in choices):st.success('Hebat! Semua langkah sudah benar.')
  else:st.error('Urutannya belum tepat. Coba lagi!')
elif n==5:
 st.title('Malin Kundang')
 st.write('Pada zaman dahulu, hiduplah seorang pemuda bernama Malin Kundang yang tinggal bersama Ibunya di Desa Pesisir. Karena ingin mengubah nasib, Malin pergi merantau ke kota. Bertahun-tahun kemudian, ia menjadi kaya raya dan menikah dengan seorang wanita cantik. Namun ketika kembali ke desanya, Malin tidak mengakui Ibunya yang miskin dan tua. Sang Ibu yang terluka hatinya berdoa agar Malin diberi pelajaran. Doanya terkabul, dan Malin berubah menjadi batu setelah terkena kutukan. Hingga kini, batu itu dikenal sebagai Batu Malin Kundang.')
 for k,v in {'Sorot Waktu':'Pada zaman dahulu','Sorot Tokoh':'Malin Kundang dan Ibunya','Sorot Tempat':'Desa Pesisir','Sorot Kejadian':'Malin tidak mengakui Ibunya, lalu berubah menjadi batu setelah terkena kutukan'}.items():
  with st.expander(k):st.info(v)
elif n==6:
 st.title('Poin-Poin Penting Teks')
 for k,v in {'Tokoh Utama':'Malin dan Ibunya.','Tempat':'Desa Pesisir.','Waktu':'Zaman dahulu.','Kejadian Utama':'Anak durhaka berubah menjadi batu karena kutukan ibunya.'}.items():
  with st.expander('Buka '+k):st.write(v)
 st.success('Pesan moral: Pentingnya berbakti kepada orang tua.')
elif n==7:
 st.title('Latihan: Menceritakan Kembali')
 st.write('Ceritakan kembali kisah “Malin Kundang” dengan menggunakan poin-poin yang telah dicatat.')
 st.text_area('Tulis cerita dengan bahasamu sendiri',height=170,key='story')
 with st.expander('Lihat Contoh Jawaban'):
  st.write('Dulu, ada seorang anak bernama Malin yang pergi merantau. Ketika sudah kaya, ia lupa dengan Ibunya. Ketika Ibunya datang menemuinya, Malin marah dan mengusir Ibunya. Karena durhaka, Malin dikutuk oleh Ibunya menjadi batu.')
elif n==8:
 st.title('Jadilah Pencerita Hebat!')
 st.write('Centang tips yang sudah kamu praktikkan.')
 for tip in ['Gunakan bahasa yang mudah dipahami.','Utarakan dengan jelas dan lantang.','Gunakan intonasi yang sesuai.']:st.checkbox(tip)
elif n==9:
 st.title('Refleksi Kelas')
 questions=['Apa saja yang sudah kalian pelajari hari ini?','Apa yang paling kalian sukai dari kegiatan hari ini?','Bagian mana yang menurutmu paling sulit?','Apa yang ingin kalian pelajari lagi tentang teks narasi?']
 for i,q in enumerate(questions):
  with st.expander(f'Kartu {i+1}'):st.text_area(q,key=f'reflect{i}')
 if st.button('↺ Kembali ke Awal'):st.session_state.page=0;st.rerun()
st.divider()
prev,next_=st.columns(2)
with prev:
 if n>0 and st.button('◀ Sebelumnya'):st.session_state.page=n-1;st.rerun()
with next_:
 if n<9 and st.button('Berikutnya ▶'):st.session_state.page=n+1;st.rerun()
