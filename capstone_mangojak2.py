# Judul Program

def judul_daftar(): # pembuatan judul dari daftar Program Data Nilai Siswa
    print('\n' + '='*60) # pada baris baru, dituliskan tanda "=" sebanyak 60 kali
    print('PROGRAM DATA NILAI SISWA'. center(60)) # menulis "Program Data Nilai Siswa" ditengah-tengah baris sepanjang 60 spasi
    print('='*60) # menulis 60 tanda "=" agar kelihatan seperti papan judul

def halaman_utama(): # pembuatan halaman utama tempat pilihan
    judul_daftar() # menampilkan judul program
    print('\nHalaman Utama:') # dari sini kebawah sampai perintah "input" adalah pilihan menu yang diberikan
    print('1. Tambah Data Siswa') # Pemenuhan syarat pertama Create
    print('2. Tampilkan Data Siswa') # Pemenuhan syarat kedua Read
    print('3. Update Data Siswa') # Pemenuhan syarat ketiga Update
    print('4. Menghapus Data Siswa') # Pemenuhan syarat keempat Delete
    print('5. Statistik Nilai') # Pemenuhan syarat kelima Best Practices
    print('6. Keluar')
    return input('\nPilih Menu (1-6): ') # memasukkan pilihan

# (1) A, membuat data
def buat_data(siswa): # pembuatan data siswa
    judul_daftar() # memanggil judul
    print('\nMenambah Data baru\n') # memasukkan data baru
    while True:
        nama = input('Nama Siswa: ').strip() # memasukkan nama siswa, strip digunakan untuk mencegah adanya spasi pada awal dan akhir nama sehingga memudahkan query
        if nama: # dari sini adalah validasi untuk nama dan nilai
            break
        print('Nama Tidak Boleh Kosong!')

    while True:
        masukan_nilai=input('Nilai Siswa (0 - 100): ')
        
        # error handling agar program tetap berjalan
        try:
            nilai = float (masukan_nilai)
            if 0<= nilai <= 100:
                break
            print('Nilai harus diantara 0 - 100 !')
        except ValueError:
            print('Masukkan Angka yang Benar !') # sampai kesini adalah untuk penanganan error
    
    
    
    # ini adalah paragraph untuk membuat list dalam bentuk dictionary
    new_id=len(siswa) + 1
    siswa.append({
        'id':new_id,
        'nama': nama,
        'nilai': nilai
    })
    
    # mencetak konfirmasi data sudah ditambahkan dan pilihan kembali ke Halaman Utama
    print(f'\nData siswa {nama} dengan nilai {nilai} telah ditambahkan!')
    input('\nTekan Enter untuk kembali ke Halaman Utama!')

# (2) B, menampilkan seluruh data dalam bentuk tabel sederhana   

def menampilkan_data(siswa):
    judul_daftar()
    print('\nDaftar Nilai Siswa\n')
    if not siswa:
        print('Belum ada data siswa.')
        
    else:
        tabel_umum(siswa)
    
        print()
             
    input('\nTekan Enter untuk kembali ke halaman utama!')

# fungsi untuk menentukan predikat (A-E)        
def dapatkan_predikat(nilai):
    if nilai >=90: return 'A'
    elif nilai >=80: return 'B'
    elif nilai >=70: return 'C'
    elif nilai >=60: return 'D'
    else: return 'E'

# (3) C, Memperbaharui data
def perbaharui_data(siswa):
    judul_daftar()
    print('\nMemperbaharui Data Siswa\n')
    
    if not siswa:
        print('Belum ada data siswa untuk diperbaharui.')
        input('\nTekan Enter untuk kembali ke halaman utama!')
        
    else:
        tabel_umum(siswa)
    
        print()
    
    # memperbaharui nama dan atau nilai siswa berdasarkan ID
    while True:
        masukan_id_siswa=input('Masukkan ID siswa yang akan diperbaharui: ')
        
        # validasi input untuk memastikan ID dan nilai yang dimasukkan valid
        # # error handling agar program tetap berjalan
        try:
            id_siswa = int(masukan_id_siswa)
            if 1 <= id_siswa <= len(siswa):
                break
            print(f'ID harus antara 1-{len(siswa)}')
        except ValueError:
            print('Masukkan ID yang benar (angka)!')
    # memperbaharui nama        
    murid = siswa[id_siswa - 1] # dikurangi 1 karena data dimulai dengan index nol
    print(f"\nData saat ini: {murid['nama']} - Nilai: {murid['nilai']}")
    
    print('\nKosongkan input jika tidak ingin mengubah')
    nama_baru=input(f'Nama baru[{murid['nama']}]: ').strip()
    if nama_baru: # ini kondisi utk mempertahankan nama yang lama jika ditekan "enter"
        murid['nama'] = nama_baru
    
    # memperbaharui nilai    
    while True:
        nilai_baru = input(f'Nilai baru [{murid['nilai']}]: ').strip()
        if not nilai_baru: # ini kondisi untuk mempertahankan nilai lama jika ditekan "enter"
            break
        
        # validasi nilai yang baru
        # error handling agar program tetap berjalan 
        try:
            nilai_baru = float(nilai_baru)
            if 0<= nilai_baru <= 100:
                murid['nilai'] = nilai_baru
                break
            print('Nilai harus diantara 0 - 100 !')
        except ValueError:
            print('Masukkan Angka yang Benar !')
    print('\n Data berhasil diperbaharui.')
    input('\nTekan Enter untuk kembali ke halaman utama!')

