# Decyzje, które można zmierzyć

Zacznij od tych wartości, gdy produkt nie ma własnych odpowiedników. Token to nazwana wartość wspólna dla wielu widoków. Przykład to 16 px → odstęp między polami → odstęp w formularzu adresu. Profil to zestaw decyzji dla danego rodzaju zadania. Zapisz go przed próbą. Inna marka może wszędzie stosować proste narożniki.

## Profile wyjściowe

- Aplikacja internetowa. Zacznij od kontrolki o wysokości 40 px, formularza do 32rem i strony do 80rem. Umieść etykiety blisko wartości.
- Gęsty układ. Przy obsłudze myszą dopuść kontrolki 32 px i tekst 14/20 w wierszach. Dane mogą zająć 96rem lub całe okno. Na urządzeniach hybrydowych zachowaj tryb dotykowy.
- Czytanie. Zacznij od tekstu 16/24 i szerokości 65ch. Policz znaki ze spacjami i interpunkcją w pięciu pełnych wierszach. Celuj w 50–75 znaków, jeśli jest miejsce.
- Strona publiczna. Zarezerwuj 40/48 dla głównego hasła. Oferta, koszt i działanie powinny pozostać razem po ukryciu zdjęcia.
- Mobilna strona. Zacznij od 320 px CSS, projektuj przy 390. Zachowaj tekst 16/24. Wypróbuj kontrolki 48 px z aktywnym obszarem co najmniej 44 × 44 px dla dotyku.
- Aplikacja natywna. Skorzystaj z systemowych stylów i skalowania tekstu. W układach w punktach wypróbuj cele 44 × 44 pt i tekst 17 pt. Dla jednostek zależnych od gęstości użyj celów 48 × 48 dp i tekstu 16 sp. Nie przeliczaj tych liczb wprost na piksele strony.

## Typografia

16/24 oznacza pismo 16 px z odstępem 24 px między liniami bazowymi przy ustawieniach domyślnych. Stosuj rozmiary względne i pozwól na skalowanie. Zacznij od 12/16 dla przypisów, 14/20 dla etykiet, 16/24 do czytania oraz 20/28, 24/32 i 32/40 dla nagłówków. Zacznij od grubości 400 i 600. Wypróbuj 500 dla etykiet lub 700 dla wyróżnień. Zachowaj naturalne odstępy liter w tekście.

| ID | Próba | Warunek zaliczenia | Dowód |
|---|---|---|---|
| TYPE-01 | Sprawdź użyte kroje dla każdej roli. Wyłącz główny plik. | Jeden krój podstawowy. Dodatkowy ozdobny lub stałej szerokości ma własne zadanie. Zastępstwo zachowuje czytelność. | Faktyczne kroje i widok zastępczy. |
| TYPE-02 | Odczytaj I l 1, O 0, ąęłż, ceny i kody. | Znaki da się odróżnić. Miejsca dziesiętne w porównaniach są wyrównane. Nie brakuje znaków. | Próbka w obu językach. |
| TYPE-03 | Wypisz rozmiar, grubość, interlinię i odstęp liter według roli. | Każdy zestaw pasuje do roli. Instrukcje nie używają najdrobniejszego pisma. Użyte grubości pochodzą z plików kroju. | Spis ról i wczytanych grubości. |
| TYPE-04 | Przeczytaj akapit i powiększ nagłówki. | Długość wiersza pasuje do profilu. Widać ostatni wiersz, znaki nad literami i jednostki. Na szerokim ekranie tekst nie tworzy zbędnego wąskiego słupka. | Liczby znaków i podział wierszy. |
| TYPE-05 | Porównaj motywy w zwykłym rozmiarze i po powiększeniu. | Role pozostają rozróżnialne. Zmieniaj grubość lub interlinię po sprawdzeniu olśnienia, kolizji i kontrastu. | Pary wycinków i wyniki kontrastu. |

## Przestrzeń i kształt

