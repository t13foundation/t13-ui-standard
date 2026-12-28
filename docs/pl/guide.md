# Oceń własny interfejs

Wybierz zadanie, które da się zakończyć. Zapisz stan początkowy, oczekiwany wynik i sposób jego sprawdzenia. Przy wymaganym adresie zacznij od pustego pola. Sprawdź, czy błąd wskazuje pole i podpowiada poprawkę. Podaj prawidłową wartość. Wróć i sprawdź zapisany wynik.

## Bez narzędzia

Otwórz [procedurę oceny](audit.md). Przenieś właściwe zasady do arkusza. Dla każdej kombinacji zapisz przypadek, zasadę, kroki, oczekiwanie, obserwację, status i dowód. Obok arkusza zapisz lokalne wymagania i wyłączenia. Uwzględnij je w decyzji.

## Z repozytorium

W repozytorium znajdziesz opcjonalne narzędzie do sprawdzania arkusza. Utwórz prywatny folder obok repozytorium. Zapisz poniższy tekst jako `../review/scope.json` i zastąp wersję, cel i warunki własnymi. Zachowaj zatwierdzoną kopię bez zmian.

```json
{
  "scope": "focused",
  "version": "1.0.0",
  "checks": ["A-3.3.1", "A-3.3.3"],
  "cases": [
    {"id": "form-01", "task": "Popraw brak adresu", "setup": "PL, strona, 390 × 844, klawiatura, jasny motyw, edycja, puste pole"}
  ]
}
```

Nadaj osobny identyfikator każdej kombinacji zadania, danych, roli, urządzenia, szerokości, wysokości, sposobu obsługi, języka, motywu i środowiska. Porównaj listę z rzeczywistymi ekranami.

- `focused` obejmuje wypisane zasady.
- `inspection` planuje 129 prób na przypadek bez 3 miar wymagających uczestników.
- `full` planuje wszystkie 132 próby na przypadek. W obu szerszych zakresach usuń `checks`.

W katalogu repozytorium uruchom pierwsze polecenie tylko raz. Drugie sprawdza arkusz.

```sh
python3 tools/review.py plan ../review/scope.json ../review/report.csv --lang pl
python3 tools/review.py check ../review/scope.json ../review/report.csv --lang pl
```

Początkowy arkusz ma 2 wiersze UNTESTED. Zaimportuj go jako tekst UTF-8 z przecinkiem jako separatorem. Zmień tylko `status` (wynik), `steps` (kroki), `observation` (obserwację) i `evidence` (dowód). Podaj ścieżkę względną wewnątrz folderu oceny, np. `proof/error.txt`. Dla N/A zacznij obserwację od `Powód: ` i opisz, którego warunku brakuje. Dla BLOCKED zapisz próbę i przeszkodę. Ponownie uruchom check.

Kod 0 oznacza, że każdy przypadek ma PASS, a pozostałe wiersze zawierają PASS lub udokumentowane N/A. Kod 1 oznacza lukę, wadę lub przypadek bez PASS. Kod 2 oznacza błędne dane. Identyfikator planu wykrywa zmianę zakresu. Nie potwierdzi kompletności pierwotnej listy. Osobiście sprawdź wspólne dowody, wyłączenia i zasady produktu. Samo istnienie pliku niczego nie dowodzi.

## Zmierz odstęp

Na lokalnej stronie testowej otwórz konsolę przeglądarki, zaznacz pole w inspektorze elementów i uruchom poniższy kod. Powtórz dla kolejnego pola. Odejmij dolną krawędź pierwszego od górnej krawędzi drugiego. Jeśli pierwsze kończy się na 80, a drugie zaczyna na 96, odstęp wynosi 16 px CSS.

```js
$0.getBoundingClientRect()
```
