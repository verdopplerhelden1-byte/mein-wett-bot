import os
import sys
import requests

# =================================================
# NOTIZEN / MEINE MERKZETTEL:
# Hier kannst du alles reinschreiben, was du willst!
# Wichtig ist nur, dass am Anfang der Zeile ein # steht.
# 
# Beispiel-Notiz: Strategie für späte Tore ab Minute 75.
# Einsätze: Immer 1% Bankroll.
# =================================================

# Automatische Installation der benötigten Bibliothek, falls sie fehlt
try:
    from telethon import TelegramClient, events
except ImportError:
    print("Installiere benötigte Telegram-Bibliothek (Telethon)...")
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "telethon"])
    from telethon import TelegramClient, events

# ================= CONFIGURATION =================
API_ID = 31616623
API_HASH = '96dd4525a64ea380236303d036ce6b54'
BOT_TOKEN = '8945144015:AAFOJ0DZeBOsPVG3iRroMI32nmGTd6R5PUo'
TARGET_CHAT_ID = -1003499382171
SOCCER_BOT_USERNAME = 'soccerscanner5_bot'
# =================================================

client = TelegramClient('late_goal_session', API_ID, API_HASH)

@client.on(events.NewMessage(chats=SOCCER_BOT_USERNAME))
async def my_event_handler(event):
    print(f"[Signal erkannt!] Neue Nachricht von @{SOCCER_BOT_USERNAME} empfangen.")
    
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": TARGET_CHAT_ID,
        "text": event.raw_text
    }
    try:
        requests.post(url, json=payload)
        print("Erfolgreich in die Elite-Gruppe weitergeleitet! ⚽🔥")
    except Exception as e:
        print(f"Fehler beim Senden: {e}")

print("==================================================")
print("  LateGoalSniperBot Weiterleitung aktiv! 🚀       ")
print("  Überwache jetzt exakt: @soccerscanner5_bot      ")
print("==================================================")

client.start()
client.run_until_disconnected()