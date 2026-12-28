# T13 UI Standard

[![Licencja MITNC-1.1](docs/assets/license-pl.svg)](LICENSE)

**PL** | [EN](README.md)

Dziewięć skilli i 132 próby do projektowania, wdrażania i oceny interfejsów. Zachowaj styl swojego produktu. Za pomocą wspólnych pytań sprawdzisz, czy użytkownicy mogą wykonać zadanie.

**[Pobierz skille](https://github.com/t13foundation/t13-ui-standard/releases/download/v1.0.0/t13-ui-skills-1.0.0.zip)** · [Przewodnik offline](https://github.com/t13foundation/t13-ui-standard/releases/download/v1.0.0/t13-ui-standard-1.0.0.html) · [Listy kontrolne (CSV, ZIP)](https://github.com/t13foundation/t13-ui-standard/releases/download/v1.0.0/t13-ui-checklists-1.0.0.zip)

## Instalacja

1. Rozpakuj archiwum ze skillami. Skopiuj wybrane foldery do katalogu skilli agenta. Zachowaj ich pełną zawartość, w tym materiały, ewentualne skrypty i licencję.
2. Otwórz nową rozmowę i użyj dokładnej nazwy skilla. Każdy wyeksportowany folder działa samodzielnie.
3. Otwórz pobrany przewodnik lub plik [index.html](index.html) w lokalnej kopii repozytorium. Możesz wyszukać temat lub numer zasady, porównać wymiary i sprawdzić, z jakich list korzysta dany skill.

Aby przygotować przenośne foldery z repozytorium, użyj `python3` w wersji 3.10 lub nowszej. Wybierz nowy folder docelowy. Pliki źródłowe korzystają ze wspólnej dokumentacji, dlatego zainstaluj wyeksportowane kopie.

```sh
python3 tools/review.py export ../t13-ui-skills
```

## Wybierz skill

- [t13-ui-design](skills/t13-ui-design/SKILL.md) pomaga zaplanować zadanie, stany i role wizualne.
- [t13-ui-implementation](skills/t13-ui-implementation/SKILL.md) wdraża uzgodniony projekt i sprawdza jego działanie.
- [t13-ui-qa](skills/t13-ui-qa/SKILL.md) planuje ocenę i łączy wyniki. Do węższego zadania wybierz specjalizację.
  - [Jakość wizualna](skills/t13-ui-visual-qa/SKILL.md)
  - [Użyteczność](skills/t13-ui-usability-qa/SKILL.md)
  - [Dostępność](skills/t13-ui-accessibility-qa/SKILL.md)
  - [Responsywność](skills/t13-ui-responsive-qa/SKILL.md)
  - [Treść i język](skills/t13-ui-content-qa/SKILL.md)
  - [Spójność systemu](skills/t13-ui-system-qa/SKILL.md)

> Użyj t13-ui-qa do oceny zapisu adresu w mojej aplikacji. Sprawdź puste pole, popraw je i ponownie otwórz zapisany wpis. Podaj kroki, obserwacje i dowody dla każdej próby. Pozostaw aplikację bez zmian.

## Skorzystaj z list kontrolnych

Przeczytaj, [dlaczego sprawdzamy te zasady](docs/pl/why.md). Wybierz [metodę oceny](docs/pl/audit.md) i przygotuj arkusz dla własnego projektu według [instrukcji](docs/pl/guide.md).

| Rozdział | Liczba prób |
|---|---:|
| [Użyteczność i badania z udziałem ludzi](docs/pl/principles.md) | 13 |
| [Pismo, kolor, odstępy, kształt i układ](docs/pl/foundations.md) | 21 |
| [Komponenty i ich stany](docs/pl/components.md) | 20 |
| [Zadania, język i spójność systemu](docs/pl/patterns.md) | 18 |
| [Dostępność stron](docs/pl/accessibility.md) | 55 |
| [Aplikacje natywne](docs/pl/platforms.md) | 5 |

Arkusz zawiera dowody dla zadeklarowanego zakresu. Osoba oceniająca sprawdza, czy uzasadniają każdy wynik. Pokaż też wymagania produktu, wyłączenia i brakujące dowody.

## Wprowadzanie zmian

Aktualizuj oba języki razem. Zachowaj identyfikatory, podaj przypadek poprawny i błędny, pomiń prywatne zrzuty. Odśwież katalog offline i uruchom testy.

```sh
python3 tools/build_index.py
python3 -m unittest discover -s tests -v
```

## Licencja

[MITNC-1.1](LICENSE) obejmuje treści, skille i narzędzia. Źródła są dostępne na warunkach i z wyłączeniami opisanymi w licencji. Do każdej rozpowszechnianej kopii dołącz pełną treść licencji.
