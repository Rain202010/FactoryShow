const C = {
  navy: "#0B3A82",
  blue: "#0E6FF2",
  cyan: "#40A7E5",
  pale: "#EAF3FF",
  ice: "#F5F9FF",
  ink: "#16345F",
  muted: "#61789A",
  line: "#C9DCF5",
  green: "#249B63",
  amber: "#E89B2C",
  red: "#D63F3F",
  redPale: "#FFF0F0",
  white: "#FFFFFF",
};

const FONT = "PingFang SC";

export function addBase(presentation, ctx, title, kicker = "") {
  const slide = presentation.slides.add();
  ctx.addShape(slide, { left: 0, top: 0, width: ctx.W, height: ctx.H, fill: C.ice });
  ctx.addShape(slide, { left: 0, top: 0, width: ctx.W, height: 72, fill: C.navy });
  ctx.addShape(slide, { left: 0, top: 72, width: ctx.W, height: 5, fill: C.blue });
  ctx.addText(slide, {
    text: title,
    left: 46,
    top: 18,
    width: 900,
    height: 42,
    fontSize: 28,
    bold: true,
    color: C.white,
    typeface: FONT,
    valign: "middle",
  });
  if (kicker) {
    ctx.addText(slide, {
      text: kicker,
      left: 970,
      top: 24,
      width: 260,
      height: 28,
      fontSize: 14,
      color: "#D7E8FF",
      typeface: FONT,
      align: "right",
    });
  }
  ctx.addText(slide, {
    text: `反应釜监控系统软件建设方案  ·  ${String(ctx.slideNumber).padStart(2, "0")}`,
    left: 46,
    top: 687,
    width: 1188,
    height: 20,
    fontSize: 11,
    color: C.muted,
    typeface: FONT,
    align: "right",
  });
  return slide;
}

export function addSectionLabel(slide, ctx, text, left = 48, top = 96, color = C.blue, width = 480) {
  ctx.addShape(slide, { left, top: top + 2, width: 7, height: 28, fill: color });
  ctx.addText(slide, {
    text,
    left: left + 18,
    top,
    width,
    height: 32,
    fontSize: 21,
    bold: true,
    color: C.ink,
    typeface: FONT,
  });
}

export function addPanel(slide, ctx, { left, top, width, height, fill = C.white, line = C.line }) {
  return ctx.addShape(slide, {
    left,
    top,
    width,
    height,
    fill,
    line: ctx.line(line, 1),
  });
}

export function addBulletList(slide, ctx, items, opts = {}) {
  const {
    left = 70,
    top = 150,
    width = 520,
    fontSize = 21,
    lineHeight = 44,
    color = C.ink,
    bulletColor = C.blue,
  } = opts;
  items.forEach((item, index) => {
    const y = top + index * lineHeight;
    ctx.addShape(slide, {
      geometry: "ellipse",
      left,
      top: y + 9,
      width: 9,
      height: 9,
      fill: bulletColor,
    });
    ctx.addText(slide, {
      text: item,
      left: left + 22,
      top: y,
      width: width - 22,
      height: lineHeight - 2,
      fontSize,
      color,
      typeface: FONT,
      valign: "middle",
    });
  });
}

export function addNumberList(slide, ctx, items, opts = {}) {
  const {
    left = 62,
    top = 142,
    width = 550,
    lineHeight = 56,
    fontSize = 20,
    accent = C.blue,
  } = opts;
  items.forEach((item, index) => {
    const y = top + index * lineHeight;
    ctx.addShape(slide, {
      geometry: "ellipse",
      left,
      top: y + 4,
      width: 34,
      height: 34,
      fill: accent,
    });
    ctx.addText(slide, {
      text: String(index + 1),
      left,
      top: y + 4,
      width: 34,
      height: 34,
      fontSize: 16,
      bold: true,
      color: C.white,
      typeface: FONT,
      align: "center",
      valign: "middle",
    });
    ctx.addText(slide, {
      text: item,
      left: left + 48,
      top: y,
      width: width - 48,
      height: lineHeight - 4,
      fontSize,
      color: C.ink,
      typeface: FONT,
      valign: "middle",
    });
  });
}

export function addMetric(slide, ctx, { value, label, left, top, width = 180, color = C.blue }) {
  addPanel(slide, ctx, { left, top, width, height: 105 });
  ctx.addText(slide, {
    text: value,
    left,
    top: top + 15,
    width,
    height: 48,
    fontSize: 34,
    bold: true,
    color,
    typeface: FONT,
    align: "center",
  });
  ctx.addText(slide, {
    text: label,
    left: left + 8,
    top: top + 66,
    width: width - 16,
    height: 25,
    fontSize: 15,
    color: C.muted,
    typeface: FONT,
    align: "center",
  });
}

export function addCard(slide, ctx, { title, body, left, top, width, height, accent = C.blue, size = 18 }) {
  addPanel(slide, ctx, { left, top, width, height });
  ctx.addShape(slide, { left, top, width: 8, height, fill: accent });
  ctx.addText(slide, {
    text: title,
    left: left + 24,
    top: top + 18,
    width: width - 40,
    height: 30,
    fontSize: 20,
    bold: true,
    color: accent,
    typeface: FONT,
  });
  ctx.addText(slide, {
    text: body,
    left: left + 24,
    top: top + 58,
    width: width - 42,
    height: height - 72,
    fontSize: size,
    color: C.ink,
    typeface: FONT,
  });
}

export async function addScreenshot(slide, ctx, imagePath, opts = {}) {
  const {
    left = 520,
    top = 118,
    width = 710,
    height = 515,
    fit = "contain",
  } = opts;
  ctx.addShape(slide, {
    left: left - 8,
    top: top - 8,
    width: width + 16,
    height: height + 16,
    fill: C.white,
    line: ctx.line(C.line, 1),
  });
  await ctx.addImage(slide, { path: imagePath, left, top, width, height, fit });
}

export function addTable(slide, ctx, headers, rows, opts = {}) {
  const {
    left = 55,
    top = 145,
    widths = [150, 300, 300],
    rowHeight = 42,
    fontSize = 17,
    headerFill = C.navy,
  } = opts;
  let x = left;
  headers.forEach((header, i) => {
    ctx.addShape(slide, { left: x, top, width: widths[i], height: rowHeight, fill: headerFill });
    ctx.addText(slide, {
      text: header,
      left: x + 8,
      top,
      width: widths[i] - 16,
      height: rowHeight,
      fontSize,
      bold: true,
      color: C.white,
      typeface: FONT,
      align: "center",
      valign: "middle",
    });
    x += widths[i];
  });
  rows.forEach((row, r) => {
    x = left;
    row.forEach((cell, i) => {
      const y = top + rowHeight * (r + 1);
      ctx.addShape(slide, {
        left: x,
        top: y,
        width: widths[i],
        height: rowHeight,
        fill: r % 2 === 0 ? C.white : C.pale,
        line: ctx.line(C.line, 1),
      });
      ctx.addText(slide, {
        text: String(cell),
        left: x + 9,
        top: y,
        width: widths[i] - 18,
        height: rowHeight,
        fontSize,
        color: C.ink,
        typeface: FONT,
        align: i === 0 ? "center" : "left",
        valign: "middle",
      });
      x += widths[i];
    });
  });
}

export { C, FONT };
