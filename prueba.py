import datetime
import os

usuario = os.getenv('USER')
hora = datetime.datetime.now().strftime("%H:%M")

print(f"\n🚀 ¡Sistema listo, {usuario}!")
print(f"Son las {hora} y tu entorno Linux está funcionando al 100%.\n")
