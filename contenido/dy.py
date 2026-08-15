from yt_dlp import YoutubeDL
from ayuda import mostrar

print("""
\033[97m
 ██████╗ █████╗ ███╗   ███╗██╗██╗      █████╗
██╔════╝██╔══██╗████╗ ████║██║██║     ██╔══██╗
██║     ███████║██╔████╔██║██║██║     ███████║
██║     ██╔══██║██║╚██╔╝██║██║██║     ██╔══██║
╚██████╗██║  ██║██║ ╚═╝ ██║██║███████╗██║  ██║
 ╚═════╝╚═╝  ╚═╝╚═╝     ╚═╝╚═╝╚══════╝╚═╝  ╚═╝

🎵 DESCARGADOR DE AUDIOS Y VIDEOS 🎬

👑 CAMILA LA REINA 👑
\033[0m
""")
print()
opcion = input("descargar audio o video o escribe help si necesitas saber donde queda la descarga y como moverla a tu sistema?: ").lower()
if opcion == "video":
   url = input("escribe url del video: ")
   op1 = {"format": "best",
          "outtmpl": "%(id)s.%(ext)s",
          "noplaylist": True,
          "quiet": False,
   }

   try:
       video = YoutubeDL(op1)
       video.download([url])
       print("video descargado........")
   except Exception as e:
       print(f"hubo un error al descargar video: {e}")

elif opcion == "audio":
     url = input("escribe url: ")
     op2 = {"format": "bestaudio",
            "outtmpl": "%(title)s.%(ext)s",
            "noplaylist": True,
            "quiet": False,
     }
     try:
        video = YoutubeDL(op2)
        video.download([url])
        print("audio descargado.....")
     except Exception as e:
        print(f"hubo un error: {e}")

elif opcion == "help":
     print("==================================================")
     print("==================================================")
     print()
     mostrar()
     print()
     print("==================================================")
     print("==================================================")
else:
    print("no es una opcion")
