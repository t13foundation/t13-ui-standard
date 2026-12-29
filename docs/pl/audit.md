# Jak przeprowadzić ocenę

1. Zapisz cel oceny, wersję, środowisko, zadanie, rolę i granice. Użyj danych przykładowych w oddzielnej sesji. Zachowaj prywatne zrzuty poza pakietem. Ocena nie daje zgody na zmiany ani publikację.
2. Zbuduj spis na podstawie rzeczywistych wejść. Uwzględnij zakładki, okna, inne drogi, naprawę błędów i wynik po powrocie. Porównaj trasy z widocznymi wejściami. Sam katalog nie potwierdza działania w produkcie.
3. Dla każdego zadania wypisz obsługiwane role, stany, motywy, języki, urządzenia, metody obsługi, długości danych i silniki. Uwzględnij obsługiwane szerokości 320, 375, 390, 768, 1024, 1440 i 1920 px CSS, niskie okna, obie orientacje i każdy próg układu ±1 px. Mierz faktyczny obszar treści. Wąski podgląd w szerokim oknie to osobny przypadek.
4. Przed testem ustal wymagane kombinacje i uzasadnij wyłączenia. Pełna ocena obejmuje wszystkie właściwe kombinacje i zasady. Przy wąskiej ocenie nazwij dokładny zakres wraz z sąsiednimi elementami objętymi zmianą. Rozdziel obejrzenie stanu od wykonania całego zadania w danej konfiguracji.
5. Zacznij od zwykłego wejścia. Zapisz pierwszą przeszkodę. Klikaj, dotykaj i używaj klawiszy bez wymuszania działań. Zaczekaj na wynik, wróć i skorzystaj z niego. Sprawdź źródło, zmierz wartości po wyświetleniu, oceń widok, przejdź zadanie i w odpowiednich próbach posłuchaj czytnika ekranu. Rozlicz te metody osobno. Skan automatyczny obejmuje tylko część zadania.
6. Dla każdej reguły i próby podaj identyfikator, warunki, kroki, oczekiwanie, obserwację i lokalizację dowodu. PASS wymaga kompletu dowodów, FAIL oznacza wykazaną wadę, BLOCKED brak dowodu lub dostępu, a N/A potwierdzony brak zastosowania. Rozdziel próby o różnych wynikach. Pokaż też niesprawdzone pozycje.
7. Określ skutek. Może to być szkoda, blokada zadania, dodatkowa praca lub drobiazg. Wskaż, kogo dotyczy. Oddziel przeszkodę od preferencji. Przy ocenie eksperckiej pokaż konkurujące sygnały, możliwą pomyłkę i najmniejszą poprawkę. Bez kryterium lub obserwacji oznacz uwagę jako sugestię.
8. Rozlicz wszystkie statusy względem ustalonej liczby prób. Wada, brak wiersza, blokada lub pominięta próba wykluczają odbiór tego zakresu. Użyj UNTESTED dla zaplanowanych prób oczekujących na wykonanie. Powtórzenia licz w obrębie jednej próby. Pusty zbiór niczego nie dowodzi. Po naprawie powtórz wadliwą próbę i podobną poprawną. Zapisz nową wersję i zachowaj pierwotny wynik.

Przy pytaniu o koncepcję wybierz krytykę projektu. Przy problemie wymagającym pomiaru wybierz ocenę wizualną. W trybach inspection i full uwzględnij wszystkie 20 [prób dotyczących antywzorców](antipatterns.md). W podsumowaniu policz wspólną przyczynę raz. Zachowaj wszystkie powiązane wiersze z dowodami.

## Która zasada ma pierwszeństwo?

Wymagane wyniki obowiązują wszystkie marki. Lokalne systemy mogą dodać próby i zastąpić wartości startowe nazwanymi rolami. Lokalna wartość nie znosi wymogu dostępności, ochrony ani wyniku zadania. Gdy obowiązki są sprzeczne, zapisz oba i wstrzymaj decyzję. Dla wyjątku podaj zakres, powód, właściciela, dowód zastępczy i warunek ponownej oceny. Warunki wyjątków zewnętrznych sprawdź w oryginalnej specyfikacji.

## Jak czytać zasadę

- **MUST** oznacza wymagany wynik każdego wiersza, który ma zastosowanie. **MUST NOT** oznacza zakaz opisanych skutków, takich jak podwójna opłata czy niezauważalna utrata pracy.
- **SHOULD** oznacza wartości wyjściowe w profilach. Uzasadnij wybór innej wartości. **MAY** obejmuje opcjonalne sposoby wykonania i przykłady. Preferencja nie obniża wymaganego progu.
- Identyfikator z prefiksem A- prowadzi do zewnętrznego wymogu dla stron. UX to próby eksperckie. USE wymaga udziału ludzi. Pozostałe próby opisują praktykę T13. Pomiar pokaże wielkość odstępu. Nie powie, czy ktoś zrozumiał podział na grupy.

## Przykład ustalenia

**VIS-02 · FAIL · dodatkowa praca.** Przy szerokości 390 px wybierz wiersz. Jego opcje pojawiają się 180 px niżej, pod dwiema niezwiązanymi grupami. Pierwsza z nich zaczyna się 12 px od wiersza. Można omyłkowo zmienić inny element. Umieść opcje pod wybranym wierszem lub otwórz widoczny panel z nazwą. Powtórz próbę na ostatnim wierszu, potem powiększ tekst. Dołącz oba pomiary i przebieg. Wspólne wartości odstępów sprawdź osobno w SYS-02.

## Krótki słownik

