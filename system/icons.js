"use strict";

// Coordinates share a 20-unit field. The short diagonals on containers
// use the same corner cut, while corners on arrows use open line endings.
const iconGeometry = {
  search: { paths: [[[12.7, 12.7], [16.4, 16.4]]], circles: [[8.9, 8.9, 4.7]] },
  file: { paths: [
    [[5, 3.2], [11.4, 3.2], [15.2, 7], [15.2, 16.8], [5, 16.8], [5, 3.2]],
    [[11.4, 3.4], [11.4, 7.3], [15, 7.3]],
    [[7.5, 11], [12.5, 11]], [[7.5, 13.8], [12.5, 13.8]]
  ]},
  folder: { paths: [
    [[3.1, 15.8], [3.1, 5], [8, 5], [10, 7], [15.7, 7], [17, 8.3], [17, 15.8], [3.1, 15.8]],
    [[3.3, 10.1], [16.7, 10.1]]
  ]},
  copy: { paths: [
    [[6, 12.7], [3.6, 12.7], [3.6, 4], [12.7, 4]],
    [[7.2, 7.1], [14.2, 7.1], [16.4, 9.3], [16.4, 16.2], [7.2, 16.2], [7.2, 7.1]]
  ]},
  pin: { paths: [
    [[6.5, 4], [13.5, 4], [12.5, 8.1], [14.3, 10.7], [14.3, 12], [5.7, 12], [5.7, 10.7], [7.5, 8.1], [6.5, 4]],
    [[10, 12.1], [10, 17]]
  ]},
  layouts: { paths: [
    [[3.5, 4.4], [14.4, 4.4], [16.6, 6.6], [16.6, 15.6], [3.5, 15.6], [3.5, 4.4]],
    [[10.5, 4.7], [10.5, 15.4]], [[10.7, 10], [16.3, 10]]
  ]},
  transfer: { paths: [
    [[3.7, 7], [16, 7]], [[12.4, 3.4], [16, 7], [12.4, 10.6]],
    [[16.3, 13], [4, 13]], [[7.6, 9.4], [4, 13], [7.6, 16.6]]
  ]},
  pause: { paths: [[[7, 5.2], [7, 14.8]], [[13, 5.2], [13, 14.8]]] },
  play: { paths: [[[7, 4.9], [15.1, 10], [7, 15.1], [7, 4.9]]] },
  window: { paths: [
    [[3.5, 4.5], [14.4, 4.5], [16.6, 6.7], [16.6, 15.7], [3.5, 15.7], [3.5, 4.5]],
    [[3.8, 8], [16.3, 8]]
  ]},
  clipboard: { paths: [
    [[7, 5.1], [4.6, 5.1], [4.6, 16.4], [15.4, 16.4], [15.4, 5.1], [13, 5.1]],
    [[7, 3.5], [13, 3.5], [13, 6.7], [7, 6.7], [7, 3.5]],
    [[7.3, 10.2], [12.7, 10.2]], [[7.3, 13], [11.2, 13]]
  ]},
  link: { paths: [
    [[8.7, 6], [11, 3.7], [13.9, 3.7], [16.3, 6.1], [16.3, 9], [14, 11.3]],
    [[11.3, 14], [9, 16.3], [6.1, 16.3], [3.7, 13.9], [3.7, 11], [6, 8.7]],
    [[7.7, 12.3], [12.3, 7.7]]
  ]},
  text: { paths: [
    [[4.7, 5.3], [15.3, 5.3]], [[10, 5.6], [10, 14.7]],
    [[7.3, 14.7], [12.7, 14.7]]
  ]},
  code: { paths: [
    [[6.8, 6.4], [3.1, 10], [6.8, 13.6]],
    [[13.2, 6.4], [16.9, 10], [13.2, 13.6]],
    [[11.8, 4.6], [8.2, 15.4]]
  ]},
  check: { paths: [[[4.6, 10], [8.3, 13.6], [15.6, 6.4]]] },
  stack: { paths: [
    [[4.3, 6], [15.7, 6]], [[4.3, 10], [15.7, 10]], [[4.3, 14], [12, 14]]
  ]},
  chevron: { paths: [[[7.9, 5.5], [12.3, 10], [7.9, 14.5]]] }
};

function iconElement(name) {
  const icon = document.createElement("canvas");
  icon.dataset.icon = name;
  return icon;
}

function paintIcons(root = document) {
  for (const canvas of root.querySelectorAll("canvas[data-icon]")) {
    const glyph = iconGeometry[canvas.dataset.icon];
    if (!glyph) continue;
    const rect = canvas.getBoundingClientRect();
    const dpr = Math.max(2, window.devicePixelRatio || 1);
    const size = Math.round((rect.width || 20) * dpr);
    canvas.width = size;
    canvas.height = size;
    canvas.setAttribute("aria-hidden", "true");
    const pen = canvas.getContext("2d");
    pen.scale(size / 20, size / 20);
    pen.strokeStyle = getComputedStyle(canvas).color;
    pen.lineWidth = 1.45;
    pen.lineCap = "round";
    pen.lineJoin = "round";
    for (const [first, ...rest] of glyph.paths ?? []) {
      pen.beginPath();
      pen.moveTo(...first);
      for (const point of rest) pen.lineTo(...point);
      pen.stroke();
    }
    for (const [x, y, radius] of glyph.circles ?? []) {
      pen.beginPath();
      pen.arc(x, y, radius, 0, Math.PI * 2);
      pen.stroke();
    }
  }
}
