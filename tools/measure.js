/* Evaluate on one local element. Coordinates use the owning viewport.
   Samples show pointer recipients, not compliance or legibility. */
(async element => {
  if (!element?.isConnected) throw new Error("element");
  const doc = element.ownerDocument;
  await doc.fonts.ready;
  if (!element.isConnected) throw new Error("element");
  const win = doc.defaultView;
  const style = win.getComputedStyle(element);
  const box = element.getBoundingClientRect();
  const properties = [
    "font-family", "font-size", "font-weight", "line-height", "letter-spacing",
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
  const sample = (u, v) => {
    const x = box.left + box.width * u;
    const y = box.top + box.height * v;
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
    box: rect(box), fragments: element.getClientRects().length,
    client: [element.clientWidth, element.clientHeight],
    scroll: [element.scrollWidth, element.scrollHeight],
    css: Object.fromEntries(properties.map(key => [key, style.getPropertyValue(key)])),
    opacity, layers,
    hits: [[.5, .5], [.05, .5], [.95, .5], [.5, .05], [.5, .95]].map(([x, y]) => sample(x, y)),
    corners: [[.1, .1], [.9, .1], [.9, .9], [.1, .9]].map(([x, y]) => sample(x, y))
  };
})
