# Oceń własny interfejs

Wybierz zadanie, które da się zakończyć. Zapisz stan początkowy, oczekiwany wynik i sposób jego sprawdzenia. Przy wymaganym adresie zacznij od pustego pola. Sprawdź, czy błąd wskazuje pole i podpowiada poprawkę. Podaj prawidłową wartość. Wróć i sprawdź zapisany wynik.

## Bez narzędzia

Otwórz [procedurę oceny](audit.md). Przenieś właściwe zasady do arkusza. Dla każdej kombinacji zapisz przypadek, zasadę, kroki, oczekiwanie, obserwację, status i dowód. Obok arkusza zapisz lokalne wymagania i wyłączenia. Uwzględnij je w decyzji.

## Z repozytorium

W repozytorium znajdziesz opcjonalne narzędzie do sprawdzania arkusza. Utwórz prywatny folder obok repozytorium. Zapisz poniższy tekst jako `../review/scope.json` i zastąp wersję, cel i warunki własnymi. Zachowaj zatwierdzoną kopię bez zmian.

```json
{
  "scope": "focused",
  "version": "build-42",
  "checks": ["A-3.3.1", "A-3.3.3", "UX-01"],
  "cases": [
    {"id": "form-01", "task": "Popraw adres, zapisz i otwórz ponownie", "setup": "PL, strona, 390 × 844, klawiatura, jasny motyw, edycja, puste pole"}
  ]
}
```

Nadaj osobny identyfikator każdej kombinacji zadania, danych, roli, urządzenia, szerokości, wysokości, sposobu obsługi, języka, motywu i środowiska. Porównaj listę z rzeczywistymi ekranami.

- `focused` obejmuje wypisane zasady.
- `inspection` obejmuje 149 zasad bez 3 miar wymagających uczestników.
- `full` obejmuje wszystkie 152 zasady. W obu szerszych zakresach usuń główne pole `checks`.

Pole `version` oznacza wersję badanego produktu. Wersję standardu narzędzie wpisze w kolumnę `standard`. W archiwum list kontrolnych są arkusze ręczne. Do pracy z narzędziem zawsze utwórz osobny arkusz poleceniem `plan`. Przy zmianie wersji zachowaj wcześniejsze wyniki i przygotuj nowy plan.

W katalogu repozytorium wykonaj pierwsze polecenie tylko raz. Drugie sprawdza arkusz. W przenośnym folderze `t13-ui-qa` zamień `tools/review.py` na `scripts/review.py`. Użyj wersji 3.10 lub nowszej.

```sh
python3 tools/review.py plan ../review/scope.json ../review/report.csv --lang pl
python3 tools/review.py check ../review/scope.json ../review/report.csv --lang pl
```

Arkusz zaczyna się od 3 wierszy UNTESTED. Importuj jako tekst UTF-8. Narzędzie czyta pliki rozdzielane przecinkiem lub średnikiem. Wypełnij `status`, `steps` (kroki), `observation` (obserwację) i `evidence` (dowody). Podaj ścieżki względem folderu arkusza, po jednej w wierszu tej samej komórki. Uzupełnij `location` (miejsce), `impact` (skutek), `correction` (poprawkę), `retest` (powtórkę) i `finding` (wspólny numer problemu), gdy dotyczą wyniku. Nie zmieniaj pozostałych pól. Dla N/A zacznij obserwację od `Powód: `. Dla BLOCKED zapisz próbę i przeszkodę.

## Przykład wypełnienia

Dane próbne. Wyślij pusty formularz, popraw adres, spowolnij zapis i przerwij połączenie. Ponów zapis i otwórz ten sam wpis.

- **A-3.3.1 · PASS.** Przy polu widnieje „Brakuje adresu”. Dowód w `proof/form.txt`, wiersz 1.
- **A-3.3.3 · PASS.** Widoczna podpowiedź „Podaj ulicę i numer domu” pozwala poprawić wpis. Dowód w tym samym pliku, wiersz 2.
- **UX-01 · FAIL.** Przed potwierdzeniem zapisu widnieje „Zapisano”. Po powrocie widać stary adres. Dowód w `proof/save.mp4` od 00:08 do 00:16. Skutek to ryzyko wysyłki pod zły adres. Pokaż sukces dopiero po zapisie. Powtórz próbę po przerwaniu i przy zwykłym połączeniu. Problem F1.

