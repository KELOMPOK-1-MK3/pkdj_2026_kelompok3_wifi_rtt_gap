FINAL PROJECT - Data Communication & Network Modeling - KELOMPOK 3
Abdi (23210004) - Rahmad Fadli (23210129) - T. Zain Wardana (23210001) - Yogi Prasetya Sadewa (23210060)

ISI ZIP
  report/Laporan_PKDJ_G3.pdf ............ laporan teknis 9 halaman (10 bagian + 3 lampiran)
  report/Laporan_PKDJ_G3.docx ........... sumber Word (bisa diedit)
  slides/PKDJ-final-project.pdf ......... 10 slide
  slides/PKDJ-final-project.pptx ........ versi bisa diedit
  slides/NASKAH-PRESENTASI-EN.md ........ naskah narasi per slide
  notebook/Final_Project_PKDJ.ipynb ..... notebook Colab (model + simulasi + compare, data 1 Jan 2027)
  code/ ................................. model.py, sim_tandem_mm1.py, compare.py, bangun_hasil.py, buat_grafik.py
  raw/ .................................. log ping & traceroute mentah, 1 Jan 2027 (verbatim)
  simulasi-gap.html ..................... halaman interaktif model vs ukur (demo)

CARA BUKA
  PDF: aplikasi PDF apa pun. PPTX: PowerPoint/LibreOffice. IPYNB: upload ke Google Colab lalu Run all.

TEMPAT YANG MASIH KOSONG (harus diisi sebelum kumpul)
  - link Colab (taruh di laporan, Appendix C)
  - link repo GitHub
  - link video YouTube
Semua isi blok "Links:" di Appendix C laporan.

HASIL UTAMA
  Model M/M/1: 1,1294 ms (8 hop, rho 0,15, 1500 B, 100 Mbps)
  Simulasi 8 antrean tandem: 1,1292 ms, SD 0,398 ms
  Terukur (ping 8.8.8.8): 25,907 / 25,614 / 25,705 ms pada 3 kondisi beban -> 22,7-22,9x model
  Model menjelaskan 4,4% RTT. Hop 3 (backbone) menyumbang 19,115 ms = 74% total.
