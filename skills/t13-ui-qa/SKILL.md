---
name: t13-ui-qa
description: "Review selected UI checks, run a full review or combine reports. Sprawdź wybrane zasady, oceń cały interfejs lub połącz raporty."
---

# T13 UI Standard

## EN

Review selected UI checks, run a full review or combine reports. Use the task language. Read the review procedure first, then the linked checklists. Confirm the local profile and scope before testing.

[Review procedure](../../docs/en/audit.md) · [Principles](../../docs/en/principles.md) · [Foundations](../../docs/en/foundations.md) · [Components](../../docs/en/components.md) · [Patterns](../../docs/en/patterns.md) · [Accessibility](../../docs/en/accessibility.md)

Check only the requested rules. For a full review, map every rule to the inventory and account for exclusions. Verify denominators independently against routes and scenario lists. Reopen disputed cases. Separate measured facts, expert judgement and user research. Report counts, evidence gaps and a verdict limited to the agreed scope. Review only. Give rule IDs, steps, evidence and counts by status. A sample covers only those cases.

Ask what the user must achieve before looking at components. For each unresolved result, name the affected task, the severity, the smallest next action and the exact retest. Never average away a failed requirement.

For a web measurement, evaluate the [optional function](../../tools/measure.js) with one rendered element in an isolated local page. Wait for the result. It reports box coordinates, computed styles, client and scroll sizes, then hits at the centre, left, right, top and bottom. True means the element or its child received that point. Null means outside the window. False needs investigation. Confirm by interaction. The font list cannot identify the actual glyph font. Check that separately.

## PL

Sprawdź wybrane zasady, oceń cały interfejs lub połącz raporty. Użyj języka zadania. Przeczytaj najpierw procedurę oceny, potem podane listy kontrolne. Przed próbami ustal profil i zakres.

[Procedura oceny](../../docs/pl/audit.md) · [Zasady](../../docs/pl/principles.md) · [Podstawy](../../docs/pl/foundations.md) · [Komponenty](../../docs/pl/components.md) · [Wzorce](../../docs/pl/patterns.md) · [Dostępność](../../docs/pl/accessibility.md)

Sprawdź tylko wskazane zasady. Przy pełnej ocenie powiąż każdą zasadę ze spisem i uzasadnij wyłączenia. Sprawdź liczby na podstawie tras i scenariuszy. Wróć do spornych prób. Oddziel pomiary, ocenę ekspercką i badania z ludźmi. Podaj liczby, braki dowodów i werdykt tylko dla ustalonego zakresu. Tylko ocena. Podaj identyfikatory zasad, kroki, dowody i liczby według statusu. Próba obejmuje tylko sprawdzone przypadki.

Ustal cel użytkownika przed oceną komponentów. Dla każdej nierozstrzygniętej próby wskaż zadanie, wagę problemu, najmniejszy kolejny krok i sposób ponownego sprawdzenia. Średnia nie unieważnia niespełnionego wymogu.

Do pomiaru strony możesz użyć [funkcji pomocniczej](../../tools/measure.js). Wywołaj ją dla jednego wyświetlonego elementu na lokalnej stronie w osobnej sesji. Zaczekaj na wynik. Otrzymasz położenie, style, rozmiary obszaru widocznego i przewijanego oraz trafienia w środku, po lewej, prawej, u góry i u dołu. Wartość true oznacza trafienie w element lub jego część, null punkt poza oknem, a false wymaga wyjaśnienia. Potwierdź wynik kliknięciem. Lista krojów nie wskazuje, który wyświetlił dany znak. Sprawdź to osobno.
