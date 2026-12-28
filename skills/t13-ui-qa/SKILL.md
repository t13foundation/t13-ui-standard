---
name: t13-ui-qa
description: "Review selected UI checks, run a full review or combine reports. Sprawdź wybrane zasady, oceń cały interfejs lub połącz raporty."
---

# T13 UI Standard

## EN

Review selected UI checks, run a full review or combine reports. Use the task language. Read the review procedure first, then the linked checklists. Confirm the local profile and scope before testing.

Apply UX-08 to the entire surface, including navigation. Hide captions above titles, repeated instructions and decorative marks. If nothing useful disappears, report the redundant item. Compare repeated edges and gaps across neighbouring views.

[Review procedure](../../docs/en/audit.md) · [Rationale](../../docs/en/why.md) · [Field guide](../../docs/en/guide.md) · [Principles](../../docs/en/principles.md) · [Foundations](../../docs/en/foundations.md) · [Components](../../docs/en/components.md) · [Patterns](../../docs/en/patterns.md) · [Accessibility](../../docs/en/accessibility.md) · [Platforms](../../docs/en/platforms.md)

Cover the requested scope across all groups. Use inspection for an expert pass without participants. Only full includes the entire catalogue. Resolve every local requirement before acceptance.

For a focused review, test the listed rules. For a full review, map every rule to the inventory and account for exclusions. Verify denominators independently against routes and scenario lists. Reopen disputed cases. Separate measured facts, expert judgement and user research. Give rule IDs, steps, evidence, gaps and counts by status. Limit the verdict to the cases tested. Leave the product unchanged.

Ask what the user must achieve before looking at components. For each unresolved result, name the affected task, the severity, the smallest next action and the exact retest. Never average away a failed requirement.

For a web measurement, evaluate the [optional function](../../tools/measure.js) with one rendered element in an isolated local page. Wait for the result. It reports box coordinates, computed styles, client and scroll sizes, then hits at the centre, left, right, top and bottom. True means the element or its child received that point. Null means no usable box, unavailable hit test or a point outside the window. Inspect corner samples and ancestor layers for clipping and fading. Verify actual pixels. False needs investigation. Confirm by interaction. The font list cannot identify the actual glyph font. Check that separately.

## PL

Sprawdź wybrane zasady, oceń cały interfejs lub połącz raporty. Użyj języka zadania. Przeczytaj najpierw procedurę oceny, potem podane listy kontrolne. Przed próbami ustal profil i zakres.

Zastosuj UX-08 do całego widoku, także nawigacji. Zasłoń nadtytuły, powtórzone instrukcje i ozdobniki. Jeśli nie znika nic potrzebnego, zgłoś zbędny element. Porównaj powtarzalne krawędzie i odstępy na sąsiednich ekranach.

[Procedura oceny](../../docs/pl/audit.md) · [Uzasadnienie](../../docs/pl/why.md) · [Instrukcja](../../docs/pl/guide.md) · [Zasady](../../docs/pl/principles.md) · [Podstawy](../../docs/pl/foundations.md) · [Komponenty](../../docs/pl/components.md) · [Wzorce](../../docs/pl/patterns.md) · [Dostępność](../../docs/pl/accessibility.md) · [Platformy](../../docs/pl/platforms.md)

Obejmij uzgodniony zakres we wszystkich grupach. Do oceny eksperckiej bez uczestników wybierz inspection. Tylko full obejmuje cały katalog. Przed odbiorem rozlicz też każde wymaganie produktu.

Przy ocenie wybranego obszaru sprawdź wskazane zasady. Przy pełnej ocenie powiąż każdą zasadę ze spisem i uzasadnij wyłączenia. Sprawdź liczby na podstawie tras i scenariuszy. Wróć do spornych prób. Oddziel pomiary, ocenę ekspercką i badania z ludźmi. Podaj identyfikatory zasad, kroki, dowody, braki i liczby według statusu. Ogranicz werdykt do sprawdzonych przypadków. Nie zmieniaj produktu.

Ustal cel użytkownika przed oceną komponentów. Dla każdej nierozstrzygniętej próby wskaż zadanie, wagę problemu, najmniejszy kolejny krok i sposób ponownego sprawdzenia. Średnia nie unieważnia niespełnionego wymogu.

Do pomiaru strony możesz użyć [funkcji pomocniczej](../../tools/measure.js). Wywołaj ją dla jednego wyświetlonego elementu na lokalnej stronie w osobnej sesji. Zaczekaj na wynik. Otrzymasz położenie, style, rozmiary obszaru widocznego i przewijanego oraz trafienia w środku, po lewej, prawej, u góry i u dołu. Wartość true oznacza trafienie w element lub jego część, null brak obszaru, brak pomiaru lub punkt poza oknem, a false wymaga wyjaśnienia. Sprawdź narożniki i warstwy nadrzędne pod kątem przycięcia i przezroczystości. Zbadaj rzeczywiste piksele. Potwierdź wynik kliknięciem. Lista krojów nie wskazuje, który wyświetlił dany znak. Sprawdź to osobno.
