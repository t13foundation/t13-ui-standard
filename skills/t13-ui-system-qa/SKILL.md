---
name: t13-ui-system-qa
description: "Check token use, component reuse and changes across views. Sprawdź tokeny, użycie komponentów i wpływ zmian na widoki."
---

# T13 UI Standard

## EN

Check token use, component reuse and changes across views. Use the task language. Read the review procedure first, then the linked checklists. Confirm the local profile and scope before testing.

[Review procedure](../../docs/en/audit.md) · [Foundations](../../docs/en/foundations.md) · [Components](../../docs/en/components.md) · [Patterns](../../docs/en/patterns.md)

Trace a value from definition to computed output in every affected host. Compare the same state and size. Distinguish a local copy, a missing role and an approved variant. Run SYS. Never alter shared values during review. Review only. Give rule IDs, steps, evidence and counts by status. A sample covers only those cases.

For a first release, document the absence of an earlier version, preserve a baseline and judge current consistency separately. A missing comparison for an existing release is BLOCKED.

For a web measurement, evaluate the [optional function](../../tools/measure.js) with one rendered element in an isolated local page. Wait for the result. It reports box coordinates, computed styles, client and scroll sizes, then hits at the centre, left, right, top and bottom. True means the element or its child received that point. Null means outside the window. False needs investigation. Confirm by interaction. The font list cannot identify the actual glyph font. Check that separately.

## PL

Sprawdź tokeny, użycie komponentów i wpływ zmian na widoki. Użyj języka zadania. Przeczytaj najpierw procedurę oceny, potem podane listy kontrolne. Przed próbami ustal profil i zakres.

[Procedura oceny](../../docs/pl/audit.md) · [Podstawy](../../docs/pl/foundations.md) · [Komponenty](../../docs/pl/components.md) · [Wzorce](../../docs/pl/patterns.md)

Prześledź wartość od definicji do wyniku w każdym widoku objętym zmianą. Porównaj ten sam stan i rozmiar. Odróżnij lokalną kopię, brakującą rolę i zatwierdzony wariant. Wykonaj SYS. Nie zmieniaj wspólnych wartości podczas oceny. Tylko ocena. Podaj identyfikatory zasad, kroki, dowody i liczby według statusu. Próba obejmuje tylko sprawdzone przypadki.

Przy pierwszym wydaniu udokumentuj brak wcześniejszej wersji, zachowaj punkt odniesienia i oceń osobno bieżącą spójność. Brak porównania dla istniejącego wydania oznacza BLOCKED.

Do pomiaru strony możesz użyć [funkcji pomocniczej](../../tools/measure.js). Wywołaj ją dla jednego wyświetlonego elementu na lokalnej stronie w osobnej sesji. Zaczekaj na wynik. Otrzymasz położenie, style, rozmiary obszaru widocznego i przewijanego oraz trafienia w środku, po lewej, prawej, u góry i u dołu. Wartość true oznacza trafienie w element lub jego część, null punkt poza oknem, a false wymaga wyjaśnienia. Potwierdź wynik kliknięciem. Lista krojów nie wskazuje, który wyświetlił dany znak. Sprawdź to osobno.