# (4) D, menghapus data    
def hapus_data(siswa):
    judul_daftar()
    print('\nMenghapus Data Siswa\n')
    
    # validasi data siswa ada atau tidak
    if not siswa:
        print('Belum ada data siswa untuk dihapus.')
        input('\nTekan Enter untuk kembali ke halaman utama!')
        return
    else:
        tabel_umum(siswa) # fungsi menampilkan format tabel yang konsisten di berbagai bagian program
    
        print()
    # validasi id siswa dan error handling
    while True:
        input_id_siswa=input('Masukkan ID siswa yang akan dihapus: ')
        try:
            check_id_siswa = int(input_id_siswa)
            if 1 <= check_id_siswa <= len(siswa):
                break
            print(f'ID harus antara 1-{len(siswa)}')
        except ValueError:
            print('Masukkan ID yang benar (angka)!')  
    murid = siswa[check_id_siswa - 1]
    print(f"\nData yang akan dihapus: {murid['nama']} - Nilai: {murid['nilai']}")
    
    # konfirmasi penghapusan data
    confirm = input('\nApakah yakin ingin dihapus? (y/n): ').lower()
    if confirm == "y":
        del siswa[check_id_siswa -1]
        
        # update id setelah dihapus
        for idx, murid in enumerate(siswa, start=1):
            murid['id'] = idx
    
        print('\nData Berhasil Dihapus!')
    else:
        print('\nPenghapusan dibatalkan.')
  
  # 5 E. Statistic Nilai Siswa      
def best_practice(siswa):
    judul_daftar()
    print('\nStatistik Nilai Siswa\n')
        
    if not siswa:
        print('Belum ada data siswa untuk dievaluasi.')
        input('\nTekan Enter untuk kembali ke halaman utama!')
        return
        
    # perhitungan statistik  nilai siswa      
    total = len(siswa)
    scores = [murid['nilai'] for murid in siswa]
    average = sum(scores) / total
    highest = max(scores)
    lowest= min(scores)

    # menentukan siswa terbaik

    siswa_terbaik=[murid for murid in siswa if murid['nilai']== highest]
   
    # menampilkan statistik siswa
    print(f'Jumlah Siswa: {total}')
    print(f'Rata-rata Nilai: {average: .2f}') # .2f digunakan untuk pembulatan ke 2 decimal
    print(f'Nilai Tertinggi: {highest}')
    print(f'Nilai Terendah: {lowest}')
    
    # menampilkan siswa terbaik
    print('\nSiswa dengan Nilai Tertinggi: ')
    for murid in siswa_terbaik:
        print (f"-|{murid['nama']} (Nilai: {murid['nilai']}, Predikat: {dapatkan_predikat(murid['nilai'])})")
    
    # menghitung distribusi predikat
    predikats = {'A': 0, 'B': 0, 'C': 0, 'D': 0, 'E': 0}
    for score in scores:
        predikat = dapatkan_predikat(score)
        predikats[predikat] += 1
    
    # menampilkan distribusi predikat
    print("\nDistribusi Predikat:")
    for predikat, count in predikats.items():
        print(f"{predikat}: {count} siswa ({count/total*100:.1f}%)")
    
    input("\nTekan Enter untuk kembali ke menu utama...")

# Table umum yang dibutuhkan dibeberapa function
def tabel_umum(siswa):
         # membuat judul daftar
        print("-"*65)
        print (f'|{'ID':^5} | {'Nama Siswa':^30} | {'Nilai':^10} | {'Predikat':^5} |')
        print("-"*65)
            
        # mencetak isi daftar
        for murid in siswa:
            predikat = dapatkan_predikat(murid['nilai'])
            print (f'|{murid['id']:^5} | {murid['nama']:^30} | {murid['nilai']:^10.2f} | {predikat:^8} |')
            
        print("-"*65)

# Fungsi di halaman utama
def main():
    siswa = []
    
    while True:
        choice = halaman_utama()
        
        if choice == '1':
            buat_data(siswa)
        elif choice == '2':
            menampilkan_data(siswa)
        elif choice == '3':
            perbaharui_data(siswa)
        elif choice == '4':
            hapus_data(siswa)
        elif choice == '5':
            best_practice(siswa)
        elif choice == '6':
            judul_daftar()
            confirm = input("\nApakah Anda yakin ingin keluar? (y/n): ").lower()
            if confirm == 'y':
                print("\nTerima kasih telah menggunakan program!")
                break
        else:
            print("\nPilihan tidak valid. Silakan pilih 1-6.")
            input("\nTekan Enter untuk melanjutkan...")

if __name__ == "__main__":
    main()