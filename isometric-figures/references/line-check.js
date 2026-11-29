// Floating-line check for a hand-built isometric SVG. Paste into the page console or run through a browser driver.
// A line is floating when NEITHER end lands on a polygon edge, a dot, or another line's end (within 1 px).
// Closed paths (ending in Z) and lines marked data-free are skipped. Returns the floating lines' ids or classes.
(() => {
  const svg = document.querySelector("svg"), T = 1;
  const at = (el, x, y) => { const m = el.getScreenCTM(), p = new DOMPoint(x, y).matrixTransform(m); return [p.x, p.y]; };
  const edges = [], dots = [], ends = [];
  for (const g of svg.querySelectorAll("polygon")) {
    const v = [...g.points].map((q) => at(g, q.x, q.y));
    v.forEach((a, i) => edges.push([a, v[(i + 1) % v.length]]));
  }
  for (const c of svg.querySelectorAll("circle")) dots.push([at(c, +c.getAttribute("cx"), +c.getAttribute("cy")), +c.getAttribute("r") || 1]);
  const lines = [...svg.querySelectorAll("path,polyline")].filter((p) => !/z\s*$/i.test(p.getAttribute("d") || "") && !p.hasAttribute("data-free") && p.getTotalLength?.() > 0);
  const endsOf = (p) => { const L = p.getTotalLength(), a = p.getPointAtLength(0), b = p.getPointAtLength(L); return [at(p, a.x, a.y), at(p, b.x, b.y)]; };
  lines.forEach((p) => ends.push([p, endsOf(p)]));
  const dSeg = ([x, y], [[ax, ay], [bx, by]]) => {
    const dx = bx - ax, dy = by - ay, t = Math.max(0, Math.min(1, ((x - ax) * dx + (y - ay) * dy) / (dx * dx + dy * dy || 1)));
    return Math.hypot(x - ax - t * dx, y - ay - t * dy);
  };
  const lands = (pt, self) =>
    edges.some((e) => dSeg(pt, e) <= T) ||
    dots.some(([c, r]) => Math.hypot(pt[0] - c[0], pt[1] - c[1]) <= r + T) ||
    ends.some(([p, e]) => p !== self && e.some((q) => Math.hypot(pt[0] - q[0], pt[1] - q[1]) <= T));
  return ends.filter(([p, e]) => !e.some((pt) => lands(pt, p))).map(([p]) => p.id || p.getAttribute("class") || "path");
})()
