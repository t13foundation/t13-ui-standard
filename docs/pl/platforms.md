# Sprawdź na docelowym urządzeniu

Na stronie użyj wierszy A-. W aplikacji natywnej sprawdź te same wyniki za pomocą systemowych kontrolek, jednostek i narzędzi. Przy każdym wierszu A- użyj [wskazówek do adaptacji](https://www.w3.org/TR/wcag2ict-22/) i oznacz wynik jako próbę natywną. Nie wyłączaj całej grupy. Brak dostępnej nazwy przycisku w aplikacji oznacza FAIL w NAT-01 i adaptacji A-4.1.2. Oddziel wyniki strony i aplikacji. Przy osadzonej stronie sprawdź obie części oraz przekazanie fokusu między nimi. Sama ocena produktu nie daje certyfikatu.

Zapisz urządzenie, wersję systemu, sposób obsługi, ustawienia pisma, język i region, motyw, narzędzie wspomagające oraz datę sprawdzenia wytycznych platformy. Oznacz symulację. Jeśli potrzebny jest dowód z urządzenia i go brakuje, wpisz BLOCKED.

- **Układy w punktach.** Sprawdź [ustawienia dostępności](https://developer.apple.com/design/human-interface-guidelines/accessibility) i [zalecenia dla dotyku](https://developer.apple.com/design/tips/). Użyj systemowych ról pisma. Na telefonie wypróbuj 44 × 44 pt. Porównaj układ zwarty i zwykły, największy tekst dostępności, pogrubienie i zmniejszoną przezroczystość. Sprawdź gest od krawędzi, zamykanie panelu i odczyt cech kontrolki.
- **Układy zależne od gęstości.** Sprawdź [zalecenia dla celów](https://developer.android.com/guide/topics/ui/accessibility/apps) i [klasy okien](https://developer.android.com/develop/ui/compose/layouts/adaptive/use-window-size-classes). Dla dotyku wypróbuj 48 × 48 dp. Stosuj sp dla tekstu i dp dla układu. Sprawdź właściwe progi okna, w tym 600 i 840 dp, jeśli występują. Śledź wybrany element podczas zmiany dolnego paska na boczny pasek lub wysuwane menu. Sprawdź zaznaczenie i wciśnięcie na każdym tle, treść przy krawędziach oraz systemowy powrót.

- **Okna na komputerze.** Otwórz drugie okno, zmniejsz pierwsze i przełącz okna klawiaturą. Sprawdź, do którego dokumentu trafi skrót, gdzie wróci fokus po zamknięciu okna i czy da się pracować bez myszy. Zapisz aktywne okno, dokument i wynik.

| ID | Próba | Warunek zaliczenia | Dowód |
|---|---|---|---|
| NAT-01 | Przejdź kontrolki i uruchom je czytnikiem systemowym oraz inną obsługiwaną metodą. | Słychać nazwy, role, wartości i zmiany w logicznej kolejności. Złożony gest można zastąpić podpisanym działaniem. | Rzeczywisty odczyt, działanie i wynik. |
| NAT-02 | Powiększ tekst i obraz. Podziel okno, obróć urządzenie i pisz przy dolnej krawędzi. | Tekst się zawija. Mimo klawiatury, wycięcia i pasków systemu można dotrzeć do pola, błędu i działania. | Ustawienia sprzętu i wykonane zadanie. |
| NAT-03 | Wróć przyciskiem systemowym, przerwij gest, zamknij panel i wznów aplikację. | Fokus, wybór, szkic i historia wracają zgodnie z zapowiedzią. Nic nie zapisuje się ani nie ginie przypadkiem. | Wartości przed próbą i po niej. |
| NAT-04 | Zmierz i dotknij krawędzi każdego celu przy sąsiednich kontrolkach. | Ustalony obszar działa w jednostkach platformy. Dotyk uruchamia tylko zamierzoną czynność. | Wymiar, jednostka i rzeczywisty odbiorca. |
| NAT-05 | Zmień motyw, ogranicz ruch i przezroczystość, zwiększ kontrast i przerwij przejście. | Nadal można rozpoznać warstwy, stan i działania. Wynik pozostaje dostępny i można kontynuować obsługę. | Ustawienia, przebieg i stan końcowy. |
