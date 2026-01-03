import requests
import urllib.parse

def ai_deteksi():
  while True:
    print("="*20)
    print("   PENDETEKSI AI")
    print("="*20)
    
    teks = input("Masukan teks: ")
    hasil = urllib.parse.quote_plus(teks)
    req = requests.get(f"https://api.nekolabs.web.id/tools/ai-detector?text={hasil}").json()
    result = req.get('result')
    result_details = result.get('result')
    print(f"TULISAN AI :{round(result_details)}%")
    print(f"TULISAN MANUSIA :{100 - round(result_details)}%")
    lanjut = input("Lakukan lagi? y/n: ")
    if lanjut == "y":
      continue
    else:
      menu()


def link_foto():
  while True:
    print("="*20)
    print("FOTO KE LINK PUBLIC")
    print("="*20)
    letak_path = input("CONTOH: /storage/emulated/0/preview1.jpg \nMasukan path file foto:")
    buka = open(letak_path, "rb")
    req = requests.post('https://catbox.moe/user/api.php', data={'reqtype': 'fileupload'}, files={'fileToUpload': buka})
    print(f"ini link fotonya: {req.text}")
    lanjut = input("Lakukan lagi? y/n: ")
    if lanjut == "y":
      continue
    else:
      menu()
    lanjut = input("Lakukan lagi? y/n: ")
    if lanjut == "y":
      continue
    else:
      menu()


def pendeteksi_porno():
  while True:
    print("="*25)
    print("PENDETEKSI NSFW DARI FOTO")
    print("="*25)
    
    buka = open(input("masukan path file FOTO: "), "rb")
    req = requests.post('https://catbox.moe/user/api.php', data={"reqtype": "fileupload"}, files={"fileToUpload": buka})
    print("TUNGGU SEBENTAR")
    link = req.text
    url = f"https://api.nekolabs.web.id/tools/nsfw/checker?imageUrl={link}"
    req_url = requests.get(url).json()
    data_req = req_url.get("result")
    label = data_req.get("labelName").lower()
    if label == 'porn':
      print('foto berisi NSFW/18+')
    else:
      print("tidak ada 19+ di foto")
    lanjut = input("Lakukan lagi? y/n: ")
    if lanjut == "y":
      continue
    else:
      menu()

  
def menu():
  print(r"""  _______ ____   ____  _       _____      
 |__   __/ __ \ / __ \| |     / ____|     
    | | | |  | | |  | | |    | (___       
    | | | |  | | |  | | |     \___ \      
    | | | |__| | |__| | |____ ____) |     
  __|_|  \____/ \____/|______|_____/      
 |  __ \               | |                
 | |__) |__ _ _ __   __| | ___  _ __ ___  
 |  _  // _` | '_ \ / _` |/ _ \| '_ ` _ \ 
 | | \ \ (_| | | | | (_| | (_) | | | | | |
 |_|  \_\__,_|_| |_|\__,_|\___/|_| |_| |_|
                                          
                         by:AgusJawir                          """)
  print("1. Pendeteksi Ai")
  print("2. Foto Ke Url")
  print("3. Pendeteksi 18+ Dari Foto")
  try:
    pilih = int(input("Pilih 1/2/3: "))
    if pilih == 1:
      ai_deteksi()
    elif pilih == 2:
      link_foto()
    elif pilih == 3:
      pendeteksi_porno()
    else:
      print("pilihan tidak ada!")
  except ValueError:
    print("harus angka!")
menu()