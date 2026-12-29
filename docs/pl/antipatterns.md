# Antywzorce

Unikaj powielania rozwiązań z przyzwyczajenia. Sam kolor, krój pisma czy układ nie jest wadą. Gęsta tabela może ułatwiać porównanie. Wielki tytuł może nadać plakatowi rytm. Oceń, co ten wybór daje w konkretnym produkcie. Z wyglądu ekranu nie da się ustalić, kto go stworzył.

## Kiedy zachować świadomy wybór

1. Nazwij zadanie lub zamierzone wrażenie. Uwzględnij treść, odbiorcę i kierunek wizualny. Kampania może zaskakiwać. Ostrzeżenie o zagrożeniu musi być łatwe do zauważenia.
2. Gdy efekt jest niejasny, porównaj dwa warianty na prywatnej kopii. Zmień jedną rzecz. Zachowaj te same dane, rozmiar i stan. Spróbuj usunąć, zastąpić lub wzmocnić element. Uproszczenie służy do porównania.
3. Wskaż, co każdy wariant zyskuje i traci. Zachowaj bardziej wyrazisty, jeśli spełnia swój cel i pozwala wykonać zadanie. Gdy oba działają i jeden bardziej Ci się podoba, zapisz to jako sugestię. Styl nie usprawiedliwia fałszywej informacji, utraty funkcji ani naruszenia dostępności.
4. Zapisz identyfikator AP, miejsce, stan, zamierzony efekt i obserwację. Jeden przykład może reprezentować identyczne użycia w tej samej roli. Inne role i stany sprawdź osobno. Po zmianie kontekstu wróć do decyzji.

Przed porównaniem powiedz, jaką różnicę spodziewasz się zobaczyć. Na przykład w programie festiwalu przejście od jasnego nieba do granatu może łączyć koncerty dzienne i nocne w jedną opowieść. Sprawdź, czy zmiana barwy pokrywa się z porą występów również po zawinięciu listy na telefonie. Jeśli nie, porzuć to uzasadnienie. Sam gradient może wciąż działać jako dekoracja. Nie przypisuj mu pomocy w wyborze godziny bez dowodu.

## Jak zapisać wynik

PASS oznacza spełnienie warunku w badanym przypadku. Dla świadomego wyjątku dopisz do obserwacji „Wyjątek”, powód i dowód. Oczywistą funkcję pokaż bezpośrednio. Sporny wyjątek wymaga dowodów z obu wariantów. FAIL wymaga konkretnej szkody lub złamanego wymagania. Samo ostrzeżenie narzędzia nie wystarcza. Gdy brakuje potrzebnego dowodu, użyj BLOCKED. Zaplanowaną próbę oznacz UNTESTED. Gdy wzorzec nie występuje, uzasadnij N/A i dołącz spis. Różne wyniki rozdziel na osobne przypadki.

**Przykład AP-06.** Nad tytułem „Zamówienia” widnieje słowo „Zamówienia”. Pierwsze zamówienie wypada przez to poza ekran. Po usunięciu powtórzenia widać je bez utraty kontekstu. Wynik FAIL. W dwóch podobnych raportach nad tytułem widnieją różne okresy. Bez dat trudno odróżnić raporty. Jeśli osobna linia zachowuje pełne daty przy 320 px i poprawną kolejność odczytu, zapisz PASS z uzasadnieniem. Zachowaj oba warianty i odczyt dat.

## Treść i wiarygodność

| ID | Próba | Warunek zaliczenia | Dowód |
|---|---|---|---|
| AP-01 | Zweryfikuj liczby, opinie i znaki klientów. | Każde twierdzenie ma źródło zgodne z zakresem i okresem. Dane przykładowe są wyraźnie oznaczone przy wyniku. Zmyślenie to FAIL. Brak źródła to BLOCKED. W obu przypadkach wstrzymaj publikację twierdzenia. | Treść i potwierdzenie bez danych prywatnych. |
| AP-02 | Uruchom obiecaną demonstrację. | Widać działanie i wynik. Sam opis nosi nazwę instrukcji lub opisu. Przycisk otwiera zapowiedziany materiał. | Etykieta, czynność i widoczny rezultat. |
| AP-03 | Odszukaj atrapy zdjęć, awatarów i logotypów. | Roboczy obraz nie udaje gotowego materiału. Inicjały mogą identyfikować osobę. Jeśli produkt obsługuje zdjęcia, sprawdź też brak zdjęcia i błąd pobierania. | Źródło materiału lub widoki zastępcze. |
| AP-04 | Zmień stan przy odznace, kropce lub liczniku. | Oznaczenie odpowiada danym i pomaga w decyzji. Po zmianie lub utracie połączenia nie sugeruje fałszywej aktywności. | Znaczenie, dane i widok przed zmianą i po niej. |
| AP-05 | Przeczytaj same nagłówki i wskaż, dokąd prowadzą. | Zamiast ciągu ogólników widać temat lub wynik. Podobne sekcje mają różne zadania. Zachowaj potrzebne nazwy fachowe. | Nagłówki i odpowiadające im miejsca. |

