# Dostępność stron · 2.2

Próby obejmują poziomy A i AA. W odnośnikach sprawdź pełne warunki, definicje i wyjątki. Zapisz konkretny wyjątek z dowodem lub oznacz blokadę. Sprawdź [całe strony i pełne procesy](https://www.w3.org/TR/WCAG22/#conformance-reqs), obsługiwane technologie i zakłócenia ze strony treści opcjonalnych. Samo zaliczenie listy nie rozstrzyga o zgodności.

## Odbiór informacji

| ID | Próba | Warunek zaliczenia | Dowód |
|---|---|---|---|
| A-1.1.1 | [A](https://www.w3.org/TR/WCAG22/#non-text-content) Ukryj obrazy i posłuchaj | Sens i cel kontrolek zostają. Ozdoby milczą. | Odczyt |
| A-1.2.1 | [A](https://www.w3.org/TR/WCAG22/#audio-only-and-video-only-prerecorded) Odtwórz nagranie dźwiękowe lub niemy film | Równoważny tekst lub dopuszczalny opis dźwiękowy przekazuje treść. | Odpowiadające fragmenty |
| A-1.2.2 | [A](https://www.w3.org/TR/WCAG22/#captions-prerecorded) Wycisz nagrany film | Zsynchronizowane napisy oddają dialog, rozmówców i istotne dźwięki. | Czasy |
| A-1.2.3 | [A](https://www.w3.org/TR/WCAG22/#audio-description-or-media-alternative-prerecorded) Pomiń obraz nagrania | Opis lub pełna alternatywa obejmuje zdarzenia wizualne. | Pary zdarzeń |
| A-1.2.4 | [AA](https://www.w3.org/TR/WCAG22/#captions-live) Wycisz transmisję | Napisy na żywo obejmują mowę i istotne dźwięki. | Próbka z czasem |
| A-1.2.5 | [AA](https://www.w3.org/TR/WCAG22/#audio-description-prerecorded) Wysłuchaj całego nagrania | Audiodeskrypcja oddaje ważne szczegóły niewynikające ze słów. | Opis ścieżki |
| A-1.3.1 | [A](https://www.w3.org/TR/WCAG22/#info-and-relationships) Wyłącz style i sprawdź strukturę | Nagłówki, grupy, etykiety i relacje tabeli pozostają dostępne. | Struktura i odczyt |
| A-1.3.2 | [A](https://www.w3.org/TR/WCAG22/#meaningful-sequence) Czytaj kolejno | Porządek zachowuje sens między panelami. | Kolejność |
| A-1.3.3 | [A](https://www.w3.org/TR/WCAG22/#sensory-characteristics) Wykonaj polecenie bez wskazówek wzrokowych i dźwiękowych | Można znaleźć kontrolkę bez rozpoznawania kształtu, miejsca, wielkości lub dźwięku. | Polecenie i nazwa |
| A-1.3.4 | [AA](https://www.w3.org/TR/WCAG22/#orientation) Obróć ekran | Obie orientacje działają, chyba że jedna jest konieczna. | Dwa widoki |
| A-1.3.5 | [AA](https://www.w3.org/TR/WCAG22/#identify-input-purpose) Sprawdź pola danych użytkownika | Oprogramowanie rozpoznaje cel obsługiwanych pól. | Metadane pól |
| A-1.4.1 | [A](https://www.w3.org/TR/WCAG22/#use-of-color) Usuń kolory | Odnośniki, stany, błędy i serie da się rozróżnić inaczej. | Widok bez barw |
| A-1.4.2 | [A](https://www.w3.org/TR/WCAG22/#audio-control) Poczekaj na automatyczny dźwięk | Po przekroczeniu 3 s można go zatrzymać, wstrzymać lub niezależnie ściszyć. | Czas i kontrolka |
| A-1.4.3 | [AA](https://www.w3.org/TR/WCAG22/#contrast-minimum) Zmierz tekst na faktycznym tle | Wymagaj co najmniej 4,5:1 także dla podpowiedzi w polu. Dla dużego tekstu (co najmniej 24 px CSS lub 18⅔ px CSS przy pogrubieniu) wymagaj 3:1. Bez zaokrąglania w górę. Udokumentuj wyjątki, np. nieaktywne kontrolki. | Najsłabsze pary kolorów |
| A-1.4.4 | [AA](https://www.w3.org/TR/WCAG22/#resize-text) Powiększ tekst do 200% | Treść i funkcje są dostępne. | Rozmiar i ostatnia czynność |
| A-1.4.5 | [AA](https://www.w3.org/TR/WCAG22/#images-of-text) Sprawdź napisy na obrazach | Przy odtwarzalnym efekcie użyto zwykłego tekstu, o ile nie ma wyjątku. | Lista napisów |
| A-1.4.10 | [AA](https://www.w3.org/TR/WCAG22/#reflow) Przy przewijaniu w pionie ustaw szerokość 320 px CSS. Przy przewijaniu w poziomie ustaw wysokość 256 px CSS. | Zachowaj treść i funkcje. Przewijanie w dwóch osiach ogranicz do obszarów, które tego wymagają. | Wymiary przewijania |
| A-1.4.11 | [AA](https://www.w3.org/TR/WCAG22/#non-text-contrast) Zmierz niezbędne grafiki i oznaczenia kontrolek względem sąsiednich barw | Co najmniej 3:1 dla wymaganej informacji z uwzględnieniem wyjątków. | Pary sąsiednich barw |
| A-1.4.12 | [AA](https://www.w3.org/TR/WCAG22/#text-spacing) Zmień wszystkie odstępy razem | Brak strat przy interlinii 1,5 i odstępach równych 2 em po akapicie, 0,12 em między literami oraz 0,16 em między słowami. | Wartości i widok |
| A-1.4.13 | [AA](https://www.w3.org/TR/WCAG22/#content-on-hover-or-focus) Pokaż dodatkową treść wskaźnikiem i fokusem | Zgodnie z kryterium można ją zamknąć, wskazać i utrzymać na ekranie. | Drogi wskaźnika i klawiszy |

## Obsługa

| ID | Próba | Warunek zaliczenia | Dowód |
|---|---|---|---|
| A-2.1.1 | [A](https://www.w3.org/TR/WCAG22/#keyboard) Odłącz mysz i dokończ | Wszystkie funkcje działają klawiszami bez precyzyjnego rytmu poza wejściem zależnym od toru ruchu. | Klawisze |
| A-2.1.2 | [A](https://www.w3.org/TR/WCAG22/#no-keyboard-trap) Wejdź do każdej kontrolki i wyjdź | Można wyjść klawiszami. Nietypowy sposób jest opisany. | Klawisze wyjścia |
| A-2.1.4 | [A](https://www.w3.org/TR/WCAG22/#character-key-shortcuts) Wpisz znaki skrótów bez modyfikatorów | Skrót można wyłączyć, zmienić lub działa tylko w aktywnej kontrolce. | Ustawienia skrótów |
| A-2.2.1 | [A](https://www.w3.org/TR/WCAG22/#timing-adjustable) Zbliż się do każdego limitu czasu | Przed użyciem można wyłączyć limit lub wydłużyć go co najmniej 10 razy względem wartości domyślnej. Inna możliwość to ostrzeżenie i co najmniej 20 sekund na prostą czynność przedłużenia, dostępną co najmniej 10 razy. Udokumentuj każdy wyjątek. | Czasy ostrzeżenia i przedłużenia |
| A-2.2.2 | [A](https://www.w3.org/TR/WCAG22/#pause-stop-hide) Obserwuj ruch i aktualizacje obok treści | Można kontrolować ruch dłuższy niż 5 s oraz aktualizacje o dowolnym odstępie zgodnie z kryterium. | Czas i pauza |
| A-2.3.1 | [A](https://www.w3.org/TR/WCAG22/#three-flashes-or-below-threshold) Zbadaj klatki przed odtworzeniem | Najwyżej trzy błyski w dowolnej sekundzie lub potwierdzone spełnienie obu progów. | Analiza klatek |
| A-2.4.1 | [A](https://www.w3.org/TR/WCAG22/#bypass-blocks) Pomiń powtarzalną nawigację | Działający mechanizm prowadzi do głównej treści. | Cel |
| A-2.4.2 | [A](https://www.w3.org/TR/WCAG22/#page-titled) Porównaj tytuły stron | Każdy określa temat lub zadanie. | Lista tytułów |
| A-2.4.3 | [A](https://www.w3.org/TR/WCAG22/#focus-order) Przejdź tabulatorem w obie strony po zmianie | Porządek zachowuje sens i możliwość obsługi. | Droga fokusu |
| A-2.4.4 | [A](https://www.w3.org/TR/WCAG22/#link-purpose-in-context) Odczytaj odnośniki z powiązanym kontekstem | Da się ustalić cel, jeśli pozwala na to treść dostępna dla wszystkich. | Odnośnik i kontekst |
| A-2.4.5 | [AA](https://www.w3.org/TR/WCAG22/#multiple-ways) Znajdź stronę dwoma drogami | Istnieją dwie drogi w zbiorze poza krokami i wynikami procesu. | Drogi |
| A-2.4.6 | [AA](https://www.w3.org/TR/WCAG22/#headings-and-labels) Odczytaj same nagłówki i etykiety | Opisują temat lub cel. | Nazwy |
| A-2.4.7 | [AA](https://www.w3.org/TR/WCAG22/#focus-visible) Przejdź klawiszami | Widać fokus klawiatury. | Widoki fokusu |
| A-2.4.11 | [AA](https://www.w3.org/TR/WCAG22/#focus-not-obscured-minimum) Przejdź tabulatorem obok stałych pasków i nakładek | Treść strony nie zasłania całej aktywnej kontrolki. Dąż do pełnej widoczności. | Widoczne granice |
| A-2.5.1 | [A](https://www.w3.org/TR/WCAG22/#pointer-gestures) Zastąp gest po torze lub wielopunktowy | Wystarcza jeden prosty ruch wskaźnika, chyba że gest jest niezbędny. | Inne działanie |
| A-2.5.2 | [A](https://www.w3.org/TR/WCAG22/#pointer-cancellation) Naciśnij, odsuń i puść | Operację przy puszczeniu można anulować lub działa dopuszczalny wariant. | Kolejność zdarzeń |
| A-2.5.3 | [A](https://www.w3.org/TR/WCAG22/#label-in-name) Porównaj nazwy widoczne i odczytywane | Nazwa dostępna zawiera widoczną etykietę. | Pary nazw |
| A-2.5.4 | [A](https://www.w3.org/TR/WCAG22/#motion-actuation) Wyłącz wykrywanie ruchu | Kontrolka zastępuje ruch urządzenia lub osoby i można wyłączyć przypadkowe uruchomienie poza wyjątkami. | Ustawienia i kontrolka |
| A-2.5.7 | [AA](https://www.w3.org/TR/WCAG22/#dragging-movements) Zastąp przeciąganie | Jeden wskaźnik bez przeciągania wystarcza poza wyjątkami. | Kliknięcia |
| A-2.5.8 | [AA](https://www.w3.org/TR/WCAG22/#target-size-minimum) Zmierz aktywne granice | W celu mieści się kwadrat 24 × 24 px CSS lub zachodzi wyjątek. Dla wyjątku odstępów wyznacz koło o średnicy 24 px na środku prostokąta otaczającego każdy mały cel. Koło nie przecina innych celów ani takich kół. | Geometria i wyjątek |

## Zrozumiałość

| ID | Próba | Warunek zaliczenia | Dowód |
|---|---|---|---|
| A-3.1.1 | [A](https://www.w3.org/TR/WCAG22/#language-of-page) Sprawdź język strony | Deklaracja odpowiada głównej treści. | Kod języka |
| A-3.1.2 | [AA](https://www.w3.org/TR/WCAG22/#language-of-parts) Odczytaj obcojęzyczne fragmenty | Wymagane zmiany języka są oznaczone. | Znaczniki i odczyt |
| A-3.2.1 | [A](https://www.w3.org/TR/WCAG22/#on-focus) Ustaw fokus na każdej kontrolce | Sam fokus nie zmienia kontekstu. | Zapis przejść |
| A-3.2.2 | [A](https://www.w3.org/TR/WCAG22/#on-input) Zmień ustawienie | Zmiana kontekstu następuje po uprzedzeniu lub świadomym działaniu. | Ostrzeżenie i skutek |
| A-3.2.3 | [AA](https://www.w3.org/TR/WCAG22/#consistent-navigation) Porównaj nawigację | Kolejność pozostaje taka sama, chyba że zmienia ją użytkownik. | Kolejność elementów |
| A-3.2.4 | [AA](https://www.w3.org/TR/WCAG22/#consistent-identification) Porównaj te same funkcje | Sposób rozpoznania jest spójny w zbiorze. | Pary |
| A-3.2.6 | [A](https://www.w3.org/TR/WCAG22/#consistent-help) Znajdź powtarzalne opcje pomocy | Pomoc zachowuje względne miejsce, chyba że przeniesie ją użytkownik. | Układ stron |
| A-3.3.1 | [A](https://www.w3.org/TR/WCAG22/#error-identification) Wyślij błędną wartość | Tekst wskazuje pole i wykryty problem. | Treść błędu |
| A-3.3.2 | [A](https://www.w3.org/TR/WCAG22/#labels-or-instructions) Zacznij wypełniać każde pole | Etykiety lub instrukcje wyjaśniają oczekiwane dane. | Pole i wskazówka |
| A-3.3.3 | [AA](https://www.w3.org/TR/WCAG22/#error-suggestion) Popełnij możliwy do naprawy błąd | Podano znany bezpieczny sposób poprawy. | Poprawka |
| A-3.3.4 | [AA](https://www.w3.org/TR/WCAG22/#error-prevention-legal-financial-data) Sprawdź ważne operacje na przykładach | Objęte kryterium zobowiązania, zmiany i odpowiedzi można odwrócić, sprawdzić z poprawą lub przejrzeć i potwierdzić. | Droga naprawy |
| A-3.3.7 | [A](https://www.w3.org/TR/WCAG22/#redundant-entry) Powtórz dane w jednym procesie | Poprzednie wpisy są dostępne do wyboru lub wypełnione poza wyjątkami. | Powtórzone pola |
| A-3.3.8 | [AA](https://www.w3.org/TR/WCAG22/#accessible-authentication-minimum) Przejdź każdy krok logowania | Brak wymaganego testu pamięci lub zagadki bez dopuszczalnej pomocy, alternatywy lub wyjątku. Sprawdź wklejanie i autouzupełnianie. | Metody logowania |

## Współpraca z technologiami wspomagającymi

| ID | Próba | Warunek zaliczenia | Dowód |
|---|---|---|---|
| A-4.1.2 | [A](https://www.w3.org/TR/WCAG22/#name-role-value) Sprawdź czytnikiem każdą kontrolkę, także wbudowaną | Czytnik zna nazwę i rolę. Użytkownik może zmieniać dostępne wartości i stany. Zmiany docierają do narzędzi wspomagających. | Drzewo i odczyt |
| A-4.1.3 | [AA](https://www.w3.org/TR/WCAG22/#status-messages) Wywołaj zmianę stanu bez zmiany fokusu | Czytnik ogłasza wynik bez przenoszenia fokusu. | Zapis odczytu |
