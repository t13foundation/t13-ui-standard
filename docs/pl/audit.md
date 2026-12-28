# Jak przeprowadzić ocenę

1. Zapisz cel oceny, wersję, środowisko, zadanie, rolę i granice. Użyj danych przykładowych w oddzielnej sesji. Zachowaj prywatne zrzuty poza pakietem. Ocena nie daje zgody na zmiany ani publikację.
2. Zbuduj spis na podstawie rzeczywistych wejść. Uwzględnij zakładki, okna, inne drogi, naprawę błędów i wynik po powrocie. Porównaj trasy z widocznymi wejściami. Sam katalog nie potwierdza działania w produkcie.
3. Dla każdego zadania wypisz obsługiwane role, stany, motywy, języki, urządzenia, metody obsługi, długości danych i silniki. Uwzględnij obsługiwane szerokości 320, 375, 390, 768, 1024, 1440 i 1920 px CSS, niskie okna, obie orientacje i każdy próg układu ±1 px. Mierz faktyczny obszar treści. Wąski podgląd w szerokim oknie to osobny przypadek.
4. Przed testem ustal wymagane kombinacje i uzasadnij wyłączenia. Pełna ocena obejmuje wszystkie właściwe kombinacje i zasady. Przy wąskiej ocenie nazwij dokładny zakres wraz z sąsiednimi elementami objętymi zmianą. Rozdziel obejrzenie stanu od wykonania całego zadania w danej konfiguracji.
5. Zacznij od zwykłego wejścia. Zapisz pierwszą przeszkodę. Klikaj, dotykaj i używaj klawiszy bez wymuszania działań. Zaczekaj na wynik, wróć i skorzystaj z niego. Sprawdź źródło, zmierz wartości po wyświetleniu, oceń widok, przejdź zadanie i w odpowiednich próbach posłuchaj czytnika ekranu. Rozlicz te metody osobno. Skan automatyczny obejmuje tylko część zadania.
6. Dla każdej reguły i próby podaj identyfikator, warunki, kroki, oczekiwanie, obserwację i lokalizację dowodu. PASS wymaga kompletu dowodów, FAIL oznacza wykazaną wadę, BLOCKED brak dowodu lub dostępu, a N/A potwierdzony brak zastosowania. Rozdziel próby o różnych wynikach. Pokaż też niesprawdzone pozycje.
7. Określ skutek. Może to być szkoda, blokada zadania, dodatkowa praca lub drobiazg. Wskaż, kogo dotyczy. Oddziel przeszkodę od preferencji. Przy ocenie eksperckiej pokaż konkurujące sygnały, możliwą pomyłkę i najmniejszą poprawkę. Bez kryterium lub obserwacji oznacz uwagę jako sugestię.
8. Rozlicz wszystkie statusy względem ustalonej liczby prób. Wada, brak wiersza, blokada lub pominięta próba wykluczają odbiór tego zakresu. Użyj UNTESTED dla zaplanowanych prób oczekujących na wykonanie. Powtórzenia licz w obrębie jednej próby. Pusty zbiór niczego nie dowodzi. Po naprawie powtórz wadliwą próbę i podobną poprawną. Zapisz nową wersję i zachowaj pierwotny wynik.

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
