# T13 UI Standard

[English](README.md) · PL

Dwujęzyczne zasady projektowania interfejsów, instrukcje dla agentów i praktyczne testy użyteczności, dostępności oraz spójności wizualnej.

**Sprawdź w dwie minuty.** Otwórz lokalnie [przykłady](examples/index.html#pl). Wybierz zakładkę **Tabela**, pokaż otwarte zadania i dodaj koszty. Zaznacz **Dodaj błąd**, ponownie wybierz otwarte zadania i porównaj. Obie wersje wyglądają wiarygodnie. Tylko jedna podaje właściwą sumę.

## Od czego zacząć

1. **Projektujesz zadanie?** Zacznij od [T13 UI Principles](docs/pl/principles.md). Wybierz [profil](docs/pl/foundations.md) odpowiedni do pracy użytkownika. Zachowaj styl produktu.
2. **Budujesz widoki?** Wybierz [komponenty](docs/pl/components.md), a potem połącz je w [pełne zadania](docs/pl/patterns.md). Uwzględnij błędy i powrót. Na bieżąco sprawdzaj [dostępność stron](docs/pl/accessibility.md).
3. **Oceniasz wynik?** Przejdź przez [procedurę oceny](docs/pl/audit.md). Przed testem zapisz zakres. W [instrukcji](docs/pl/guide.md) znajdziesz sposób przygotowania arkusza, dołączenia dowodów i sprawdzenia braków.

W obu językach 116 prób ma te same identyfikatory. Produkt może dodać wymagania marki i platformy. Zachowaj wspólne kryteria wyniku, nawet jeśli zmienią się typografia, kolory lub odstępy.

## Instrukcje dla agentów

W katalogu głównym repozytorium uruchom polecenie z użyciem `python3` w wersji 3.10 lub nowszej. Wystarczą wbudowane moduły.

```sh
python3 tools/review.py export ../t13-ui-skills
```

Wybierz nowy katalog docelowy. Skopiuj **cały wyeksportowany folder** wybranej instrukcji do katalogu skilli obsługiwanego przez agenta. Zachowaj materiały i licencję. Każdy folder działa samodzielnie. Źródła w repozytorium korzystają ze wspólnych dokumentów. Opcjonalne narzędzie do raportów pozostaje w repozytorium.

- [Projektowanie](skills/t13-ui-design/SKILL.md) · [Wdrożenie](skills/t13-ui-implementation/SKILL.md) · [Pełna ocena](skills/t13-ui-qa/SKILL.md)
- [Jakość wizualna](skills/t13-ui-visual-qa/SKILL.md) · [Użyteczność](skills/t13-ui-usability-qa/SKILL.md) · [Dostępność](skills/t13-ui-accessibility-qa/SKILL.md)
- [Układ na różnych ekranach](skills/t13-ui-responsive-qa/SKILL.md) · [Treść](skills/t13-ui-content-qa/SKILL.md) · [System projektowy](skills/t13-ui-system-qa/SKILL.md)

> Użyj `t13-ui-qa` do oceny przykładowego formularza rezerwacji. Sprawdź puste pole oraz wartości 5 i 2 w obu językach. Porównaj oba ustawienia błędu przy obsłudze klawiaturą. Ogranicz ocenę do A-3.3.1 i A-3.3.3. Podaj kroki, obserwacje i liczby. Pozostaw pliki bez zmian.

## Zmiany i licencja

Do zmiany dołącz przykład poprawny i wadliwy. Zaktualizuj oba języki, zachowaj identyfikatory zasad i uruchom [testy](docs/pl/guide.md). Używaj fikcyjnych danych. Zachowaj prywatne zrzuty poza repozytorium.

[MITNC-1.1](LICENSE) obejmuje treści, instrukcje, przykłady i narzędzia. Źródła są dostępne na warunkach i z wyłączeniami opisanymi w licencji. Zachowaj pełną licencję w rozpowszechnianych kopiach.
