#       Voice to PDF Item Report Generator (Improved)

# pip install SpeechRecognition pyaudio reportlab

import speech_recognition as sr
from reportlab.pdfgen import canvas

r = sr.Recognizer()
items = []

def listen():
    with sr.Microphone() as source:
        print("🎤 Speak (say 'exit' to finish)")
        r.adjust_for_ambient_noise(source, duration=0.5)  # background noise cut karta hai
        audio = r.listen(source)

        try:
            return r.recognize_google(audio).strip()
        except sr.UnknownValueError:
            print("❌ Samajh nahi aaya, fir se boliye")
            return ""
        except sr.RequestError:
            print("❌ Internet/Google API issue")
            return ""

def extract_item_and_price(text):
    words = text.split()
    price = ""
    name_words = []

    for w in words:
        clean = w.replace(',', '').replace('.', '')
        if clean.isdigit() and not price:
            price = clean
        elif w.lower() != "rs":
            name_words.append(w)

    return " ".join(name_words).strip(), price

# Main Loop
while True:
    text = listen()
    if not text:
        continue
    if text.lower() == "exit":
        break

    item_name, price = extract_item_and_price(text)

    if price and item_name:
        items.append((item_name, price))
        print(f"✅ Added: {item_name}  -  Rs {price}")
    else:
        print("⚠️ Item name aur price dono boliye, jaise: 'laptop 55000'")

# Generate PDF Report
if items:
    c = canvas.Canvas("Items_Report.pdf")
    c.setFont("Helvetica-Bold", 16)
    c.drawString(200, 800, "Item Report")

    c.setFont("Helvetica", 12)
    y = 770
    for i, (name, price) in enumerate(items, 1):
        c.drawString(50, y, f"{i}. {name}  -----------------  Rs {price}")
        y -= 20

        if y < 50:        # naya page agar items zyada ho
            c.showPage()
            c.setFont("Helvetica", 12)
            y = 800

    c.save()
    print("📄 Report Saved: Items_Report.pdf")
else:
    print("Koi item add nahi hua, PDF nahi banayi.")