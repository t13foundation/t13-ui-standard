---
name: t13-ui-responsive-qa
description: "Test layout changes, zoom, touch and small windows. Sprawdź zmiany układu, powiększenie, dotyk i małe okna."
---

# T13 UI Standard

## EN

Test layout changes, zoom, touch and small windows. Use the task language. Read the review procedure first, then the linked checklists. Confirm the local profile and scope before testing.

[Review procedure](../../docs/en/audit.md) · [Rationale](../../docs/en/why.md) · [Field guide](../../docs/en/guide.md) · [Principles](../../docs/en/principles.md) · [Foundations](../../docs/en/foundations.md) · [Components](../../docs/en/components.md) · [Patterns](../../docs/en/patterns.md) · [Accessibility](../../docs/en/accessibility.md) · [Platforms](../../docs/en/platforms.md)

Check TYPE-06 and LAY-06. Pair long translations with narrow panels. For native layouts include NAT-02 through NAT-05.

Run LAY and applicable resize, reflow, spacing, orientation and pointer checks. Log viewport and container separately. Find the first width that breaks. Capture both sides, probe the real target and finish the task there. Label emulation. Review only. Give rule IDs, steps, evidence and counts by status. A sample covers only those cases.

Test a wide touch display and a narrow window with a mouse. At 200% text, distinguish a local scroll area from a page that scrolls in two directions. Confirm the last item is reachable by key.

For a web measurement, evaluate the [optional function](../../tools/measure.js) with one rendered element in an isolated local page. Wait for the result. It reports box coordinates, computed styles, client and scroll sizes, then hits at the centre, left, right, top and bottom. True means the element or its child received that point. Null means no usable box, unavailable hit test or a point outside the window. Inspect corner samples and ancestor layers for clipping and fading. Verify actual pixels. False needs investigation. Confirm by interaction. The font list cannot identify the actual glyph font. Check that separately.

## PL

Sprawdź zmiany układu, powiększenie, dotyk i małe okna. Użyj języka zadania. Przeczytaj najpierw procedurę oceny, potem podane listy kontrolne. Przed próbami ustal profil i zakres.

[Procedura oceny](../../docs/pl/audit.md) · [Uzasadnienie](../../docs/pl/why.md) · [Instrukcja](../../docs/pl/guide.md) · [Zasady](../../docs/pl/principles.md) · [Podstawy](../../docs/pl/foundations.md) · [Komponenty](../../docs/pl/components.md) · [Wzorce](../../docs/pl/patterns.md) · [Dostępność](../../docs/pl/accessibility.md) · [Platformy](../../docs/pl/platforms.md)

Sprawdź TYPE-06 i LAY-06. Łącz długie tłumaczenia z wąskimi panelami. W układach natywnych uwzględnij NAT-02 do NAT-05.

Wykonaj LAY i właściwe próby skalowania, przepływu treści, odstępów, orientacji i wskaźnika. Zapisz osobno wymiary okna i kontenera. Znajdź pierwszą wadliwą szerokość. Pokaż obie strony progu, sprawdź faktyczny cel i dokończ tam zadanie. Oznacz symulację. Tylko ocena. Podaj identyfikatory zasad, kroki, dowody i liczby według statusu. Próba obejmuje tylko sprawdzone przypadki.

Sprawdź szeroki ekran dotykowy i wąskie okno z myszą. Przy tekście 200% odróżnij przewijany fragment od strony przewijanej w obu kierunkach. Sprawdź, czy klawiaturą można dotrzeć do ostatniego elementu.

Do pomiaru strony możesz użyć [funkcji pomocniczej](../../tools/measure.js). Wywołaj ją dla jednego wyświetlonego elementu na lokalnej stronie w osobnej sesji. Zaczekaj na wynik. Otrzymasz położenie, style, rozmiary obszaru widocznego i przewijanego oraz trafienia w środku, po lewej, prawej, u góry i u dołu. Wartość true oznacza trafienie w element lub jego część, null brak obszaru, brak pomiaru lub punkt poza oknem, a false wymaga wyjaśnienia. Sprawdź narożniki i warstwy nadrzędne pod kątem przycięcia i przezroczystości. Zbadaj rzeczywiste piksele. Potwierdź wynik kliknięciem. Lista krojów nie wskazuje, który wyświetlił dany znak. Sprawdź to osobno.
