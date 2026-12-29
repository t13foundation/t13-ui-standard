# Zasady projektowania interfejsów T13

Zacznij od zadania. Ustal, kto czego potrzebuje, gdzie zaczyna i co ma zobaczyć po powrocie. Przy każdej próbie zapisz, co się stało, zanim objaśnisz ekran.

| ID | Próba | Warunek zaliczenia | Dowód |
|---|---|---|---|
| UX-01 | Spowolnij zapis i przerwij go. | Widać różnicę między zapisem w toku, błędem i sukcesem. Sukces następuje po potwierdzeniu. | Przebieg i wartość po powrocie. |
| UX-02 | Przed wykonaniem każdej czynności zapisz, jakiego wyniku oczekujesz po jej nazwie. | Słowa, jednostki i symbole pozwalają przewidzieć skutek w języku użytkownika. | Przewidywanie i wynik. |
| UX-03 | Zacznij przez pomyłkę. Anuluj, wróć i wypróbuj dostępne cofanie. | Wyjście jest widoczne. Gdy prosisz o zgodę, odmowa jest równie zrozumiała jak akceptacja. Wcześniejsza praca zostaje. Cofnięcie odwraca dokładnie zapowiedzianą zmianę. | Wartości przed próbą i po niej. |
| UX-04 | Powtórz czynność w innym miejscu. | Nazwa, ikona, klawisz i skutek są spójne między widokami i zgodne ze zwyczajem na urządzeniu. | Dwie ścieżki. |
| UX-05 | Dotknij dwa razy i spróbuj popełnić kosztowny błąd. | Jedna decyzja daje jeden wynik. Przed trwałą utratą widać zakres i można sprawdzić, cofnąć lub potwierdzić operację. | Liczba wyników i ostrzeżenie. |
| UX-06 | Wróć w połowie zadania. | Poprzednie wybory, opcje i ograniczenia są widoczne tam, gdzie się przydają. Dalsza praca nie wymaga pamiętania kodu. | Widok po powrocie. |
| UX-07 | Wykonaj zadanie raz, potem dziesięć razy. | Za pierwszym razem drogę można odnaleźć przez zwykłe przewijanie. Odnotuj przewijanie osobno. Przy kolejnych próbach można użyć skrótów lub poprzednich wyborów z zachowaniem zabezpieczeń. | Liczba czynności na obu drogach. |
| UX-08 | Zasłoń po kolei etykiety, ikony i mniej ważne bloki. | Zachowaj element, jeśli jego usunięcie osłabia sens, nastrój lub orientację. Powtórzone etykiety, liczniki i linie nie przesłaniają zadania ani nie sugerują fałszywych grup. Zachowaj widoczne koszty i ryzyko. Sporne powtórzenie sprawdź w AP-06. | Co znika wraz z blokiem. |
| UX-09 | Wpisz błędne dane i ponów próbę po awarii sieci. | Komunikat wskazuje problem, zachowuje bezpieczne dane i podaje skuteczny następny krok. Ponowienie nie tworzy duplikatu. | Błąd, poprawione dane i liczba wyników. |
| UX-10 | Zatrzymaj się przy nieznanym wyborze. | Wyjaśnienie lub przykład obok odpowiada na pytanie. Po powrocie z pomocy szkic zostaje. | Pytanie, droga do pomocy i szkic. |

## Sprawdź obietnicę z użytkownikami

Przed sesją zapisz grupę odbiorców, zadanie, urządzenie, próg sukcesu i punkt odniesienia. Zbieraj anonimowe obserwacje za zgodą uczestników. Recenzent może znaleźć przeszkody. Tylko uczestnicy mogą powiedzieć, jak się czuli.

| ID | Próba | Warunek zaliczenia | Dowód |
|---|---|---|---|
| USE-01 | Podaj cel bez podpowiedzi. | Policz poprawne wyniki bez pomocy względem wszystkich prób. Osiągnij ustalony próg. | Próby, błędy i podpowiedzi. |
| USE-02 | Powtórz zadanie w porównywalnych warunkach. | Czas i liczba poprawek mieszczą się w ustalonych granicach bez spadku skuteczności. | Mediana czasu, rozrzut i ponowienia. |
| USE-03 | Zapytaj, jak łatwe było zadanie i dlaczego. | Porównaj odpowiedzi w tej samej skali z ustalonym celem. Pokaż też odmienne oceny. | Rozkład ocen i anonimowe uzasadnienia. |

## Przygotuj uczciwą próbę

Ustal, ile osób zaprosisz z każdej grupy i dlaczego. Określ pierwszą czynność, widoczny wynik końcowy i to, co uznasz za pomoc. Przy obliczaniu odsetka sukcesów uwzględnij wszystkie próby. Oddziel czasy sukcesów od czasu poświęconego na nieudane próby. Porównaj pierwszą wizytę z kolejnymi. Zapisz, ile kroków udało się oszczędzić i jakie błędy się pojawiły.

Przykład. Spośród 5 osób 4 skończyły bez pomocy. Ich czasy to 30, 40, 50 i 60 sekund. Mediana, czyli środek uporządkowanych wyników, wyniosła 45 sekund. Ostatnia osoba potrzebowała pomocy po 90 sekundach. Osiągnięto cel, aby 4 osoby z 5 skończyły w ciągu 60 sekund. Nadal nie znamy ich zadowolenia. Zadaj wszystkim to samo pytanie w skali od 1 (bardzo trudno) do 5 (bardzo łatwo) i zanotuj powody. Bez uczestników lub informacji o ich liczbie wpisz BLOCKED przy odpowiednich próbach USE. Nie wymyślaj odpowiedzi.
