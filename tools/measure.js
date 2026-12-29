/* Evaluate on one local element. Coordinates use the owning viewport.
   Samples show pointer recipients, not compliance or legibility.
   Console: select an element, then append ($0) immediately after the final )
   before running the expression. In Playwright use page.evaluate(source, element). */
(async element => {
  if (!element?.isConnected) throw new Error("element");
  const doc = element.ownerDocument;
  await doc.fonts.ready;
  if (!element.isConnected) throw new Error("element");
  const win = doc.defaultView;
  const style = win.getComputedStyle(element);
  const box = element.getBoundingClientRect();
  const fragments = Array.from(element.getClientRects());
  const properties = [
    "position", "box-sizing", "text-overflow", "font-family", "font-size", "font-weight", "line-height", "letter-spacing",
    "font-variant-numeric", "color", "background-color",
    "padding", "margin", "row-gap", "column-gap", "border-radius", "border-width",
    "outline", "outline-offset", "box-shadow", "overflow-x", "overflow-y",
    "white-space", "pointer-events", "visibility", "display", "opacity", "z-index",
    "transform", "clip-path", "filter", "mix-blend-mode"
  ];
  const rect = r => [r.x, r.y, r.width, r.height];
  const layers = [];
  let opacity = 1;
  for (let node = element; node; node = node.assignedSlot || node.parentElement || node.getRootNode().host) {
    const s = win.getComputedStyle(node);
    opacity *= Number(s.opacity);
    layers.push({
      box: rect(node.getBoundingClientRect()), background: s.backgroundColor,
      image: s.backgroundImage !== "none", opacity: s.opacity,
      overflow: [s.overflowX, s.overflowY], clip: s.clipPath,
      filtered: s.filter !== "none", blend: s.mixBlendMode
    });
  }
  const dx = Math.min(.05, 2 / box.width);
  const dy = Math.min(.05, 2 / box.height);
  const sample = (u, v, area = box) => {
    const x = area.left + area.width * u;
    const y = area.top + area.height * v;
    // A wrapped inline box can include gaps between or beside its line fragments.
    if (fragments.length > 1 && !fragments.some(r =>
      x >= r.left && x < r.right && y >= r.top && y < r.bottom)) return null;
    if (!box.width || !box.height || x < 0 || y < 0 || x >= win.innerWidth || y >= win.innerHeight) return null;
    let root = element.getRootNode();
    let target = element;
    while (true) {
      if (!root.elementFromPoint) return null;
      const hit = root.elementFromPoint(x, y);
      if (!hit || !target.contains(hit)) return false;
      if (!root.host) return true;
      target = root.host;
      root = target.getRootNode();
    }
  };
  return {
    viewport: [win.innerWidth, win.innerHeight],
    box: rect(box), fragments: fragments.length,
    fragmentHits: fragments.map(r => ({box: rect(r), centre: sample(.5, .5, r)})),
    client: [element.clientWidth, element.clientHeight],
    scroll: [element.scrollWidth, element.scrollHeight],
    css: Object.fromEntries(properties.map(key => [key, style.getPropertyValue(key)])),
    opacity, layers,
    hits: [[.5, .5], [dx, .5], [1 - dx, .5], [.5, dy], [.5, 1 - dy]].map(([x, y]) => sample(x, y)),
    corners: [[.1, .1], [.9, .1], [.9, .9], [.1, .9]].map(([x, y]) => sample(x, y))
  };
})
