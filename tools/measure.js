/* Evaluate this expression in a local test page. Pass one element at a time.
   The returned values describe one state. No text or field values are read. */
(async element => {
  if (!element || !element.isConnected) throw new Error("element");
  const doc = element.ownerDocument;
  await doc.fonts.ready;
  if (!element.isConnected) throw new Error("element");
  const win = doc.defaultView;
  const style = win.getComputedStyle(element);
  const box = element.getBoundingClientRect();
  const properties = [
    "font-family", "font-size", "font-weight", "line-height", "letter-spacing",
    "color", "background-color", "padding", "margin", "row-gap", "column-gap",
    "border-radius", "border-width", "outline", "outline-offset", "box-shadow",
    "overflow-x", "overflow-y", "white-space", "pointer-events", "visibility"
  ];
  const sample = (u, v) => {
    const x = box.left + box.width * u;
    const y = box.top + box.height * v;
    if (x < 0 || y < 0 || x >= win.innerWidth || y >= win.innerHeight) return null;
    const hit = doc.elementFromPoint(x, y);
    return hit !== null && element.contains(hit);
  };
  return {
    viewport: [win.innerWidth, win.innerHeight],
    box: [box.x, box.y, box.width, box.height],
    client: [element.clientWidth, element.clientHeight],
    scroll: [element.scrollWidth, element.scrollHeight],
    css: Object.fromEntries(properties.map(key => [key, style.getPropertyValue(key)])),
    hits: [[.5, .5], [.05, .5], [.95, .5], [.5, .05], [.5, .95]].map(([x, y]) => sample(x, y))
  };
})
