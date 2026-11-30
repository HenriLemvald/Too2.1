#7. Pikkus: Küsi inimese pikkus sentimeetrites ja teata, kas ta on lühike, keskmise pikkusega või pikk. Piirid pane ise paika ja kirjuta need programmi algusesse kommentaarina.
#lühike – alla 160 cm, keskmine – 160–180 cm, pikk – üle 180 cm

pikkus = float(input("Pikkus: "))

if pikkus < 160:
    print("lühike")
elif pikkus <= 180:
    print("keskmise pikkusega")
else:
    print("pikk")


#5. C ja F: Kasutaja valib, kummas suunas teisendada (C → F või F → C), ja sisestab temperatuuri. Valemid: F = C × 9 / 5 + 32 ja C = (F − 32) × 5 / 9.

suund = input("Suund (C/F): ").strip().upper()
temp = float(input("Temperatuur: "))

if suund == "C":
    f = temp * 9 / 5 + 32
    print(f"{temp:g} °C = {f:.1f} °F")
elif suund == "F":
    c = (temp - 32) * 5 / 9
    print(f"{temp:g} °F = {c:.1f} °C")
else:
    print("Vale valik! Sisesta C või F.")

#1. Allahindlus: Küsi toote alghind. Kui alghind on üle 700 euro, arvuta hind 30% soodustusega, muidu jääb hind samaks. Kuva lõplik hind kahe komakohaga.

alghind = float(input("Alghind: "))

if alghind > 700:
    hind = alghind * 0.7   # 30% soodustus
else:
    hind = alghind

print(f"Lõplik hind: {hind:.2f} €")

#8. Juku: a) Programm küsib eesnime. Kui nimi on Juku (ka JUKU või juku), kuvatakse „Lähme Jukuga kinno!“, muidu „Täna kinno ei minda“. Kui nimi on kirjutatud ainult suurtähtedega, lisa „Ära karju, Juku!“.
# b) Kui kinno läheb Juku, küsi tema vanus ja vali pilet: alla 6 – tasuta, 6–14 – lastepilet, 15–65 – täispilet, üle 65 – sooduspilet, alla 0 või üle 100 – viga andmetes. Kontrolli enne isdigit()-ga, et vanus on täisarv.

nimi = input("Nimi: ").strip()

if nimi.lower() == "juku":
    if nimi.isupper():
        print("Lähme Jukuga kinno! Ära karju, Juku!")
    else:
        print("Lähme Jukuga kinno!")

    # b) osa – pileti valik
    vanus_tekst = input("Vanus: ").strip()

    if vanus_tekst.lstrip("-").isdigit():
        vanus = int(vanus_tekst)
        if vanus < 0 or vanus > 100:
            print("viga andmetes")
        elif vanus < 6:
            print("tasuta")
        elif vanus <= 14:
            print("lastepilet")
        elif vanus <= 65:
            print("täispilet")
        else:
            print("sooduspilet")
    else:
        print("Vanus peab olema täisarv!")
else:
    print("Täna kinno ei minda")

#18. Kalkulaator: Kasutaja sisestab kaks arvu ja tehte (+, -, *, /). Programm kuvab tulemuse. Tundmatu tehtemärgi korral kuva veateade. Nulliga jagamisel kuva arusaadav teade, mitte Pythoni viga.

a = float(input("Esimene arv: "))
tehe = input("Tehe (+, -, *, /): ").strip()
b = float(input("Teine arv: "))

if tehe == "+":
    print(f"Tulemus: {a + b:g}")
elif tehe == "-":
    print(f"Tulemus: {a - b:g}")
elif tehe == "*":
    print(f"Tulemus: {a * b:g}")
elif tehe == "/":
    if b == 0:
        print("Nulliga jagada ei saa!")
    else:
        print(f"Tulemus: {a / b:g}")
else:
    print("Tundmatu tehe")