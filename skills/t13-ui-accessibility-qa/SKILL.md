---
name: t13-ui-accessibility-qa
description: "Evaluate web (WCAG 2.2 A/AA) and native accessibility through complete tasks. Oceń dostępność stron (WCAG 2.2 A/AA) i aplikacji natywnych w pełnych zadaniach."
---

# T13 UI Standard

## EN

Evaluate web (WCAG 2.2 A/AA) and native accessibility through complete tasks. Use the task language. Read the procedure in the task language. Open only chapters needed for the checks below. Confirm the local profile and scope before testing.

For relevant AP-09, AP-13, AP-15 and AP-18 to AP-20 cases verify non-colour cues, speech, contrast and motion controls. A creative rationale cannot waive the applicable accessibility criteria.

[Review procedure](../../docs/en/audit.md) · [Foundations](../../docs/en/foundations.md) · [Components](../../docs/en/components.md) · [Accessibility](../../docs/en/accessibility.md) · [Platforms](../../docs/en/platforms.md) · [Anti-patterns](../../docs/en/antipatterns.md)

Include TYPE-02, VIS-04 and LAY-05. For a native surface follow NAT and adapt the A- rows. Check handoffs in mixed flows.

Map criteria to pages and states. For a full review, follow the process with keys and a real screen reader. Record what you hear. For a focused review, use the method required by each row. A contrast measurement needs no reader. A speech claim does. Check exceptions individually. Distinguish a scan from observed behaviour. Leave unsupported methods blocked. Review only. Give rule IDs, steps, evidence and counts by status. A sample covers only those cases.

For speech evidence, log the reader, browser, language, keys and actual announcement. Verify repeated updates and focus after errors. Reading the accessibility tree alone cannot establish what was spoken.

For a web measurement, evaluate the [optional function](../../tools/measure.js) with one rendered element in an isolated local page. Wait for the result. It reports box coordinates, computed styles, client and scroll sizes, then hits at the centre, left, right, top and bottom. True means the element or its child received that point. Null means no usable box, unavailable hit test or a point outside the window. Inspect corner samples and ancestor layers for clipping and fading. Verify actual pixels. False needs investigation. Confirm by interaction. The font list cannot identify the actual glyph font. Check that separately.

## PL

Oceń dostępność stron (WCAG 2.2 A/AA) i aplikacji natywnych w pełnych zadaniach. Użyj języka zadania. Przeczytaj procedurę w języku zadania. Otwórz tylko rozdziały potrzebne do wskazanych prób. Przed próbami ustal profil i zakres.

W odpowiednich próbach AP-09, AP-13, AP-15 i AP-18 do AP-20 sprawdź oznaczenia poza kolorem, odczyt, kontrast i sterowanie ruchem. Uzasadnienie artystyczne nie zwalnia z wymagań dostępności.

[Procedura oceny](../../docs/pl/audit.md) · [Podstawy](../../docs/pl/foundations.md) · [Komponenty](../../docs/pl/components.md) · [Dostępność](../../docs/pl/accessibility.md) · [Platformy](../../docs/pl/platforms.md) · [Antywzorce](../../docs/pl/antipatterns.md)

Uwzględnij TYPE-02, VIS-04 i LAY-05. W widokach natywnych zastosuj NAT i dostosuj wiersze A-. W zadaniach mieszanych sprawdź przejścia.

Przypisz kryteria do stron i stanów. W pełnej ocenie przejdź proces klawiaturą i z prawdziwym czytnikiem ekranu. Zapisz, co słyszysz. W wąskiej ocenie dobierz metodę do wiersza. Pomiar kontrastu nie wymaga czytnika. Ocena odczytu głosowego go wymaga. Sprawdź wyjątki pojedynczo. Odróżnij skan od obserwacji. Brak wymaganej metody oznacz jako blokadę. Tylko ocena. Podaj identyfikatory zasad, kroki, dowody i liczby według statusu. Próba obejmuje tylko sprawdzone przypadki.

Jako dowód odczytu zapisz czytnik, przeglądarkę, język, klawisze i usłyszany komunikat. Sprawdź powtarzane zmiany i fokus po błędach. Samo drzewo dostępności nie potwierdzi, co zostało wypowiedziane.

Do pomiaru strony możesz użyć [funkcji pomocniczej](../../tools/measure.js). Wywołaj ją dla jednego wyświetlonego elementu na lokalnej stronie w osobnej sesji. Zaczekaj na wynik. Otrzymasz położenie, style, rozmiary obszaru widocznego i przewijanego oraz trafienia w środku, po lewej, prawej, u góry i u dołu. Wartość true oznacza trafienie w element lub jego część, null brak obszaru, brak pomiaru lub punkt poza oknem, a false wymaga wyjaśnienia. Sprawdź narożniki i warstwy nadrzędne pod kątem przycięcia i przezroczystości. Zbadaj rzeczywiste piksele. Potwierdź wynik kliknięciem. Lista krojów nie wskazuje, który wyświetlił dany znak. Sprawdź to osobno.
