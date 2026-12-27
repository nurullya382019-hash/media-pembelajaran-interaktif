<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Ayo Ceritakan Kembali! — Bahasa Indonesia Kelas 4 Fase B</title>
  <style>
    :root {
      --bg: #f6f8fc;
      --card: #ffffff;
      --primary: #1d4ed8;
      --primary-dark: #1e3a8a;
      --accent: #f59e0b;
      --ok: #15803d;
      --ok-bg: #dcfce7;
      --warn: #b91c1c;
      --warn-bg: #fee2e2;
      --text: #1e293b;
      --muted: #475569;
      --border: #cbd5e1;
      --hl-waktu: #fef08a;
      --hl-tokoh: #bfdbfe;
      --hl-tempat: #bbf7d0;
      --hl-kejadian: #fecdd3;
    }

    * { box-sizing: border-box; }

    body {
      margin: 0;
      font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
      background: linear-gradient(135deg, #eff6ff 0%, #fef3c7 100%);
      color: var(--text);
      min-height: 100vh;
      display: flex;
      justify-content: center;
      align-items: center;
      padding: 16px;
    }

    .deck {
      width: 100%;
      max-width: 960px;
      background: var(--card);
      border-radius: 20px;
      box-shadow: 0 18px 40px rgba(15, 23, 42, 0.12);
      overflow: hidden;
      border: 1px solid var(--border);
    }

    .slide {
      display: none;
      padding: 28px 32px 24px;
      min-height: 540px;
      flex-direction: column;
      justify-content: space-between;
      gap: 16px;
    }

    .slide.active { display: flex; }

    .topbar {
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 0.85rem;
      font-weight: 700;
      letter-spacing: 0.04em;
      color: var(--primary);
      text-transform: uppercase;
      border-bottom: 2px solid #e2e8f0;
      padding-bottom: 10px;
    }

    .counter {
      background: #dbeafe;
      color: var(--primary-dark);
      padding: 4px 12px;
      border-radius: 999px;
      font-size: 0.85rem;
    }

    h1 {
      margin: 8px 0;
      font-size: clamp(1.9rem, 4vw, 2.7rem);
      color: var(--primary-dark);
    }

    h2 {
      margin: 4px 0 10px;
      font-size: clamp(1.35rem, 2.6vw, 1.85rem);
      color: var(--primary-dark);
    }

    p { margin: 0 0 10px; line-height: 1.6; }

    .hero {
      text-align: center;
      justify-content: center;
      align-items: center;
      padding: 48px 28px;
      background: radial-gradient(circle at top, #dbeafe 0%, #ffffff 68%);
    }

    .badge {
      display: inline-block;
      background: var(--accent);
      color: #111827;
      font-weight: 700;
      padding: 6px 14px;
      border-radius: 999px;
      font-size: 0.9rem;
      margin-bottom: 10px;
    }

    .btn {
      border: none;
      border-radius: 12px;
      padding: 11px 18px;
      font-size: 0.96rem;
      font-weight: 700;
      cursor: pointer;
      transition: transform 0.12s ease, background 0.15s ease;
      background: var(--primary);
      color: #fff;
    }

    .btn:hover { background: var(--primary-dark); transform: translateY(-1px); }
    .btn.secondary { background: #e2e8f0; color: var(--text); }
    .btn.secondary:hover { background: #cbd5e1; }
    .btn.accent { background: var(--accent); color: #111827; }
    .btn.accent:hover { background: #d97706; color: #fff; }
    .btn:disabled { opacity: 0.45; cursor: not-allowed; transform: none; }

    .grid-2 {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
      gap: 14px;
    }

    .grid-cards {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(165px, 1fr));
      gap: 12px;
    }

    .card-btn {
      text-align: left;
      background: #f8fafc;
      border: 2px solid var(--border);
      border-radius: 14px;
      padding: 14px;
      cursor: pointer;
      font-size: 0.95rem;
      color: var(--text);
      transition: border-color 0.15s, background 0.15s;
    }

    .card-btn:hover { border-color: var(--primary); background: #eff6ff; }
    .card-btn.open { border-color: var(--primary); background: #eff6ff; }
    .card-btn.done { border-color: var(--ok); background: var(--ok-bg); }
    .card-btn.wrong { border-color: var(--warn); background: var(--warn-bg); }

    .card-title {
      font-weight: 800;
      color: var(--primary-dark);
      margin-bottom: 6px;
      display: block;
    }

    .reveal {
      margin-top: 8px;
      font-size: 0.92rem;
      line-height: 1.5;
      color: var(--text);
      display: none;
    }

    .open .reveal, .done .reveal { display: block; }

    .feedback {
      margin-top: 12px;
      padding: 12px 14px;
      border-radius: 12px;
      font-weight: 600;
      display: none;
    }

    .feedback.show { display: block; }
    .feedback.ok { background: var(--ok-bg); color: var(--ok); }
    .feedback.warn { background: var(--warn-bg); color: var(--warn); }

    .story-box {
      background: #f8fafc;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 18px;
      line-height: 1.75;
      font-size: 1rem;
    }

    .hl { padding: 2px 4px; border-radius: 6px; transition: background 0.2s; }
    .hl-waktu.on { background: var(--hl-waktu); font-weight: 700; }
    .hl-tokoh.on { background: var(--hl-tokoh); font-weight: 700; }
    .hl-tempat.on { background: var(--hl-tempat); font-weight: 700; }
    .hl-kejadian.on { background: var(--hl-kejadian); font-weight: 700; }

    .btn-row {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      margin-top: 12px;
    }

    .note {
      background: #fef9c3;
      border-left: 4px solid var(--accent);
      padding: 10px 14px;
      border-radius: 8px;
      font-size: 0.9rem;
      color: #422006;
    }

    .footer {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
      padding-top: 10px;
      border-top: 1px solid #e2e8f0;
    }

    .moral {
      margin-top: 12px;
      font-weight: 700;
      color: var(--primary-dark);
      background: #eff6ff;
      padding: 10px 14px;
      border-radius: 10px;
    }
  </style>
</head>
<body>
  <main class="deck">
    <section class="slide hero active" data-slide="1">
      <span class="badge">Bahasa Indonesia • Kelas 4 Fase B</span>
      <h1>Ayo Ceritakan Kembali!</h1>
      <p style="font-size:1.1rem; color:#475569; margin-bottom:20px;">
        Disusun Oleh: <strong>Almas Husna Choirunnisa</strong>
      </p>
      <button class="btn accent" onclick="goTo(2)">Mulai Belajar ▶</button>
    </section>

    <section class="slide" data-slide="2">
      <div>
        <div class="topbar"><span>Tujuan Belajar</span><span class="counter">2 / 10</span></div>
        <h2>Apa yang Akan Kita Pelajari Hari Ini?</h2>
        <div class="grid-2">
          <button class="card-btn" onclick="this.classList.toggle('open')">
            <span class="card-title">Tujuan 1 (Klik)</span>
            <span class="reveal">Memahami isi cerita yang dibaca atau didengar.</span>
          </button>
          <button class="card-btn" onclick="this.classList.toggle('open')">
            <span class="card-title">Tujuan 2 (Klik)</span>
            <span class="reveal">Menggunakan kata-kata yang tepat dan menarik.</span>
          </button>
        </div>
        <p class="note" style="margin-top:14px;">Klik tombol Tujuan 1 dan Tujuan 2 untuk membuka isi materi.</p>
      </div>
      <div class="footer">
        <button class="btn secondary" onclick="prevSlide()">◀ Sebelumnya</button>
        <button class="btn" onclick="nextSlide()">Berikutnya ▶</button>
      </div>
    </section>

    <section class="slide" data-slide="3">
      <div>
        <div class="topbar"><span>Materi Inti</span><span class="counter">3 / 10</span></div>
        <h2>Mengenal Teks Narasi</h2>
        <p>Teks narasi adalah cerita yang menceritakan suatu peristiwa. Klik 5 unsur di bawah ini untuk melihat contohnya:</p>
        <div class="grid-cards">
          <button class="card-btn" onclick="this.classList.toggle('open')">
            <span class="card-title">Tokoh</span>
            <span class="reveal">Pelaku yang mengalami peristiwa dalam cerita. Contoh: Malin Kundang dan Ibunya.</span>
          </button>
          <button class="card-btn" onclick="this.classList.toggle('open')">
            <span class="card-title">Waktu</span>
            <span class="reveal">Kapan peristiwa dalam cerita terjadi. Contoh: Pada zaman dahulu.</span>
          </button>
          <button class="card-btn" onclick="this.classList.toggle('open')">
            <span class="card-title">Tempat</span>
            <span class="reveal">Lokasi terjadinya cerita. Contoh: Desa Pesisir.</span>
          </button>
          <button class="card-btn" onclick="this.classList.toggle('open')">
            <span class="card-title">Peristiwa</span>
            <span class="reveal">Kejadian penting yang dialami tokoh. Contoh: Malin merantau lalu tidak mengakui Ibunya.</span>
          </button>
          <button class="card-btn" onclick="this.classList.toggle('open')">
            <span class="card-title">Alur Cerita</span>
            <span class="reveal">Urutan kejadian dari awal, tengah, hingga akhir cerita.</span>
          </button>
        </div>
        <p class="note" style="margin-top:14px;">Klik setiap kartu unsur teks narasi untuk membuka penjelasan dan contohnya.</p>
      </div>
      <div class="footer">
        <button class="btn secondary" onclick="prevSlide()">◀ Sebelumnya</button>
        <button class="btn" onclick="nextSlide()">Berikutnya ▶</button>
      </div>
    </section>

    <section class="slide" data-slide="4">
      <div>
        <div class="topbar"><span>Kuis Cepat</span><span class="counter">4 / 10</span></div>
        <h2>Jenis Teks Narasi</h2>
        <div class="grid-2" style="margin-bottom:14px;">
          <div class="card-btn open" style="cursor:default;">
            <span class="card-title">Narasi Fiksi</span>
            Dongeng, legenda, cerita rakyat.
          </div>
Use code with caution.
Narasi Nonfiksi
Cerita sejarah, biografi.

Tebak Cepat: Kisah “Malin Kundang” termasuk jenis teks narasi apa?
Narasi Fiksi
Narasi Nonfiksi

Minta siswa memilih tombol jawaban untuk melihat umpan balik.
◀ Sebelumnya
Berikutnya ▶
Urutkan Langkah5 / 10
Langkah-Langkah Menceritakan Kembali


Langkah 3
Catat poin-poin penting dalam teks.


Langkah 1
Baca dan dengarkan dengan cermat.


Langkah 4
Ceritakan kembali dengan runtut dan jelas.


Langkah 2
Pahami tokoh, tempat, waktu, dan kejadian utama.




Ulangi Urutan
Posisi kartu sengaja diacak: klik berurutan dari Langkah 1 sampai Langkah 4.
◀ Sebelumnya
Berikutnya ▶
Contoh Teks Narasi6 / 10
Malin Kundang

Pada zaman dahulu, hiduplah seorang pemuda bernama
Malin Kundang yang tinggal bersama
Ibunya di
Desa Pesisir. Karena ingin mengubah nasib, Malin pergi merantau ke kota.
Bertahun-tahun kemudian, Ia menjadi kaya raya dan menikah dengan seorang wanita cantik. Namun ketika kembali ke desanya,
Malin tidak mengakui Ibunya yang miskin dan tua. Sang Ibu yang terluka hatinya berdoa agar Malin diberi pelajaran.
Doanya terkabul, dan Malin berubah menjadi batu setelah terkena kutukan.
Hingga kini, batu itu dikenal sebagai Batu Malin Kundang.


Sorot Waktu
Sorot Tokoh
Sorot Tempat
Sorot Kejadian

Klik tombol sorot di bawah teks untuk menampilkan kutipan unsur cerita.
◀ Sebelumnya
Berikutnya ▶
Ringkasan Unsur7 / 10
Poin-Poin Penting Teks


Buka Tokoh Utama
Malin dan Ibunya.


Buka Tempat
Desa Pesisir.


Buka Waktu
Zaman dahulu.


Buka Kejadian Utama
Anak durhaka berubah menjadi batu karena kutukan ibunya.

Cerita ini mengajarkan pentingnya berbakti kepada orang tua.
Ajak siswa menjawab secara lisan terlebih dahulu sebelum membuka tiap poin.
◀ Sebelumnya
Berikutnya ▶
Latihan Mandiri8 / 10
Latihan: Menceritakan Kembali
Ceritakan kembali kisah “Malin Kundang” dengan menggunakan poin-poin yang telah dicatat.
Lihat Contoh Jawaban

Dulu, ada seorang anak bernama Malin yang pergi merantau. Ketika sudah kaya, ia lupa dengan Ibunya.
Ketika Ibunya datang menemuinya, Malin marah dan mengusir Ibunya. Karena durhaka, Malin dikutuk oleh Ibunya menjadi batu.
Klik tombol Lihat Contoh Jawaban setelah siswa mencoba bercerita.
◀ Sebelumnya
Berikutnya ▶
Tips Berbicara9 / 10
Jadilah Pencerita Hebat!
Berikut ini tips-tips sederhana untuk membantu kalian menceritakan kembali dengan baik:
☐ Tips 1
Gunakan bahasa yang mudah dipahami.


☐ Tips 2
Utarakan dengan jelas dan lantang.


☐ Tips 3
Gunakan intonasi yang sesuai.

Klik setiap tombol Tips untuk memberi tanda centang setelah siswa mempraktikkannya.
◀ Sebelumnya
Berikutnya ▶
Refleksi Kelas10 / 10
Refleksi


Kartu 1
Apa saja yang sudah kalian pelajari hari ini?


Kartu 2
Apa yang paling kalian sukai dari kegiatan hari ini?


Kartu 3
Bagian mana yang menurutmu paling sulit?


Kartu 4
Apa yang ingin kalian pelajari lagi tentang teks narasi?

Minta siswa memilih satu nomor kartu misteri untuk menjawab pertanyaan refleksi.
◀ Sebelumnya
Kembali ke Awal ↺

const slides = document.querySelectorAll(".slide");
let current = 1;
let nextExpectedStep = 1;
function goTo(num) {
if (num < 1 || num > slides.length) return;
current = num;
slides.forEach((s) => {
s.classList.toggle("active", Number(s.dataset.slide) === current);
});
}
function nextSlide() { goTo(current + 1); }
function prevSlide() { goTo(current - 1); }
document.addEventListener("keydown", (e) => {
if (e.key === "ArrowRight") nextSlide();
if (e.key === "ArrowLeft") prevSlide();
});
function answerQuiz(isCorrect) {
const box = document.getElementById("quizFeedback");
box.className = "feedback show " + (isCorrect ? "ok" : "warn");
box.textContent = isCorrect
? "Benar! Malin Kundang adalah cerita rakyat/legenda, jadi termasuk narasi fiksi."
: "Belum tepat, coba lagi! Narasi nonfiksi berisi kisah nyata seperti cerita sejarah dan biografi.";
}
function pickStep(btn) {
const step = Number(btn.dataset.step);
const box = document.getElementById("stepFeedback");
if (btn.classList.contains("done")) return;
if (step === nextExpectedStep) {
btn.classList.remove("wrong");
btn.classList.add("done");
nextExpectedStep++;
box.className = "feedback show ok";
box.textContent =
nextExpectedStep > 4
? "Hebat! Semua langkah berhasil diurutkan dari Langkah 1 sampai Langkah 4."
: Tepat! Itu Langkah ${step}. Lanjutkan ke Langkah ${nextExpectedStep}.;
} else {
btn.classList.add("wrong");
setTimeout(() => btn.classList.remove("wrong"), 500);
box.className = "feedback show warn";
box.textContent = Belum urut. Cari dan klik Langkah ${nextExpectedStep} terlebih dahulu.;
}
}
function resetSteps() {
nextExpectedStep = 1;
document.querySelectorAll("#stepGrid .card-btn").forEach((b) => {
b.classList.remove("done", "wrong");
});
const box = document.getElementById("stepFeedback");
box.className = "feedback";
box.textContent = "";
}
function toggleHighlight(type, caption) {
document.querySelectorAll(".hl-" + type).forEach((el) => {
el.classList.toggle("on");
});
const box = document.getElementById("hlCaption");
box.className = "feedback ok show";
box.textContent = caption;
}
function toggleSample() {
const el = document.getElementById("sampleAnswer");
el.style.display = el.style.display === "none" ? "block" : "none";
}
function toggleTip(btn, label) {
const checked = btn.classList.toggle("done");
btn.querySelector(".card-title").textContent = (checked ? "✓ " : "☐ ") + label;
}



### Cara Mengunggah ke GitHub Pages

1. Buat repositori baru di GitHub (misalnya `ayo-ceritakan-kembali`) dengan visibilitas **Public**.
2. Klik **Add file** → **Create new file**, beri nama `index.html`, tempel kode di atas, lalu klik **Commit changes**.
3. Buka tab **Settings** → **Pages** pada repositori tersebut.
4. Pada bagian **Build and deployment**, pilih **Source: Deploy from a branch**, pilih branch `main` dan folder `/ (root)`, lalu klik **Save**.
5. Tunggu beberapa saat sampai tautan situs GitHub Pages muncul di bagian atas halaman **Pages**.

<FollowUp>
Kalau mau disesuaikan lagi, saya bisa:
* Memecah kode menjadi file terpisah (**`index.html`**, **`style.css`**, **`script.js`**)
* Menambahkan **README.md** untuk halaman utama repositori GitHub
* Menambahkan **efek suara** saat tombol dan kuis diklik
</FollowUp>
