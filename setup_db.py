import mysql.connector

def setup_database():
    print("Menghubungkan ke Aiven Cloud...")
    try:
        db = mysql.connector.connect(
            host="mysql-f8a6b71-yulidakawetang-4a16.c.aivencloud.com",
            port=28330,
            user="avnadmin",
            password="AVNS_bipiu6RLDjTHSwo5HAZ", 
            database="defaultdb"
        )
        cursor = db.cursor()

        print("Membuat tabel 'lokasi'...")
        cursor.execute("DROP TABLE IF EXISTS rute")
        cursor.execute("DROP TABLE IF EXISTS lokasi")
        
        cursor.execute("""
            CREATE TABLE lokasi (
                nama VARCHAR(255) PRIMARY KEY,
                kategori VARCHAR(100),
                area VARCHAR(100),
                tiket VARCHAR(100),
                jam_buka VARCHAR(100),
                rating VARCHAR(50),
                fasilitas TEXT,
                transportasi TEXT,
                tips TEXT,
                deskripsi TEXT
            )
        """)

        print("Membuat tabel 'rute'...")
        cursor.execute("""
            CREATE TABLE rute (
                id INT AUTO_INCREMENT PRIMARY KEY,
                asal VARCHAR(255),
                tujuan VARCHAR(255)
            )
        """)

        print("Memasukkan data sampel Edinburgh...")
        # Data sampel lokasi
        data_lokasi = [
            ("Edinburgh Castle", "Sejarah", "Old Town", "£19.50", "09:30 - 17:00", "4.6/5", "Toilet, Cafe, Toko Suvenir", "Bus 35, Jalan kaki dari stasiun Waverley", "Beli tiket online agar tidak antre", "Kastil bersejarah ikonik di atas gunung berapi yang sudah mati."),
            ("Royal Mile", "Jalan Bersejarah", "Old Town", "Gratis", "24 Jam", "4.7/5", "Restoran, Toko, Pub", "Bus 35, 8, 9", "Gunakan sepatu yang nyaman karena jalanan berbatu", "Jalan utama di Old Town yang menghubungkan Kastil Edinburgh dan Istana Holyroodhouse."),
            ("Arthur's Seat", "Alam & Pendakian", "Holyrood Park", "Gratis", "24 Jam", "4.8/5", "Parkir", "Bus 14, 30", "Bawa air minum dan jaket penahan angin", "Puncak utama dari kelompok bukit di Edinburgh yang menawarkan pemandangan kota 360 derajat."),
            ("National Museum of Scotland", "Museum", "Chambers Street", "Gratis", "10:00 - 17:00", "4.9/5", "Toilet, Cafe, WiFi Gratis", "Bus 23, 27, 41", "Kunjungi atap museum untuk pemandangan indah", "Museum yang berisi koleksi sejarah, sains, dan budaya Skotlandia dan dunia.")
        ]
        
        sql_lokasi = "INSERT INTO lokasi (nama, kategori, area, tiket, jam_buka, rating, fasilitas, transportasi, tips, deskripsi) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"
        cursor.executemany(sql_lokasi, data_lokasi)

        # Data sampel rute (grafik keterhubungan untuk algoritma BFS Anda)
        data_rute = [
            ("Edinburgh Castle", "Royal Mile"),
            ("Royal Mile", "Edinburgh Castle"),
            ("Royal Mile", "National Museum of Scotland"),
            ("National Museum of Scotland", "Royal Mile"),
            ("Royal Mile", "Arthur's Seat"),
            ("Arthur's Seat", "Royal Mile")
        ]
        
        sql_rute = "INSERT INTO rute (asal, tujuan) VALUES (%s, %s)"
        cursor.executemany(sql_rute, data_rute)

        db.commit()
        print("Selesai! Database cloud Anda sudah siap digunakan.")

    except mysql.connector.Error as err:
        print(f"Error: {err}")
    finally:
        if 'db' in locals() and db.is_connected():
            cursor.close()
            db.close()

if __name__ == "__main__":
    setup_database()