## Hierarchia i układ

| ID | Próba | Warunek zaliczenia | Dowód |
|---|---|---|---|
| AP-06 | Zakryj nadtytuły, etykiety i powtórzone instrukcje. | Dodatkowa linia pomaga rozróżnić treść, podjąć decyzję lub nadaje tekstowi zamierzony rytm. Powtórzenie nie przesłania zadania. | Widok z linią i bez niej oraz różnica w znaczeniu. |
| AP-07 | Wskaż zadanie i kolejno zasłoń konkurujące bloki. | Główna decyzja pozostaje czytelna. Każdy mocny akcent ma własny cel. Gęsta tabela pozwala porównać potrzebne dane. | Kolejność zauważonych elementów i zachowane porównania. |
| AP-08 | Usuń kolejne obramowania i karty w kartach. | Pozostają granice potrzebne do rozpoznania grupy, wyboru lub przenoszenia albo wynikające z zamierzonej kompozycji. Sprawdź też prostą listę zamiast siatki jednakowych kart. | Dwa układy i granice, przy których można się pomylić. |
| AP-09 | Porównaj kolorowe paski na zaokrąglonych blokach. | Pasek oznaczający wybór lub błąd zmienia się razem ze stanem i ma odpowiednik poza kolorem. Ozdoby nie da się pomylić ze statusem. | Dwa stany oraz ich rozpoznawalne oznaczenia. |
| AP-10 | Porównaj kształt i cień pól, przycisków i powierzchni. | Widać, co można nacisnąć i co zasłania inne elementy. Wspólny promień jest dopuszczalny, jeśli role pozostają czytelne. | Te same role w spoczynku i po użyciu. |

## Typografia i grafika

| ID | Próba | Warunek zaliczenia | Dowód |
|---|---|---|---|
| AP-11 | Usuń kolorową kursywę z wyróżnionego słowa. | Akcent wskazuje ważne znaczenie lub realizuje zamierzony rytm kompozycji. Sprawdź to również po zmianie języka, jeśli jest dostępna. | Obie wersje i powód wyboru słowa. |
| AP-12 | Zastąp pismo o stałej szerokości zwykłym krojem produktu. | Stała szerokość ułatwia porównywanie, przepisywanie lub nadaje tekstowi charakter. Etykiety zachowują czytelność. | Próbka, rola tekstu i wynik porównania. |
| AP-13 | Porównaj emoji w roli ikony z podpisem lub ikoną z zestawu. | Znaczenie, nazwa dostępna i wygląd są spójne na obsługiwanych platformach. Emoji wybierane jako reakcja stanowią treść. | Porównanie wyglądu i odczytanej nazwy. |
| AP-14 | Ukryj ilustrację, zachowując podpis. | Obraz pokazuje relację, kolejność, nastrój albo istotny motyw marki. Etykiety wykresów nadal pomagają odczytać dane. | Co można wyjaśnić z obrazem i bez niego. |
| AP-15 | Zmierz blady tekst na rzeczywistym tle. | Tekst spełnia właściwy próg po nałożeniu wszystkich warstw. Dla stron stosuj A-1.4.3 wraz z jego wyjątkami. Dla aplikacji użyj wymagań platformy. | Najsłabsza para kolorów, rozmiar, grubość i wynik pomiaru. |

## Kolor i ruch

| ID | Próba | Warunek zaliczenia | Dowód |
|---|---|---|---|
| AP-16 | Zastąp gradient, zwłaszcza fioletowy, jednolitą barwą. | Przejście kolorów ma określone znaczenie lub wspiera kierunek wizualny. Najmniej czytelny fragment tekstu zachowuje wymagany kontrast. | Dwie wersje, rola koloru i pomiar tekstu, jeśli występuje. |
| AP-17 | Wyłącz osobno poświatę, neon i dekoracyjną siatkę. | Każdy efekt wspiera orientację lub zamierzoną kompozycję. Sprawdź, czy linie siatki rzeczywiście pomagają ustawiać obiekty, jeśli to ich cel. | Porównanie kolejności uwagi lub położenia obiektów. |
| AP-18 | Zastąp rozmytą, przezroczystą warstwę kryjącym tłem. | Prześwit zachowuje potrzebny kontekst lub zamierzone wrażenie głębi. Przy przesuwaniu treści tło nie utrudnia odczytu ani obsługi. | Oba warianty i najmniej korzystne tło. |
| AP-19 | Zatrzymaj pulsowanie, miganie lub samoczynne przewijanie. | Ruch komunikuje zmianę lub ma konkretny cel artystyczny. Sprawdź ograniczenie ruchu oraz wymagane sterowanie, w tym A-2.2.2 na stronach. | Nagranie, ustawienia i wynik zatrzymania. |
| AP-20 | Przewiń szybko i przejdź klawiaturą przez animowane sekcje. | Animacja wejścia nie każe czekać na treść. Po przerwaniu efektu widać treść i miejsce działania klawiatury. | Przebieg zwykły i przerwany, także z ograniczonym ruchem. |
