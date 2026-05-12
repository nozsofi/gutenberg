import requests
import csv


def gutendex_adatgyujto():
    # Kezdő URL a magyar nyelvű könyvekhez
    url = "https://gutendex.com/books/?languages=hu"
    talalatok = []
    oldal_szamlalo = 1
    max_oldal = 4

    print("Adatgyűjtés megkezdése...")

    while url and oldal_szamlalo <= max_oldal:
        print(f"{oldal_szamlalo}. oldal letöltése: {url}")

        try:
            valasz = requests.get(url)
            valasz.raise_for_status()  # Hiba ellenőrzése
            adatok = valasz.json()
        except Exception as e:
            print(f"Hiba történt a lekérés során: {e}")
            break

        konyvek = adatok.get("results", [])

        for konyv in konyvek:
            # 1. Cím kinyerése
            cim = konyv.get("title", "")

            # 2. Szerzők összefűzése vesszővel
            szerzok_listaja = konyv.get("authors", [])
            szerzo_nevek = [a.get("name", "") for a in szerzok_listaja]
            szerzok_string = ", ".join(szerzo_nevek)

            # 3. Összefoglalók összefűzése sortöréssel
            summaries_list = konyv.get("summaries", [])
            summaries_string = "\n".join(summaries_list)

            # Rekord összeállítása
            talalatok.append({
                "page": oldal_szamlalo,
                "title": cim,
                "authors": szerzok_string,
                "summaries": summaries_string
            })

        # Következő oldal URL-jének beállítása és számláló növelése
        url = adatok.get("next")
        oldal_szamlalo += 1

    # Mentés CSV fájlba
    if talalatok:
        mezok = ["page", "title", "authors", "summaries"]
        try:
            with open("talalatok.csv", "w", encoding="utf-8-sig", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=mezok)
                writer.writeheader()
                writer.writerows(talalatok)
            print(f"\nSikeres mentés! Összesen {len(talalatok)} könyv mentve a 'talalatok.csv' fájlba.")
        except IOError as e:
            print(f"Hiba a fájl mentésekor: {e}")
    else:
        print("Nem érkezett adat, a fájl nem készült el.")


if __name__ == "__main__":
    gutendex_adatgyujto()