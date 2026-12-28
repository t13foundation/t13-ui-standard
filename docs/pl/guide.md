# Pierwsza ocena

Otwórz z dysku [przykłady](../../examples/index.html#pl). Wybierz zakładkę **Formularz**. Pozostaw opcję **Dodaj błąd** wyłączoną.

1. Naciskaj Tab, aż trafisz do pola **Liczba miejsc (1–4)**. Zostaw je puste i naciśnij Enter. Czy komunikat podaje nazwę pola i dozwolony zakres?
2. Wpisz 2, wybierz **Sprawdź**, a potem **Zmień**. Upewnij się, że w polu nadal jest 2.
3. Wybierz ponownie **Sprawdź**, a potem **Zarezerwuj**. Sprawdź liczbę miejsc na ekranie potwierdzenia.
4. Włącz opcję **Dodaj błąd**. Wróć do pustego pola klawiszami Shift+Tab i naciśnij Enter. Samo słowo „Błąd” nie mówi, które pole poprawić ani jak to zrobić.

## Przygotuj arkusz

Aby sprawdzić dołączony zakres, uruchom oba polecenia w katalogu głównym repozytorium. Wybierz nową ścieżkę arkusza. W obu poleceniach wybierz ten sam język.

```sh
python3 tools/review.py plan examples/scope.json ../trial.csv --lang pl
python3 tools/review.py check examples/scope.json ../trial.csv --lang pl
```

Pierwsze sprawdzenie powinno wykazać 4 UNTESTED. Wykonaj próbę z każdego wiersza i uzupełnij tylko cztery komórki.

- W `status` wpisz [wynik](audit.md). PASS wymaga dowodu.
- W `steps` wypisz wykonane kroki.
- W `observation` opisz, co się stało.
- W `evidence` podaj ścieżkę do pliku, który pozwala sprawdzić wynik.

Użyj przecinka jako separatora, kodowania UTF-8 i komórek tekstowych. Pomiń dane prywatne. Podaj ścieżkę do dowodu względem arkusza, np. `proof/01.txt`. Plik tekstowy może wskazywać kilka zrzutów. Uwzględnij czas, środowisko, pomiary i konkretny krok. Przy blokadzie opisz podjęte kroki i przeszkodę. N/A wymaga uzasadnienia i dowodu.

Uruchom ponownie `check`. Kod 0 oznacza rozliczenie zadeklarowanych wierszy z przynajmniej jednym PASS i udokumentowanymi wyłączeniami. Kod 1 oznacza niepełną ocenę lub wadę. Kod 2 oznacza niepoprawne dane, zmienione kolumny, duplikaty lub brak plików. Narzędzie sprawdza obecność i rozmiar pliku. Samodzielnie oceń jego treść. Zrzut ekranu nie potwierdzi odczytu głosowego, trwałości zapisu ani obsługi klawiaturą.

## Oceń swój produkt

Skopiuj [przykładowy zakres](../../examples/scope.json) do prywatnego katalogu. W **obu poleceniach** zastąp `examples/scope.json` ścieżką do swojej kopii. W trakcie oceny zachowaj ustaloną kopię bez zmian. Dla innych warunków przygotuj osobny zakres i arkusz.

- W polu `version` podaj wersję produktu. Wpisz `focused` w polu `scope`, aby sprawdzić zasady z listy `checks`. Aby sprawdzić wszystkie 116 zasad dla każdego przypadku, wpisz `full` i usuń `checks`.
- Każdą kombinację opisz osobno w `cases`. Użyj dokładnie trzech pól. W `id` wpisz unikalną nazwę, w `task` zadanie i oczekiwany wynik, a w `setup` warunki próby. Podaj tam widok początkowy, dane, rolę, język, motyw, sposób obsługi, urządzenie, szerokość, wysokość, środowisko i ustawienie błędu. Narzędzie odrzuci dodatkowe pola i powtórzone klucze.
- Porównaj listę z ekranami produktu i uzasadnij wyłączenia. Narzędzie samo nie znajdzie brakującego ekranu. Sprawdzenie wszystkich zasad na jednym ekranie nadal obejmuje tylko ten ekran.
- Przechowuj zakres, wynik i dowody oddzielnie. Arkusz i definicja zakresu nie mogą służyć jako własny dowód. Narzędzie sprawdza obecność i rozmiar pliku. Oceń samodzielnie, czy jego treść potwierdza wynik.

## Sprawdź same testy

```sh
python3 -m unittest discover -s tests -v
python3 -m http.server 8000 --bind 127.0.0.1
```

Otwórz [lokalną stronę testową](http://127.0.0.1:8000/tests/examples.html). Oczekuj 40 zaliczonych kombinacji. Plus oznacza zwykły tryb. Minus oznacza konieczność wykrycia celowej wady. Testy porównują sumę wierszy, opis błędu, stan formularza i kontrast akapitu na białym tle. Sprawdzają też szerokość strony i krótki nagłówek tabeli. Zatrzymaj serwer klawiszami Ctrl+C.

Powtórz przykłady klawiaturą i dotykiem. Powiększ tekst i odstępy. Sprawdź fokus po powrocie. Posłuchaj błędu z czytnikiem ekranu. Skrypt wywołujący kontrolkę bezpośrednio nie potwierdza, że można do niej dotrzeć.

## Zmierz kontrolkę

Otwórz lokalny przykład i wybierz zakładkę **Formularz**. W konsoli narzędzi dla programistów użyj [funkcji pomiarowej](../../tools/measure.js). Po ostatnim nawiasie dopisz w tym samym wyrażeniu `(document.querySelector("#seats"))`. Zaczekaj na wynik. Porównaj pole i przycisk poniżej. Cztery wartości w `box` to położenie lewej i górnej krawędzi, szerokość oraz wysokość w pikselach CSS. Aby zmierzyć odstęp pionowy, od pozycji górnej krawędzi drugiego elementu odejmij pozycję górnej krawędzi i wysokość pierwszego. Obejrzyj też wynik na ekranie. Przy pomiarze kontrastu na przezroczystym tle uwzględnij warstwy pod spodem.
