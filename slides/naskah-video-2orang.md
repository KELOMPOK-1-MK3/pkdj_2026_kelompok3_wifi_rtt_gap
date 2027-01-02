# Naskah Video — 2 Pembicara (Yogi & Rahmad)

Satu video kelompok, 11 slide, ±6–7 menit. Yang bicara dua orang:
Yogi (23210060) untuk slide 1, 2, 5, 6, 8, 11.
Rahmad (23210129) untuk slide 3, 4, 7, 9, 10.

Cara baca: kalimat biasa, tempo sedang. Angka dibaca sebagai kata.
Contoh: 25,91 ms dibaca "dua puluh lima koma sembilan satu milidetik".

---

## Slide 1 — Judul (Yogi)

Kami mengerjakan final project Pemodelan Komunikasi Data dan Jaringan.
Pertanyaan proyek kami sederhana: berapa besar delay yang bisa dijelaskan oleh model antrean.
Model M/M/1 memprediksi 1,13 milidetik untuk delapan hop.
Hasil pengukuran 25,91 milidetik.
Selisihnya 22,8 kali. Kami akan jelaskan dari mana selisih itu berasal.
Saya Yogi, dan ini Rahmad.

## Slide 2 — Tim (Yogi)

Kelompok kami empat orang, dan perannya mengikuti slide dosen.
Abdi: koordinator, merangkap analis dan penulis — 25%.
Rahmad: pemodel — 20%.
Zain: programmer — 25%.
Saya Yogi: bagian jaringan dan pengukuran — 30%.
Semua anggota paham seluruh bagian, karena pertanyaan bisa ke siapa saja.

---
## Slide 3 — Tugas (Rahmad)

Tugasnya ada empat tahap: membuat model, simulasi, pengukuran, lalu membandingkan.
Kalimat yang penting dari dosen: perbedaan antara model dan hasil ukur bukan kegagalan.
Yang dinilai adalah kemampuan menjelaskan kenapa keduanya berbeda.

## Slide 4 — Model (Rahmad)

Model yang kami pakai adalah satu antrean M/M/1 di setiap hop.
Delay per hop = 1 / (μ − λ), dengan μ adalah bandwidth dibagi ukuran paket.
Untuk link 100 Mbps dan paket 1500 byte, μ = 8333 paket per detik.
Dengan delapan hop dan utilisasi 0,15, hasilnya 1,1294 milidetik.
Ada empat asumsi: semua hop dianggap sama, paket 1500 byte,
utilisasi tetap 15 persen, dan satu server per hop.
Yang perlu dicatat: model ini tidak punya suku propagasi dan tidak punya suku Wi-Fi.

## Slide 5 — Cara mengukur (Yogi)

Pengukuran dilakukan dari satu laptop, dalam satu sesi, lewat Wi-Fi 5 GHz.
Total 79 probe dalam tiga kondisi.
Idle: 30 probe tanpa trafik lain, rata-rata 25,91 milidetik.
Beban: 29 probe saat 16 unduhan berjalan, rata-rata 25,61 milidetik.
Beban berat: 20 probe saat 64 unduhan berjalan, rata-rata 25,71 milidetik.
Setiap kondisi juga diukur dengan traceroute, 10 probe per hop.
Kami juga ping gateway sendiri, untuk melihat kondisi antrean di segmen lokal.

## Slide 6 — Hasil (Yogi)

Batang biru adalah model, batang hijau adalah simulasi kami, nilainya sama.
Tiga batang oranye adalah hasil pengukuran: 25,91; 25,61; dan 25,71 milidetik.
Itu 22,9 kali, 22,7 kali, dan 22,8 kali prediksi model.
Beban empat kali lebih besar hanya mengubah rata-rata kurang dari 1 persen.
Panel kanan menunjukkan gateway. Rata-ratanya hampir tetap,
tetapi nilai maksimumnya naik dari 4,2 menjadi 11,3 milidetik.

## Slide 7 — Sumber selisih (Rahmad)

Model hanya menjelaskan 4,4 persen dari RTT terukur.
Agar model bisa mencapai nilai pengukuran, utilisasi harus 0,963 — praktis link jenuh.
Padahal packet loss 0 persen dan throughput hanya sekitar 19 Mbps.
Selain itu, 74 persen RTT ditambahkan di satu hop di luar jaringan kami.
Antrean memang ada, tetapi hanya di segmen kami, dan jumlahnya terlalu kecil untuk mengubah total.

## Slide 8 — Sebaran delay per hop (Yogi)

Ini hasil traceroute per hop.
Hop 1, gateway Wi-Fi: 2,4 milidetik. Hop 2, router ISP: 4,3 milidetik.
Hop 3, backbone: 23,4 milidetik.
Satu hop tersebut menambah 19,1 milidetik, atau 74 persen dari total.
Nilainya tidak berubah saat link kami diberi beban.
Hop 5 dan hop 8 bernilai negatif. Itu bukan delay negatif:
traceroute mengukur setiap hop di probe yang berbeda, dan jalur baliknya bisa berbeda.

## Slide 9 — Simulasi (Rahmad)

Kami mensimulasikan delapan antrean yang sama: 200.000 paket, Python standar, seed tetap.
Hasilnya 1,129; 1,920; dan 4,800 milidetik. Selisih dengan rumus paling besar 1,6 persen.
Persentil 95 pada utilisasi 0,15 hanya 1,85 milidetik, jauh di bawah hasil pengukuran.
Topologi Packet Tracer dipakai untuk demo: enam perangkat, VLAN 10, rute statis, dua kondisi WAN.
Packet Tracer memodelkan antrean dan serialisasi, bukan propagasi.

## Slide 10 — Keterbatasan (Rahmad)

Data ini berasal dari Wi-Fi pribadi pada pukul 04.22, bukan jaringan kampus.
Jumlah sampel 30, 29, dan 20 — cukup untuk rata-rata, belum cukup untuk persentil 99.
Kondisi jarak belum termasuk dalam pengukuran ini.
Traceroute bisa melewati jalur balik yang berbeda.
Tidak ada packet capture karena tshark belum terpasang.

## Slide 11 — Kesimpulan (Yogi)

Modelnya tidak salah, tetapi tidak lengkap: model hanya menghitung antrean.
Model menjelaskan 4,4 persen RTT terukur.
Untuk cocok dengan data, utilisasi harus 0,963, artinya link jenuh — dan itu tidak terjadi di pengukuran kami.
74 persen delay ada di satu hop transit yang tidak dimodelkan.
Antrean di jaringan kami terlihat pada sebaran gateway, tetapi terlalu kecil untuk mengubah total.
Langkah berikutnya: pengukuran di kampus, mengembalikan kondisi jarak, dan merekam packet capture.
Terima kasih.

---

## Transisi antar pembicara

Setelah slide 1: "Selanjutnya Rahmad akan menjelaskan tugas dan modelnya."
Setelah slide 3: "Kembali ke Yogi untuk bagian pengukuran."
Setelah slide 5: "Rahmad akan membahas sumber selisih."
Setelah slide 8: "Yogi menutup dengan kesimpulan."

## Pembagian jawaban Q&A

Rahmad: rumus, μ, λ, ρ, M/M/1 vs M/G/1, kenapa ρ harus 0,963, simulasi, notebook.
Yogi: angka pengukuran, sumber data, kenapa RTT minimum tidak naik, hop bernilai negatif, gateway, topologi, keterbatasan.
