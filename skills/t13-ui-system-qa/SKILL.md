---
name: t13-ui-system-qa
description: "Check token use, component reuse and changes across views. Sprawdź tokeny, użycie komponentów i wpływ zmian na widoki."
---

# T13 UI Standard

## EN

Check token use, component reuse and changes across views. Use the task language. Read the procedure in the task language. Open only chapters needed for the checks below. Confirm the local profile and scope before testing.

For AP-08 to AP-12 and AP-16 to AP-18 trace repeated treatments to the product role. An intentional local variant is valid within its documented scope. A shared token alone cannot prove usability.

[Review procedure](../../docs/en/audit.md) · [Foundations](../../docs/en/foundations.md) · [Components](../../docs/en/components.md) · [Patterns](../../docs/en/patterns.md) · [Anti-patterns](../../docs/en/antipatterns.md)

Record the adopted values and permitted differences before running SYS-01 through SYS-04. Compare output to the local system and report accessibility failures independently.

Trace a value from definition to computed output in every affected host. Compare the same state and size. Distinguish a local copy, a missing role and an approved variant. Run SYS. Never alter shared values during review. Review only. Give rule IDs, steps, evidence and counts by status. A sample covers only those cases.

For a first release, document the absence of an earlier version, preserve a baseline and judge current consistency separately. A missing comparison for an existing release is BLOCKED.

For a web measurement, evaluate the [optional function](../../tools/measure.js) with one rendered element in an isolated local page. Wait for the result. It reports box coordinates, computed styles, client and scroll sizes, then hits at the centre, left, right, top and bottom. True means the element or its child received that point. Null means no usable box, unavailable hit test or a point outside the window. Inspect corner samples and ancestor layers for clipping and fading. Verify actual pixels. False needs investigation. Confirm by interaction. The font list cannot identify the actual glyph font. Check that separately.

## PL

Sprawdź tokeny, użycie komponentów i wpływ zmian na widoki. Użyj języka zadania. Przeczytaj procedurę w języku zadania. Otwórz tylko rozdziały potrzebne do wskazanych prób. Przed próbami ustal profil i zakres.

Dla AP-08 do AP-12 i AP-16 do AP-18 powiąż powtarzalne rozwiązania z rolą w produkcie. Uznaj świadomy wariant lokalny w jego ustalonym zakresie. Sam wspólny token nie dowodzi użyteczności.

[Procedura oceny](../../docs/pl/audit.md) · [Podstawy](../../docs/pl/foundations.md) · [Komponenty](../../docs/pl/components.md) · [Wzorce](../../docs/pl/patterns.md) · [Antywzorce](../../docs/pl/antipatterns.md)

Przed próbami od SYS-01 do SYS-04 zapisz przyjęte wartości i dozwolone różnice. Porównaj wynik z systemem produktu i oddzielnie zgłoś problemy z dostępnością.

Prześledź wartość od definicji do wyniku w każdym widoku objętym zmianą. Porównaj ten sam stan i rozmiar. Odróżnij lokalną kopię, brakującą rolę i zatwierdzony wariant. Wykonaj SYS. Nie zmieniaj wspólnych wartości podczas oceny. Tylko ocena. Podaj identyfikatory zasad, kroki, dowody i liczby według statusu. Próba obejmuje tylko sprawdzone przypadki.

Przy pierwszym wydaniu udokumentuj brak wcześniejszej wersji, zachowaj punkt odniesienia i oceń osobno bieżącą spójność. Brak porównania dla istniejącego wydania oznacza BLOCKED.

Do pomiaru strony możesz użyć [funkcji pomocniczej](../../tools/measure.js). Wywołaj ją dla jednego wyświetlonego elementu na lokalnej stronie w osobnej sesji. Zaczekaj na wynik. Otrzymasz położenie, style, rozmiary obszaru widocznego i przewijanego oraz trafienia w środku, po lewej, prawej, u góry i u dołu. Wartość true oznacza trafienie w element lub jego część, null brak obszaru, brak pomiaru lub punkt poza oknem, a false wymaga wyjaśnienia. Sprawdź narożniki i warstwy nadrzędne pod kątem przycięcia i przezroczystości. Zbadaj rzeczywiste piksele. Potwierdź wynik kliknięciem. Lista krojów nie wskazuje, który wyświetlił dany znak. Sprawdź to osobno.