Fokus wskazuje, gdzie zadziała następny klawisz. Próg układu to szerokość, przy której zmienia się rozmieszczenie elementów. Czytnik ekranu odczytuje informacje z interfejsu. Nazwa dostępna to etykieta, której używa do opisania kontrolki. Widok docelowy to ekran, na którym faktycznie używa się komponentu. Przepływ treści opisuje, jak elementy układają się po zmianie dostępnej przestrzeni.

## Ustal zasady przed liczeniem

- Wymagania zewnętrzne mają własne warunki. A- obejmuje stronę lub oznaczoną adaptację natywną. NAT dotyczy widoków natywnych. Zapisz datę i źródło. Dla każdego zadania przypisz próby do rzeczywistych widoków, ról i stanów. Zapisz powody wyłączeń.
- Sprawdź każdą obsługiwaną wartość. Łącz warunki, które wpływają na siebie, np. język × szerokość, motyw × stan i rola × działanie. Przy 320 px CSS sprawdź każdy obsługiwany język. W układach od prawej do lewej sprawdź kolejność czytania, kierunek nawigacji i liczby w tekście. Połącz takie same warunki tylko z dowodem zgodności kodu i danych. Wypisz niesprawdzone połączenia. Suma ocen wybranych fragmentów nadal dotyczy tylko tych fragmentów.
- W ocenie eksperckiej oddziel 3 próby USE. Jeśli w pełnej ocenie potrzeba ludzi lub odczytu głosowego, brak dowodu oznacza BLOCKED. Nie zgaduj wyniku. Pominięty ekran pozostaje UNTESTED.
- Brak wymaganego wyniku może zablokować odbiór. Wartość początkowa jest wskazówką do czasu przyjęcia jej przez produkt. Prostokątny panel z okrągłym przyciskiem przechodzi próbę kształtu, jeśli oba elementy odpowiadają rolom i mieści się obrys. Osobno sprawdź wymagania produktu. Złamanie uzgodnionej reguły zgłoś nawet po zaliczeniu wszystkich prób wspólnych.

## Oceń każdą część zadania

Jeśli zasada obejmuje kilka kontrolek, sprawdź każdą właściwą osobno. Na przykład w UI-06 przejdź osobno zakładki i zmianę strony. Nie zaliczaj obu na podstawie jednej. Sprawdź, czy odmowa lub anulowanie są równie zrozumiałe jak zgoda. Wypróbuj wolne połączenie. Zapisz czas do pierwszej możliwej czynności i porównaj go z celem produktu.

Przy ocenie stylu nazwij widoczną cechę i skutek dla zadania lub zamierzonego wrażenia. Samo stwierdzenie „pasuje do marki” nie wystarcza. Przykład AP-16 obejmuje plakat, na którym przejście od dnia do nocy odpowiada kolejności koncertów. Po zastąpieniu gradientu jednolitym tłem znika wskazówka o porze. Godziny muszą pozostać czytelne również bez koloru. Jeśli obie wersje działają i różnią się tylko nastrojem, opisz wybór jako sugestię.

## Przekaż wynik

Przeznacz jeden wiersz na przypadek i zasadę. Podaj wersję, warunki, czynność, oczekiwanie, obserwację, status, plik dowodowy i dokładne miejsce w pliku. Dodaj skutek, poprawkę i powtórkę. Przy N/A wyjaśnij, jakiego warunku brakuje i jak to sprawdzono. Przy BLOCKED opisz próbę i brakujący dowód. Nie powielaj jednej obserwacji w całej grupie.

Przykład. W PL przy 390 px wyślij pusty formularz klawiaturą. Oczekujesz nazwy pola i zakresu. Pojawia się tylko „Błąd”. Wpisz FAIL przy A-3.3.1 i A-3.3.3. Brakuje nazwy pola, opisu błędu i znanego sposobu poprawy. Wskaż komunikat w nagraniu w chwili 00:08. Na zdjęciu nie słychać czytnika. Bez dowodu odczytu wpisz dla tej części BLOCKED.

Łącząc raporty, porównaj wersję, przypadek, warunki i zasadę. Zachowaj powtórzenia razem. Przy sprzecznych wynikach ponów ten sam przypadek. Do tego czasu utrzymaj wadę lub wstrzymaj decyzję. Uwzględnij zasady lokalne, wyłączenia, braki dowodów, liczby według statusu i pozostałe ryzyko. Osoba oceniająca musi otworzyć każdy wskazany materiał i sprawdzić, czy potwierdza obserwację.

## Słowa używane w próbach

- Piksel CSS to jednostka na stronie. Wielkość rem zależy od podstawowego rozmiaru pisma strony, em od bieżącego rozmiaru, a ch od szerokości cyfry zero.
- Punkty (pt) i jednostki zależne od gęstości (dp) opisują układy na różnych urządzeniach. Jednostki sp reagują na ustawienia tekstu. Glif to widoczny kształt znaku. Linia bazowa to linia, na której stoją litery.
- Token to nazwa wspólnej wartości. Alias nadaje jej nazwę do konkretnego zadania. Odsunięcie to odległość od zewnętrznej do wewnętrznej krawędzi.
- Kontrast porównuje jasność. Przy 1:1 obie jasności są równe. Im wyższy wynik, tym większa różnica. Mierz efekt po nałożeniu wszystkich warstw.
- Okno modalne wymaga zamknięcia przed powrotem do reszty ekranu. Drzewo dostępności to lista kontrolek i powiązań dla narzędzi wspomagających. Powiązanie w kodzie pozwala ustalić, która etykieta należy do pola. Emulacja naśladuje działanie innego urządzenia.