Wstrzymaj odbiór. Dwie poprawne podpowiedzi nie rekompensują błędu zapisu. Użyj własnych dowodów. Przykład nie zawiera nagrania.

## Gdy zmienia się formularz

Przy zmianie sposobu zapisu adresu zacznij od ryzyka utraty danych. Oto przykładowy zakres 12 prób w trybie `focused`.

- Wpisz długi adres, znajdź przycisk i użyj klawiatury. Sprawdź UI-03, UI-01, A-2.1.1 i A-2.4.7.
- Wywołaj błąd i popraw wpis. Sprawdź A-3.3.1, A-3.3.3 i COPY-02.
- Przerwij zapis, ponów go i wróć. Sprawdź UX-01, FLOW-03 i A-4.1.3.
- Powtórz zadanie w wąskim oknie. Sprawdź LAY-01 i A-1.4.10.

Dobierz dodatkowe próby do zmian. Przy nowej odznace stanu dodaj AP-04 i A-1.4.1. Przy zapisie bez sieci dodaj FLOW-07. Gdy zmienia się wspólny komponent, sprawdź też miejsca, które go używają. Podaj, co pozostało poza oceną.

## Jak rozłożyć pracę

Domyślnie każdy przypadek dostaje cały wybrany zestaw. Aby rozdzielić próby, dodaj `checks` wewnątrz przypadków. Na przykład przypisz do sprawdzenia formularza `["A-3.3.1", "A-3.3.3"]`, a do zapisu `["UX-01"]`. Każdą wybraną zasadę trzeba przypisać co najmniej raz. Samo przypisanie raz nie dowodzi pokrycia. Powtórz próbę we wszystkich warunkach, które mogą wpłynąć na wynik. Uzasadnij grupowanie w `setup`. W trybie full przypisz USE do przypadków obejmujących grupy uczestników.

Jeżeli w trakcie oceny odkryjesz różnicę, zachowaj pierwotny plan. Gdy Enter działa, a spacja zawodzi, wpisz FAIL dla całej próby UI-01 i opisz oba wyniki. Utwórz dodatkowy plan `focused` dla UI-01 z osobnymi przypadkami dla każdego klawisza. W obu arkuszach wpisz ten sam numer problemu w `finding`. Sprawdź każdy arkusz osobno. Połącz wnioski według numeru problemu i zachowaj zakres każdego planu. Dodatkowy arkusz nie kasuje porażki ani nie rozszerza automatycznie zakresu pierwotnej oceny.

Aby włączyć wymaganie produktu, dodaj do głównego obiektu pole `local` o wartości poniżej. W trybie focused dodaj też jego identyfikator do głównej listy. Przypisz go do właściwych przypadków.

```json
{"LOCAL-ADDRESS": {"test": "Zmień adres", "expected": "Historia zawiera zmianę", "proof": "Wpis w historii"}}
```

Kod 0 oznacza, że każdy przypadek ma PASS, a pozostałe wiersze mają PASS lub udokumentowane N/A. Kod 1 oznacza lukę, wadę lub przypadek bez PASS. Kod 2 oznacza błędne dane. Narzędzie sprawdza strukturę i obecność plików. Sprawdź samodzielnie treść, wyłączenia, kompletność zakresu i kolumny opisowe.

Skrypt do kontroli arkuszy znajdziesz w przenośnym skillu `t13-ui-qa`. Jeśli masz tylko skill specjalistyczny, użyj arkusza ręcznego albo dołącz `t13-ui-qa`.

## Zmierz odstęp

Na lokalnej stronie testowej otwórz konsolę przeglądarki, zaznacz pole w inspektorze elementów i uruchom poniższy kod. Powtórz dla kolejnego pola. Odejmij dolną krawędź pierwszego od górnej krawędzi drugiego. Jeśli pierwsze kończy się na 80, a drugie zaczyna na 96, odstęp wynosi 16 px CSS.

```js
$0.getBoundingClientRect()
```
