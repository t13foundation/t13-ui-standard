---
name: t13-ui-visual-qa
description: "Review typography, hierarchy, spacing and visual craft. Oceń typografię, hierarchię, odstępy i kompozycję."
---

# T13 UI Standard

## EN

Review typography, hierarchy, spacing and visual craft. Use the task language. Read the review procedure first, then the linked checklists. Confirm the local profile and scope before testing.

[Review procedure](../../docs/en/audit.md) · [Patterns](../../docs/en/patterns.md) · [Principles](../../docs/en/principles.md) · [Foundations](../../docs/en/foundations.md)

Inspect the whole view first. Compare related elements in the same state. Pair each visible anomaly with actual measurements and the intended relationship. Distinguish a scale choice from a collision. Check TYPE and VIS. Review only. Give rule IDs, steps, evidence and counts by status. A sample covers only those cases.

Compare a full view and a detail at actual size. Measure text after fonts load. For themes with images or transparency check the composite background. A missing source file can block SYS-02 while VIS-02 remains measurable.

For a web measurement, evaluate the [optional function](../../tools/measure.js) with one rendered element in an isolated local page. Wait for the result. It reports box coordinates, computed styles, client and scroll sizes, then hits at the centre, left, right, top and bottom. True means the element or its child received that point. Null means outside the window. False needs investigation. Confirm by interaction. The font list cannot identify the actual glyph font. Check that separately.

## PL

Oceń typografię, hierarchię, odstępy i kompozycję. Użyj języka zadania. Przeczytaj najpierw procedurę oceny, potem podane listy kontrolne. Przed próbami ustal profil i zakres.

[Procedura oceny](../../docs/pl/audit.md) · [Wzorce](../../docs/pl/patterns.md) · [Zasady](../../docs/pl/principles.md) · [Podstawy](../../docs/pl/foundations.md)

Najpierw obejrzyj cały widok. Porównaj powiązane elementy w tym samym stanie. Do każdej widocznej anomalii dołącz pomiary i zamierzoną relację. Odróżnij wybór skali od kolizji. Sprawdź TYPE i VIS. Tylko ocena. Podaj identyfikatory zasad, kroki, dowody i liczby według statusu. Próba obejmuje tylko sprawdzone przypadki.

Porównaj cały widok i szczegół w rzeczywistym rozmiarze. Mierz tekst po wczytaniu krojów. Przy obrazach lub przezroczystości sprawdź wynikowy kolor tła. Brak pliku źródłowego może zablokować SYS-02, gdy VIS-02 nadal da się zmierzyć.

Do pomiaru strony możesz użyć [funkcji pomocniczej](../../tools/measure.js). Wywołaj ją dla jednego wyświetlonego elementu na lokalnej stronie w osobnej sesji. Zaczekaj na wynik. Otrzymasz położenie, style, rozmiary obszaru widocznego i przewijanego oraz trafienia w środku, po lewej, prawej, u góry i u dołu. Wartość true oznacza trafienie w element lub jego część, null punkt poza oknem, a false wymaga wyjaśnienia. Potwierdź wynik kliknięciem. Lista krojów nie wskazuje, który wyświetlił dany znak. Sprawdź to osobno.
