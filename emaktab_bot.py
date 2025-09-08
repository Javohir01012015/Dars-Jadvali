import requests
from telegram import Bot
from bs4 import BeautifulSoup

# 1. Bot token va chat id
TOKEN = "8435819732:AAEn-zY77LPUNhT2Am619vrbHP0OivW4Cqk"
CHAT_ID = -1002926216690
bot = Bot(token=TOKEN)

# 2. Cookie
cookie_header = "sst=c20bfb7e-cc48-43d8-ab1b-de31a9b7a112%7C08.09.2025%2014%3A44%3A24; _ym_uid=1757256266504417929; _ym_d=1757256266; a_r_p_i=14.1; t0=1000001130170; t1=; t2=; UZDnevnikAuth_a=Ft3HkivwmQOex%2FZBhMOrmg4ZVdaTZ8wIglfiNdAPVnPArUXHGVcsoUHWm8WLVwoCD5ltKTRVCMSpZs1%2B%2BKaNs6i2hBfeCLtY9xBHiRzncecJjkkW3gAizPE9jabWoGz0Dq9z7L4T3eFsjPqNjBToXFvP735ZrcJjWlC9eSkU6vBc93jlmfINHhoBOeX19UodGxNaVmo%2FQrvhYBecSSy1i6D3eA%2F63Bu%2BiKdrWRrNV0g6LZhGm7kSlak1%2FZaxgixpy1oWNQ%3D%3D; dnevnik_rr=False; _ym_isad=2; sst=c20bfb7e-cc48-43d8-ab1b-de31a9b7a112%7C09.09.2025%2013%3A32%3A20"

headers = {
    "Cookie": cookie_header,
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}

# 3. Jadvalni olish funksiyasi
def get_schedule_text():
    url = "https://emaktab.uz/userfeed"
    resp = requests.get(url, headers=headers)
    if resp.status_code != 200:
        return f"Xatolik: status code {resp.status_code}"

    soup = BeautifulSoup(resp.text, "html.parser")

    # Ehtimol jadval <div> yoki <table> da bo'ladi
    jadval_el = soup.find("div", class_="schedule") or soup.find("table")
    if not jadval_el:
        return "❌ Dars jadvali topilmadi."

    return jadval_el.get_text("\n", strip=True)

# 4. Telegramga yuborish
def send_schedule():
    text = get_schedule_text()
    bot.send_message(chat_id=CHAT_ID, text=text or "❌ Jadval bo'sh yoki topilmadi.")

if __name__ == "__main__":
    send_schedule()
