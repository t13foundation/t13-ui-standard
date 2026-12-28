# Pierwsza ocena

Otwórz z dysku [przykłady](../../examples/index.html#pl). Wybierz zakładkę **Formularz**. Pozostaw błąd wyłączony, nie wypełniaj pola i naciśnij Enter. Komunikat powinien wskazać pole i dozwolony zakres. Wpisz 2, sprawdź, wróć i potwierdź. Liczba powinna się zachować. Po włączeniu błędu sam komunikat „Błąd” nie wyjaśni, co zrobić.

## Przygotuj arkusz

Skopiuj [zakres](../../examples/scope.json) do prywatnego katalogu poza repozytorium. Zastąp wersję oznaczeniem badanej kompilacji. Dla każdej pary zadania i konfiguracji podaj osobny przypadek z unikalnym identyfikatorem. Uwzględnij wejście, rolę, dane, oczekiwany stan, język, motyw, sposób obsługi, urządzenie, szerokość, wysokość i środowisko. Zapisz osobno wyłączone kombinacje. Ustal i zachowaj zakres przed pierwszą próbą.

Tryb `focused` obejmuje wypisane próby. Aby uwzględnić wszystkie zasady dla każdego przypadku, ustaw `scope` na `full` i usuń `checks`. Narzędzie nie wykryje brakujących przypadków. Porównaj listę ze spisem produktu. Pełny katalog zastosowany do próbki nadal obejmuje tylko tę próbkę.

Wypróbuj dołączony zakres z katalogu głównego repozytorium. Wybierz nową ścieżkę arkusza. Językiem domyślnym jest angielski. W obu poleceniach wybierz ten sam język.

```sh
python3 tools/review.py plan examples/scope.json ../trial.csv --lang pl
python3 tools/review.py check examples/scope.json ../trial.csv --lang pl
```

Pierwsze sprawdzenie powinno wykazać 4 UNTESTED. Zmieniaj wyłącznie `status`, `steps`, `observation` i `evidence`. Użyj przecinka jako separatora, kodowania UTF-8 i komórek tekstowych. Pomiń dane prywatne. Podaj ścieżkę do dowodu względem arkusza, np. `proof/01.txt`. Plik tekstowy może wskazywać kilka zrzutów. Uwzględnij czas, środowisko, pomiary i konkretny krok. Przy blokadzie opisz podjęte kroki i przeszkodę. N/A wymaga uzasadnienia i dowodu.

Uruchom ponownie `check`. Kod 0 oznacza rozliczenie zadeklarowanych wierszy z przynajmniej jednym PASS i udokumentowanymi wyłączeniami. Kod 1 oznacza niepełną ocenę lub wadę. Kod 2 oznacza niepoprawne dane, zmienione kolumny, duplikaty lub brak plików. Narzędzie sprawdza obecność i rozmiar pliku. Samodzielnie oceń jego treść. Zrzut ekranu nie potwierdzi odczytu głosowego, trwałości zapisu ani obsługi klawiaturą.

## Sprawdź same testy

```sh
python3 -m unittest discover -s tests -v
python3 -m http.server 8000 --bind 127.0.0.1
```

Otwórz [lokalną stronę testową](http://127.0.0.1:8000/tests/examples.html). Oczekuj 40 zaliczonych kombinacji. Plus oznacza zwykły tryb. Minus oznacza konieczność wykrycia celowej wady. Testy porównują sumę wierszy, opis błędu, stan formularza i kontrast akapitu na białym tle. Sprawdzają też szerokość strony i krótki nagłówek tabeli. Zatrzymaj serwer klawiszami Ctrl+C.

Powtórz przykłady klawiaturą i dotykiem. Powiększ tekst i odstępy. Sprawdź fokus po powrocie. Posłuchaj błędu z czytnikiem ekranu. Skrypt wywołujący kontrolkę bezpośrednio nie potwierdza, że można do niej dotrzeć.

## Zmierz kontrolkę

Otwórz lokalny przykład i wybierz zakładkę **Formularz**. W konsoli narzędzi dla programistów użyj [funkcji pomiarowej](../../tools/measure.js). Po ostatnim nawiasie dopisz w tym samym wyrażeniu `(document.querySelector("#seats"))`. Zaczekaj na wynik. Porównaj pole i przycisk poniżej. Cztery wartości w `box` to położenie lewej i górnej krawędzi, szerokość oraz wysokość w pikselach CSS. Aby zmierzyć odstęp pionowy, od pozycji górnej krawędzi drugiego elementu odejmij pozycję górnej krawędzi i wysokość pierwszego. Obejrzyj też wynik na ekranie. Przy pomiarze kontrastu na przezroczystym tle uwzględnij warstwy pod spodem.