Stosuj krok 4 px i rytm 8 px. Wypróbuj 0, 2, 4, 6, 8, 12, 16, 20, 24, 32, 40, 48, 64, 80 i 96 px. Zostaw 2 i 6 na drobne korekty optyczne. Zacznij od promieni 4 px dla znaczników, 8 dla kontrolek, 12 dla kart i 16 dla okien. Na stykach użyj prostych krawędzi, a dla kół pełnego zaokrąglenia. Wypróbuj obramowanie 1 px i obrys fokusu 2 px z odstępem 2 px.

| ID | Próba | Warunek zaliczenia | Dowód |
|---|---|---|---|
| VIS-01 | Ukryj kolory i odczytaj widok po kolei. | Cel, bieżący obiekt i następny krok wyróżniają się. Każdy konkurujący akcent ma uzasadnienie. | Pierwsze trzy zauważone elementy i zamierzona kolejność. |
| VIS-02 | Zmierz odstępy w grupach i między nimi. | Powiązane elementy są bliżej siebie lub mają równie czytelną granicę. Porównaj powtarzalne odstępy w tym samym kontekście. Źródło tokenów sprawdź osobno w SYS-02. | Pary odległości i widok grup. |
| VIS-03 | Nałóż prowadnice na tytuły, pola, liczby i ikony. | Wspólne krawędzie i linie bazowe są równe. Uzasadnij korekty optyczne. Treść przycisku wygląda na wyśrodkowaną także z akcentami. | Współrzędne i powiększony wycinek. |
| VIS-04 | Sprawdź zagnieżdżone łuki, brzegi i obrys fokusu. | Dla równoległych łuków użyj max(0, promień zewnętrzny − odsunięcie z brzegiem). Przy 16 px i odsunięciu 4 px otrzymasz 12 px. Obrys mieści się w całości. | Odsunięcie, promienie i widok fokusu. |
| VIS-05 | Usuń cienie. Porównaj najechanie, nacisk, wybór, blokadę, oczekiwanie i błąd. | Warstwy są rozróżnialne. Ikony zachowują sens i grubość kreski. Każdy stan ma wskazówkę i właściwe działanie. | Zestaw stanów i kolejność warstw. |
| VIS-06 | Przytnij każdy obraz przy skrajnych szerokościach. Wyłącz obrazy. | Widać temat zdjęcia. Tekst jest czytelny. Miejsce pozostaje zarezerwowane, a ważne fakty są dostępne. | Kadry i przebieg ładowania. |

## Układ

Wypróbuj 4, 8 i 12 kolumn, marginesy zewnętrzne 16, 24 i 32 px oraz odstępy 16, 20 i 24 px. Zmień układ, gdy treść przestaje mieścić się w kontenerze. Dla krótkiego formularza wystarczy jedna kolumna.

| ID | Próba | Warunek zaliczenia | Dowód |
|---|---|---|---|
| LAY-01 | Zmieniaj osobno szerokość okna i paneli. Sprawdź każdy próg oraz piksel poniżej i powyżej. | Kolejność czytania jest jasna. Sprawdź obie krawędzie, ukryte przepełnienie, zawijanie i przewijanie wewnątrz każdego rodzica. | Szerokości i granice elementów. |
| LAY-02 | Obróć ekran, zmniejsz wysokość i otwórz klawiaturę ekranową. | Pole, błąd i ostatnia czynność są dostępne bez utraty danych. Stałe paski uwzględniają krawędzie urządzenia. | Nagranie do wysłania formularza. |
| LAY-03 | Dotknij brzegów sąsiednich przycisków i przejdź na mysz. | Pola dotyku odpowiadają profilowi. Nie zachodzą na siebie ani nie uruchamiają sąsiada. Główne działania nie wymagają najechania. | Mapa trafień i faktyczne cele. |
| LAY-04 | Użyj długiego identyfikatora bez spacji i dwukrotnie dłuższych etykiet. | Wartość można odczytać lub skopiować w całości. Tabela przewija się lokalnie z nagłówkami. Menu wychodzi poza komórkę. | Pełna wartość i otwarte menu. |
| LAY-05 | Włącz ograniczenie ruchu i kolory systemowe. Powiększ tekst systemowy. | Informacja jest dostępna bez ruchu, własnego koloru i stałego rozmiaru pisma. Przerwane przejście kończy się we właściwym stanie. | Ustawienia i stan końcowy. |
