---
name: t13-ui-accessibility-qa
description: "Evaluate web accessibility through complete tasks. Oceń dostępność stron w pełnych zadaniach."
---

# T13 UI Standard

## EN

Evaluate web accessibility through complete tasks. Use the task language. Read the review procedure first, then the linked checklists. Confirm the local profile and scope before testing.

[Review procedure](../../docs/en/audit.md) · [Accessibility](../../docs/en/accessibility.md) · [Components](../../docs/en/components.md)

Map criteria to pages and states. For a full review, follow the process with keys and a real screen reader. Record what you hear. For a focused review, use the method required by each row. A contrast measurement needs no reader. A speech claim does. Check exceptions individually. Distinguish a scan from observed behaviour. Leave unsupported methods blocked. Review only. Give rule IDs, steps, evidence and counts by status. A sample covers only those cases.

For speech evidence, log the reader, browser, language, keys and actual announcement. Verify repeated updates and focus after errors. Reading the accessibility tree alone cannot establish what was spoken.

For a web measurement, evaluate the [optional function](../../tools/measure.js) with one rendered element in an isolated local page. Wait for the result. It reports box coordinates, computed styles, client and scroll sizes, then hits at the centre, left, right, top and bottom. True means the element or its child received that point. Null means outside the window. False needs investigation. Confirm by interaction. The font list cannot identify the actual glyph font. Check that separately.

## PL

Oceń dostępność stron w pełnych zadaniach. Użyj języka zadania. Przeczytaj najpierw procedurę oceny, potem podane listy kontrolne. Przed próbami ustal profil i zakres.

[Procedura oceny](../../docs/pl/audit.md) · [Dostępność](../../docs/pl/accessibility.md) · [Komponenty](../../docs/pl/components.md)

Przypisz kryteria do stron i stanów. W pełnej ocenie przejdź proces klawiaturą i z prawdziwym czytnikiem ekranu. Zapisz, co słyszysz. W wąskiej ocenie dobierz metodę do wiersza. Pomiar kontrastu nie wymaga czytnika. Ocena odczytu głosowego go wymaga. Sprawdź wyjątki pojedynczo. Odróżnij skan od obserwacji. Brak wymaganej metody oznacz jako blokadę. Tylko ocena. Podaj identyfikatory zasad, kroki, dowody i liczby według statusu. Próba obejmuje tylko sprawdzone przypadki.

Jako dowód odczytu zapisz czytnik, przeglądarkę, język, klawisze i usłyszany komunikat. Sprawdź powtarzane zmiany i fokus po błędach. Samo drzewo dostępności nie potwierdzi, co zostało wypowiedziane.

Do pomiaru strony możesz użyć [funkcji pomocniczej](../../tools/measure.js). Wywołaj ją dla jednego wyświetlonego elementu na lokalnej stronie w osobnej sesji. Zaczekaj na wynik. Otrzymasz położenie, style, rozmiary obszaru widocznego i przewijanego oraz trafienia w środku, po lewej, prawej, u góry i u dołu. Wartość true oznacza trafienie w element lub jego część, null punkt poza oknem, a false wymaga wyjaśnienia. Potwierdź wynik kliknięciem. Lista krojów nie wskazuje, który wyświetlił dany znak. Sprawdź to osobno.
