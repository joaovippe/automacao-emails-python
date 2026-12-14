import pyautogui as pg
import time
import os
from dotenv import load_dotenv

pg.PAUSE = 1
pg.FAILSAFE = True

# Abrir o Outlook
pg.press("win")
pg.write("Outlook", interval=0.1)
pg.press("enter")

time.sleep(14)

# Criar um novo e-mail
pg.click(x=144, y=170)
time.sleep(3)

# Preencher o destinatário
load_dotenv()
destinatario = os.getenv("EMAIL_DESTINATARIO")
pg.write(destinatario, interval=0.1)
pg.press("tab", presses=3, interval=0.5)

# Preencher o assunto
pg.write("Teste de automacao Python", interval=0.1)

# Preencher a mensagem
pg.press("tab")
pg.write(
    "Este e um e-mail de teste enviado por uma automacao em Python.", interval=0.05
)

# Enviar o e-mail
# Enviar o e-mail
time.sleep(3)
pg.click(x=92, y=390)
