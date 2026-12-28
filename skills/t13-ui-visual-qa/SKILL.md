---
name: t13-ui-visual-qa
description: "Review typography, hierarchy, alignment, spacing, colour and contrast. Oceń typografię, hierarchię, wyrównanie, odstępy, kolor i kontrast."
---

# T13 UI Standard

## EN

Review typography, hierarchy, alignment, spacing, colour and contrast. Use the task language. Read the review procedure first, then the linked checklists. Confirm the local profile and scope before testing.

Apply UX-08 to the entire surface, including navigation. Hide captions above titles, repeated instructions and decorative marks. If nothing useful disappears, report the redundant item. Compare repeated edges and gaps across neighbouring views.

[Review procedure](../../docs/en/audit.md) · [Rationale](../../docs/en/why.md) · [Field guide](../../docs/en/guide.md) · [Principles](../../docs/en/principles.md) · [Foundations](../../docs/en/foundations.md) · [Components](../../docs/en/components.md) · [Patterns](../../docs/en/patterns.md) · [Accessibility](../../docs/en/accessibility.md) · [Platforms](../../docs/en/platforms.md)

Start with a greyscale view before reading the intended order. Record size, weight, contrast and position. Restore colour. Check TYPE, VIS, SYS-02 and A-1.4.1, A-1.4.3 and A-1.4.11. Separate expert predictions from observations of people.

Inspect the whole view first. Compare related elements in the same state. Pair each visible anomaly with actual measurements and the intended relationship. Distinguish a scale choice from a collision. Check TYPE and VIS. Review only. Give rule IDs, steps, evidence and counts by status. A sample covers only those cases.

Compare a full view and a detail at actual size. Measure text after fonts load. For themes with images or transparency check the composite background. A missing source file can block SYS-02 while VIS-02 remains measurable.

For a web measurement, evaluate the [optional function](../../tools/measure.js) with one rendered element in an isolated local page. Wait for the result. It reports box coordinates, computed styles, client and scroll sizes, then hits at the centre, left, right, top and bottom. True means the element or its child received that point. Null means no usable box, unavailable hit test or a point outside the window. Inspect corner samples and ancestor layers for clipping and fading. Verify actual pixels. False needs investigation. Confirm by interaction. The font list cannot identify the actual glyph font. Check that separately.

## PL

Oceń typografię, hierarchię, wyrównanie, odstępy, kolor i kontrast. Użyj języka zadania. Przeczytaj najpierw procedurę oceny, potem podane listy kontrolne. Przed próbami ustal profil i zakres.

Zastosuj UX-08 do całego widoku, także nawigacji. Zasłoń nadtytuły, powtórzone instrukcje i ozdobniki. Jeśli nie znika nic potrzebnego, zgłoś zbędny element. Porównaj powtarzalne krawędzie i odstępy na sąsiednich ekranach.

[Procedura oceny](../../docs/pl/audit.md) · [Uzasadnienie](../../docs/pl/why.md) · [Instrukcja](../../docs/pl/guide.md) · [Zasady](../../docs/pl/principles.md) · [Podstawy](../../docs/pl/foundations.md) · [Komponenty](../../docs/pl/components.md) · [Wzorce](../../docs/pl/patterns.md) · [Dostępność](../../docs/pl/accessibility.md) · [Platformy](../../docs/pl/platforms.md)

Zacznij od widoku w skali szarości, zanim poznasz zamierzoną kolejność. Zapisz rozmiar, grubość, kontrast i położenie. Przywróć kolor. Sprawdź TYPE, VIS, SYS-02 oraz A-1.4.1, A-1.4.3 i A-1.4.11. Oddziel przewidywania eksperta od obserwacji ludzi.

Najpierw obejrzyj cały widok. Porównaj powiązane elementy w tym samym stanie. Do każdej widocznej anomalii dołącz pomiary i zamierzoną relację. Odróżnij wybór skali od kolizji. Sprawdź TYPE i VIS. Tylko ocena. Podaj identyfikatory zasad, kroki, dowody i liczby według statusu. Próba obejmuje tylko sprawdzone przypadki.

Porównaj cały widok i szczegół w rzeczywistym rozmiarze. Mierz tekst po wczytaniu krojów. Przy obrazach lub przezroczystości sprawdź wynikowy kolor tła. Brak pliku źródłowego może zablokować SYS-02, gdy VIS-02 nadal da się zmierzyć.

Do pomiaru strony możesz użyć [funkcji pomocniczej](../../tools/measure.js). Wywołaj ją dla jednego wyświetlonego elementu na lokalnej stronie w osobnej sesji. Zaczekaj na wynik. Otrzymasz położenie, style, rozmiary obszaru widocznego i przewijanego oraz trafienia w środku, po lewej, prawej, u góry i u dołu. Wartość true oznacza trafienie w element lub jego część, null brak obszaru, brak pomiaru lub punkt poza oknem, a false wymaga wyjaśnienia. Sprawdź narożniki i warstwy nadrzędne pod kątem przycięcia i przezroczystości. Zbadaj rzeczywiste piksele. Potwierdź wynik kliknięciem. Lista krojów nie wskazuje, który wyświetlił dany znak. Sprawdź to osobno.
