# Naskah Video Penjelasan — PKDJ Kelompok 3 (Bahasa Indonesia)

Dipakai untuk video YouTube. Kalimat pendek, bahasa polos, tanpa istilah Inggris
yang bisa diganti. 11 slide, total sekitar 6–7 menit. Rekam layar sambil menunjuk slide.

---

## Slide 1 — Judul (0:00)
Proyek kami bertanya satu hal.
Rumus antrean bilang, delay lewat delapan hop itu satu koma satu tiga milidetik.
Tapi hasil ping dua puluh enam milidetik.
Artinya dua puluh dua koma delapan kali lipat dari prediksi model.
Nanti kami tunjukkan dari mana sisa waktunya.

## Slide 2 — Tim (Yogi)

Kelompok kami empat orang, dan perannya mengikuti slide dosen.
Abdi: koordinator, merangkap analis dan penulis — 25%.
Rahmad: pemodel — 20%.
Zain: programmer — 25%.
Saya Yogi: bagian jaringan dan pengukuran — 30%.
Semua anggota paham seluruh bagian, karena pertanyaan bisa ke siapa saja.

---
## Slide 3 — Tugasnya (0:25)
Dosen kasih empat langkah: model, simulasi, ukur, bandingkan.
Satu kalimat yang paling penting: beda antara model dan kenyataan bukan kegagalan.
Yang dinilai adalah penjelasan kenapa bedanya.

## Slide 4 — Model (0:50)
Modelnya satu antrean M/M/1 per hop.
Rumusnya: delay per hop = 1 dibagi (mu dikurangi lambda).
Mu itu bandwidth dibagi ukuran paket. Seratus megabit, paket 1500 byte,
jadi mu = 8333 paket per detik.
Dengan delapan hop dan utilisasi lima belas persen, totalnya 1,1294 milidetik.
Empat asumsi: semua hop sama, paket 1500 byte, utilisasi 15 persen, satu server per hop.
Yang sengaja tidak ada di model: suku jarak, dan suku Wi-Fi.

## Slide 5 — Cara ukur (1:40)
Kami ukur dari satu laptop, satu duduk, Wi-Fi 5 GHz.
Tujuh puluh sembilan probe dalam tiga kondisi beban.
Idle: tiga puluh probe, tanpa trafik lain, rata-rata 25,91 ms.
Beban: dua puluh sembilan probe sambil enam belas unduhan jalan, rata-rata 25,61 ms.
Berat: dua puluh probe sambil enam puluh empat unduhan jalan, rata-rata 25,71 ms.
Tiap kondisi juga ada traceroute, sepuluh probe per hop.
Dan kami ping gateway sendiri, karena gateway itu satu hop dari kami.

## Slide 6 — Hasil (2:35)
Batang biru model: 1,13 ms. Hijau: simulasi kami, nilainya sama.
Tiga batang oranye hasil ukur: 25,91, 25,61, 25,71 ms.
Itu dua puluh dua koma sembilan, dua puluh dua koma tujuh, dua puluh dua koma delapan kali.
Empat kali lipat beban cuma mengubah rata-rata kurang dari satu persen.
Sebelah kanan: gateway merespons. Rata-ratanya hampir tidak naik,
tapi nilai maksimumnya naik dari 4,2 ke 11,3 ms.

## Slide 7 — Dari mana bedanya (3:25)
Model menjelaskan 4,4 persen dari RTT terukur.
Supaya rumusnya cocok, utilisasi harus 0,963 — link hampir jenuh.
Padahal loss kami nol persen, throughput cuma sekitar 19 megabit.
Dan tujuh puluh empat persen RTT ditambahkan di satu hop di luar jaringan kami.
Antrean itu nyata, tapi cuma di segmen kami sendiri, dan terlalu kecil untuk menggeser total.

## Slide 8 — Delay ada di mana (4:15)
Ini rinciannya per hop.
Hop satu, gateway Wi-Fi: 2,4 ms. Hop dua, router ISP: 4,3 ms.
Hop tiga, backbone: 23,4 ms. Satu hop itu menambah 19,1 ms, tujuh puluh empat persen total.
Dan angkanya tidak berubah walau kami bebani link sendiri.
Hop lima dan delapan minus. Itu bukan delay negatif:
traceroute mencatat tiap hop di probe berbeda, jalur baliknya bisa beda.

## Slide 9 — Simulasi (5:00)
Kami simulasikan delapan antrean yang sama: dua ratus ribu paket, Python biasa, seed tetap.
Tabelnya: 1,129, 1,920, 4,800 ms. Cocok dengan rumus sampai 1,6 persen, jadi hitungannya benar.
Persentil sembilan puluh lima di utilisasi 15 persen cuma 1,85 ms —
masih jauh di bawah hasil ukur.
Topologi Packet Tracer itu bagian demo: enam perangkat, VLAN 10, rute statis, dua kondisi WAN.
Packet Tracer memodelkan antrean dan serialisasi, bukan propagasi.

## Slide 10 — Keterbatasan (5:45)
Data ini dari Wi-Fi pribadi jam empat pagi, bukan jaringan kampus.
Jumlah sampel 30, 29, 20 — cukup untuk rata-rata, belum untuk persentil 99.
Kondisi jarak belum masuk di pengukuran ini.
Traceroute bisa lewat jalur balik berbeda.
Dan tidak ada packet capture karena tshark belum terpasang.

## Slide 11 — Kesimpulan (6:20)
Modelnya tidak salah, tapi tidak lengkap: ia cuma menghitung antrean.
Ia menjelaskan 4,4 persen RTT. Untuk cocok, utilisasi harus 0,963, link jenuh.
Tujuh puluh empat persen delay ada di satu hop transit yang tidak dimodelkan.
Antrean kita terlihat di ekor gateway, tapi terlalu kecil untuk menggeser total.
Langkah berikutnya: ukur di kampus, kembalikan kondisi jarak, rekam packet capture.
Terima kasih.

---

## Tips rekam
- Rekam layar sambil slide tampil, satu bagian satu kalimat.
- Angka disebut pakai kata ("dua puluh lima koma sembilan satu"), jangan dibaca simbol.
- Jangan buru-buru di slide 5 dan 7 — di situ inti temuannya.
- Simpan file, upload ke YouTube (unlisted boleh), lalu tempel linknya ke laporan Appendix C.
