# Sprawdź wynik

Przykładowe zadanie to rezerwacja jednego miejsca. Na początku osoba zna dzień. Na końcu może sprawdzić godzinę, odnaleźć miejsce i zmienić rezerwację. Uwzględnij przerwy między tymi etapami.

## Przebiegi

| ID | Próba | Warunek zaliczenia | Dowód |
|---|---|---|---|
| FLOW-01 | Zacznij bez danych. Pomiń wprowadzenie i wróć. | Widać pierwsze użyteczne działanie. Puste konto, brak wyników i błąd wczytywania mają różne kolejne kroki. | Trzy stany i pierwszy wynik. |
| FLOW-02 | W trakcie pracy zaloguj się po wygaśnięciu sesji. | Wiadomo, co wygasło. Po zalogowaniu wraca dozwolone zadanie z bezpiecznymi wpisami. Gość nie widzi fałszywej informacji o wygaśnięciu. | Droga powrotu i odtworzone pola. |
| FLOW-03 | Wpisz dane, cofnij krok, odśwież i wyjdź po zmianie. | Widać faktyczny postęp i skutek ostatniego kroku. Szkic można zachować lub świadomie odrzucić. | Lista kroków i szkic po powrocie. |
| FLOW-04 | Filtruj, sortuj, otwórz element i wróć. Wyczyść filtry. | Podsumowania obejmują tylko pasujące wiersze. Wracają zapytanie, liczba wyników, porządek, miejsce i fokus. Po wyczyszczeniu widać cały dozwolony zbiór. | Identyfikatory przed próbą i po niej. |
| FLOW-05 | Zaznacz na kilku stronach i zasymuluj częściowy błąd. | Podgląd podaje zakres i liczbę. Udane zmiany zostają. Ponowienie dotyczy tylko błędów. | Zbiory wybrane, zmienione i ponowione. |
| FLOW-06 | Usuń, anuluj, potem potwierdź na elemencie testowym. | Widać obiekt i skutki. Anulowanie nic nie zmienia. Cofnięcie przywraca powiązania w podanym czasie. | Element i liczby powiązań. |
| FLOW-07 | Edytuj bez sieci, połącz się po nowszej zmianie i ponów. | Lokalna praca ma oznaczenie oczekiwania. Konflikt pozwala porównać wersje. Nie ma cichej utraty ani podwójnego zapisu. | Obie wartości i odczyt końcowy. |
| FLOW-08 | Wybierz w demonstracji rolę z prawem odczytu. | Działania i objaśnienia pasują do roli. Listy, liczby i sugestie ujawniają tylko dozwoloną treść. Sam interfejs nie potwierdza działania zabezpieczeń serwera. | Role i widoczne dane. |
| FLOW-09 | Zatrzymaj generowanie tekstu. Ponów i sprawdź proponowaną czynność. | Wynik częściowy jest oznaczony. Można zatrzymać, edytować i odrzucić. Działania mające konsekwencje wymagają świadomej zgody. Czytnik ogłasza etapy. | Stan po przerwaniu, komunikaty i skutek. |
| FLOW-10 | Policz decyzje przed pierwszym użytecznym wynikiem. Ukryj opcje zaawansowane, potem zmień jedną, zwiń sekcję i wyślij formularz z błędem w środku. | Podstawowe zadanie działa z bezpiecznymi ustawieniami. Każda wymagana decyzja ma powód. Widać koszty, aktywne filtry i błędy. Po rozwinięciu wybory pozostają. | Lista decyzji, wynik domyślny i droga poprawy. |

## Język i zapis

| ID | Próba | Warunek zaliczenia | Dowód |
|---|---|---|---|
| COPY-01 | Odczytaj etykiety bez otoczenia. | Jeden obiekt ma jedną nazwę. Zamiast ogólnego potwierdzenia podaj czynność i obiekt, np. „Odwołaj rezerwację”. | Oryginał, poprawka i skutek. |
| COPY-02 | Odczytaj błąd na głos i wykonaj polecenie. | Wiadomo, co się stało, co zostało i jak kontynuować. Brak obwiniania i niejasnych kodów. | Komunikat i kolejny wynik. |
| COPY-03 | Sprawdź każdy obsługiwany język na granicach dopuszczalnych wartości oraz o krok za nimi. Sprawdź odmianę dla 0, 1, 2, 5, 12 i 22 elementów, jeśli to możliwe. | Sens, ton, odmiana, separatory, jednostki, daty i strefy czasowe pasują do języka. Nie ma obcych wstawek. Przy piśmie od prawej do lewej sprawdź kolejność odczytu, kierunek nawigacji i zapis liczb w tekście. | Pary tekstów i zapisane wartości. |
| COPY-04 | Oceń podziały wierszy, interpunkcję i nagłówki przy każdej szerokości. | Łącz krótkie słowa z frazą zgodnie z językiem. Trzymaj nagłówki z treścią, a liczby z jednostkami. W polskiej prozie unikaj jednoliterowych wyrazów na końcu wiersza. Dopilnuj, by tekst się mieścił. | Wąskie i szerokie akapity. |

## Spójność systemu

| ID | Próba | Warunek zaliczenia | Dowód |
|---|---|---|---|
| SYS-01 | Prześledź ten sam element w używanych widokach. | Jedna definicja steruje równoważnym zachowaniem. Inna rola ma uzasadnienie. Lokalna kopia nie ukrywa innego działania. | Definicja, miejsca użycia i warianty. |
| SYS-02 | Prześledź kolor, odstęp i rolę tekstu w każdym motywie. | Wartości bazowe zasilają nazwane role. Dodaj osobną nazwę dla komponentu, gdy wymaga niezależnej zmiany. Wynik odpowiada roli. | Źródło, łańcuch nazw i pomiary. |
| SYS-03 | Porównaj wspólną zmianę z poprzednią wersją. Przy pierwszej wersji uzasadnij N/A i zachowaj punkt odniesienia. | Zmiana dociera do każdego przewidzianego miejsca. Pozostałe role zachowują działanie. Sprawdź ekran i samą kontrolkę. | Lista miejsc i pary wyników. |
| SYS-04 | Zmień motyw i gęstość na rzeczywistym ekranie. Znajdź źródła pisma, odstępów, siatki, promieni, ikon i fokusu. | Te same role korzystają z uzgodnionych wartości. Wyjątki mają powód i właściciela. Nie ma brakujących odwołań, pętli ani błędnych jednostek. | Przykładowy ciąg odwołań, wartości i wyjątki. |
