import os  
from flask import Flask, render_template_string, request
import mysql.connector
import time

app = Flask(__name__)

def ambil_data_dari_db():
    try:
      
        db = mysql.connector.connect(
            host="mysql-f8a6b71-yulidakawetang-4a16.c.aivencloud.com",
            port=28330,
            user="avnadmin",
            password="AVNS_bipiu6RLDjTHSwo5HAZ",
            database="defaultdb"
        )
        cursor = db.cursor(dictionary=True)
        
        cursor.execute("SELECT * FROM lokasi")
        lokasi_data = cursor.fetchall()
        edinburgh_info = {row['nama']: row for row in lokasi_data}
        
        edinburgh_graph = {nama: [] for nama in edinburgh_info.keys()} 
        cursor.execute("SELECT asal, tujuan FROM rute")
        for row in cursor.fetchall():
            if row['asal'] in edinburgh_graph:
                edinburgh_graph[row['asal']].append(row['tujuan'])
                
        db.close()
        return edinburgh_graph, edinburgh_info
    except mysql.connector.Error as err:
        print(f"Error Database: {err}")
        return {}, {}

def search_bfs(graph, data_info, start_node, target):
    visited = []
    queue = [start_node]
    start_time = time.perf_counter()
    
    while queue:
        node = queue.pop(0)
        if node not in visited:
            visited.append(node)
            
            if target.lower() in node.lower():
                waktu = time.perf_counter() - start_time
                return True, waktu, data_info[node]
            
            for neighbour in graph.get(node, []):
                if neighbour not in visited:
                    queue.append(neighbour)
                    
    return False, time.perf_counter() - start_time, None

html_beranda = """ ... isi HTML beranda kamu ... """
html_hasil = """ ... isi HTML hasil kamu ... """

@app.route('/')
def beranda():
    return render_template_string(html_beranda)

@app.route('/search')
def halaman_pencarian():
    kata_kunci = request.args.get('q')
    if not kata_kunci:
        return render_template_string(html_beranda)
        
    edinburgh_graph, edinburgh_info = ambil_data_dari_db()
    if not edinburgh_graph:
        return render_template_string(html_hasil, query=kata_kunci, db_error=True)

    titik_awal = "Edinburgh Castle"
    ditemukan, waktu, info_lokasi = search_bfs(edinburgh_graph, edinburgh_info, titik_awal, kata_kunci)
        
    return render_template_string(
        html_hasil, 
        query=kata_kunci,
        ditemukan=ditemukan, 
        waktu=waktu,
        data=info_lokasi
    )

if __name__ == '__main__':
  
    port = int(os.environ.get("PORT", 5000))
    
    app.run(host='0.0.0.0', port=port)