# Why these checks matter

Start with the cost of a mistake. If someone cannot tell whether a payment went through, a second click may charge them twice. A clear pending state helps them decide to wait. Reopening the record checks whether the promise was true. That is why UX-01 asks for both a timeline and a saved value.

## Ten questions for a task

The [ten usability heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/) inform UX-01 through UX-10 in order. These are expert questions. Only a study can tell us how often people run into the problem.

- **UX-01 · What is happening?** Progress helps people decide whether to wait or retry.
- **UX-02 · What will this do?** Familiar words let people predict the result before committing.
- **UX-03 · Can I get out?** A clear exit makes one wrong turn less costly.
- **UX-04 · Does it work the same way here?** Repeated behaviour lets a person reuse a skill.
- **UX-05 · Can I avoid a mistake?** Show consequences when the person can still change their mind.
- **UX-06 · What have I chosen?** Keeping choices in view reduces what someone has to remember.
- **UX-07 · Can I do it faster next time?** Reuse saves repeated work. Keep the first route easy to find.
- **UX-08 · What needs attention now?** Postponing rare decisions gives the main action room. Keep risk visible.
- **UX-09 · How do I put it right?** Naming the cause and keeping the draft makes correction possible.
- **UX-10 · Where can I get help?** An answer beside a hard choice avoids a detour.

## What counts as evidence?

The [usability framework](https://www.iso.org/standard/63500.html) separates reaching a goal, the resources it takes and the person's experience in context. USE measures these separately. A short attempt could be a fast failure. Completion alone cannot tell you whether it felt easy.

For [web accessibility](https://www.w3.org/TR/WCAG22/), compare exact conditions. For example, regular 18 CSS px text at 3.4:1 fails A-1.4.3. Regular 24 CSS px text at the same ratio meets the large text threshold. Check both against the actual background. More space cannot repair missing contrast.

## Why measure design choices?

- **Type and colour.** Meaning must survive fallback fonts, glare and zoom. Measure rendered text and contrast. A family name alone says little about letter shapes.
- **Spacing and alignment.** A shorter gap suggests a relationship. Compare the gap inside a group with the one between groups. Check which label a reader actually associates with the field.
- **Grids and touch.** A panel can be narrow on a wide screen. Test the panel itself. A small icon can still have a generous touch area. Tap its edges.
- **Corners and layers.** A shared curve helps a frame read as one shape. Separate controls have their own shape. The important failure is a lost boundary or a clipped focus mark.
- **Components and flows.** A button can look right while retrying twice. Follow the effect through failure, retry and return.
- **Language and shared roles.** The same words should lead to the same action. Named roles help changes reach every intended screen. Compare the views after a change.

Treat starting values as proposals. Record the alternative, reason and evidence whenever the product needs different values. Check platform guidance in the platform chapter. The chosen values are not a guarantee of success.
