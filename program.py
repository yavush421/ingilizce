import random
import speech_recognition as sr
from googletrans import Translator
# Oyununuzun kodunu gönderin ve ödevi teslim etmeyi unutmayın
print("Merhaba ingilizce programımıza hoş geldiniz.")
zorluk = input("lütfen zorluk seviyesini seçiniz")

seviyeye_gore_kelimeler = {
    "kolay": ["kedi", "kopek", "elma", "sut", "gunes"],
    "orta": ["muz", "okul", "arkadas", "pencere", "sari"],
    "zor": ["teknoloji", "universite", "bilgi", "telaffuz", "hayal gucu"]
}
translator = Translator()
translated = translator.translate(kelime, dest="en")


if zorluk == "kolay":
    kelime == random.choice(seviyeye_gore_kelimeler["kolay"])
    print(kelime)
    
    if cevap.lower() == kelime.translate:
        puan += 5
        print(" Doğru")
        print("+5 puan")

        
elif zorluk == "orta":
    kelime == random.choice(seviyeye_gore_kelimeler["orta"])
    print(kelime)
    if cevap.lower() == kelime.translate:
        puan += 5
        print(" Doğru")
        print("+5 puan")

        
elif zorluk == "zor":
    kelime = random.choice(seviyeye_gore_kelimeler["zor"])
    print(kelime)
    if cevap.lower() == kelime.translate:
        puan += 5
        print(" Doğru")
        print("+5 puan")