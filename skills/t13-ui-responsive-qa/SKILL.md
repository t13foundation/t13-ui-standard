---
name: t13-ui-responsive-qa
description: "Test layout changes, zoom, touch and small windows. Sprawdź zmiany układu, powiększenie, dotyk i małe okna."
---

# T13 UI Standard

## EN

Test layout changes, zoom, touch and small windows. Use the task language. Read the review procedure first, then the linked checklists. Confirm the local profile and scope before testing.

[Review procedure](../../docs/en/audit.md) · [Patterns](../../docs/en/patterns.md) · [Principles](../../docs/en/principles.md) · [Foundations](../../docs/en/foundations.md) · [Accessibility](../../docs/en/accessibility.md)

Run LAY and applicable resize, reflow, spacing, orientation and pointer checks. Log viewport and container separately. Find the first width that breaks. Capture both sides, probe the real target and finish the task there. Label emulation. Review only. Give rule IDs, steps, evidence and counts by status. A sample covers only those cases.

Test a wide touch display and a narrow window with a mouse. At 200% text, distinguish a local scroll area from a page that scrolls in two directions. Confirm the last item is reachable by key.

For a web measurement, evaluate the [optional function](../../tools/measure.js) with one rendered element in an isolated local page. Wait for the result. It reports box coordinates, computed styles, client and scroll sizes, then hits at the centre, left, right, top and bottom. True means the element or its child received that point. Null means outside the window. False needs investigation. Confirm by interaction. The font list cannot identify the actual glyph font. Check that separately.

## PL

Sprawdź zmiany układu, powiększenie, dotyk i małe okna. Użyj języka zadania. Przeczytaj najpierw procedurę oceny, potem podane listy kontrolne. Przed próbami ustal profil i zakres.

[Procedura oceny](../../docs/pl/audit.md) · [Wzorce](../../docs/pl/patterns.md) · [Zasady](../../docs/pl/principles.md) · [Podstawy](../../docs/pl/foundations.md) · [Dostępność](../../docs/pl/accessibility.md)

Wykonaj LAY i właściwe próby skalowania, przepływu treści, odstępów, orientacji i wskaźnika. Zapisz osobno wymiary okna i kontenera. Znajdź pierwszą wadliwą szerokość. Pokaż obie strony progu, sprawdź faktyczny cel i dokończ tam zadanie. Oznacz symulację. Tylko ocena. Podaj identyfikatory zasad, kroki, dowody i liczby według statusu. Próba obejmuje tylko sprawdzone przypadki.

Sprawdź szeroki ekran dotykowy i wąskie okno z myszą. Przy tekście 200% odróżnij przewijany fragment od strony przewijanej w obu kierunkach. Sprawdź, czy klawiaturą można dotrzeć do ostatniego elementu.

Do pomiaru strony możesz użyć [funkcji pomocniczej](../../tools/measure.js). Wywołaj ją dla jednego wyświetlonego elementu na lokalnej stronie w osobnej sesji. Zaczekaj na wynik. Otrzymasz położenie, style, rozmiary obszaru widocznego i przewijanego oraz trafienia w środku, po lewej, prawej, u góry i u dołu. Wartość true oznacza trafienie w element lub jego część, null punkt poza oknem, a false wymaga wyjaśnienia. Potwierdź wynik kliknięciem. Lista krojów nie wskazuje, który wyświetlił dany znak. Sprawdź to osobno.
