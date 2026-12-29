# T13 UI Standard

[![Licencja MITNC-1.1](docs/assets/license-pl.svg)](LICENSE)

**PL** | [EN](README.md)

Dziesięć skilli i 152 próby do projektowania, wdrażania i oceny interfejsów. Zachowaj styl swojego produktu. Za pomocą wspólnych pytań sprawdzisz, czy użytkownicy mogą wykonać zadanie.

[Mapa skilli](#wybierz-skill) · [Antywzorce](docs/pl/antipatterns.md) · [Wydania](https://github.com/t13foundation/t13-ui-standard/releases)

Zacznij od jednego zadania. Projektuj z `t13-ui-design`, porównuj pomysły z `t13-ui-critique`, wdrażaj z `t13-ui-implementation`, a odbiór zaplanuj z `t13-ui-qa`. Agent może sprawdzić dostępne widoki i pliki. Do oceny zachowania potrzebuje działającego interfejsu. Do potwierdzenia odczytu potrzebny jest czytnik, do prób sprzętowych urządzenie, a do pomiarów USE uczestnicy. Brak dowodu pozostaje widoczny.

## Instalacja

Dla wersji 1.1.0 przygotuj foldery z tej kopii repozytorium. Użyj narzędzia python3 w wersji 3.10 lub nowszej i wybierz nowy folder docelowy. Jeśli korzystasz z archiwum wydania, sprawdź zgodność wersji. Archiwum zawiera już przenośne foldery.

```sh
python3 tools/review.py export ../t13-ui-skills
```

1. Skopiuj potrzebne foldery z eksportu do katalogu skilli agenta. Zachowaj materiały, skrypty i licencję. Foldery źródłowe korzystają ze wspólnej dokumentacji i nie działają pojedynczo.
2. Otwórz nową rozmowę i użyj dokładnej nazwy skilla. Wybierz jeden do konkretnego pytania.
3. Otwórz lokalnie [index.html](index.html), aby przejrzeć przewodnik, wyszukać zasadę po numerze i porównać wymiary.

## Wybierz skill

- [t13-ui-design](skills/t13-ui-design/SKILL.md) pomaga zaplanować zadanie, stany i role wizualne.
- [t13-ui-critique](skills/t13-ui-critique/SKILL.md) porównuje kierunki wizualne i wskazuje, co zachować, zmienić lub sprawdzić.
- [t13-ui-implementation](skills/t13-ui-implementation/SKILL.md) wdraża uzgodniony projekt i sprawdza jego działanie.
- [t13-ui-qa](skills/t13-ui-qa/SKILL.md) planuje ocenę i łączy wyniki. Do węższego zadania wybierz specjalizację.
  - [Jakość wizualna](skills/t13-ui-visual-qa/SKILL.md)
  - [Użyteczność](skills/t13-ui-usability-qa/SKILL.md)
  - [Dostępność](skills/t13-ui-accessibility-qa/SKILL.md)
  - [Responsywność](skills/t13-ui-responsive-qa/SKILL.md)
  - [Treść i język](skills/t13-ui-content-qa/SKILL.md)
  - [Spójność systemu](skills/t13-ui-system-qa/SKILL.md)

> Użyj t13-ui-critique na stronie wydarzenia. Czy ogromna data pomaga odnaleźć właściwy spektakl? Porównaj dwa warianty. Zachowaj charakter plakatu.

> Użyj t13-ui-qa do oceny zapisu adresu w mojej aplikacji. Sprawdź puste pole, popraw je i ponownie otwórz zapisany wpis. Podaj kroki, obserwacje i dowody dla każdej próby. Pozostaw aplikację bez zmian.

## Skorzystaj z list kontrolnych

Przeczytaj, [dlaczego sprawdzamy te zasady](docs/pl/why.md). Wybierz [metodę oceny](docs/pl/audit.md) i przygotuj arkusz dla własnego projektu według [instrukcji](docs/pl/guide.md).

| Rozdział | Liczba prób |
|---|---:|
| [Antywzorce i świadome wyjątki](docs/pl/antipatterns.md) | 20 |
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

Opcjonalna próba przeglądarkowa wymaga środowiska Python z pakietem Playwright i jego przeglądarką Chromium. Uruchom `python3 tests/browser.py`.

## Licencja

[MITNC-1.1](LICENSE) obejmuje treści, skille i narzędzia. Źródła są dostępne na warunkach i z wyłączeniami opisanymi w licencji. Do każdej rozpowszechnianej kopii dołącz pełną treść licencji.
