/**
 * pptx_builder.js
 * ---------------
 * Reads summaries from a JSON file and writes a PowerPoint deck.
 *
 * Usage (called by pptx_exporter.py):
 *   node pptx_builder.js <summaries.json> <output.pptx>
 */

"use strict";

const fs      = require("fs");
const path    = require("path");
const pptxgen = require("pptxgenjs");

// ── Colour palette (Ocean Gradient / dark executive) ────────────────────────
const C = {
  bg_dark:    "021526",   // near-black navy  – title / section slides
  bg_light:   "F0F4F8",   // off-white        – content slides
  accent:     "0D9488",   // teal
  accent2:    "14B8A6",   // lighter teal
  white:      "FFFFFF",
  text_dark:  "1E293B",   // slate-900
  text_mid:   "475569",   // slate-600
  text_muted: "94A3B8",   // slate-400
};

// ── Typography ───────────────────────────────────────────────────────────────
const F = {
  heading: "Calibri",
  body:    "Calibri",
};

// ── Helpers ──────────────────────────────────────────────────────────────────

function makeShadow() {
  return { type: "outer", blur: 8, offset: 3, angle: 135, color: "000000", opacity: 0.12 };
}

function addTitleBar(slide, text) {
  slide.addShape("rect", {
    x: 0, y: 0, w: 10, h: 0.85,
    fill: { color: C.accent },
  });
  slide.addText(text, {
    x: 0.4, y: 0, w: 9.2, h: 0.85,
    fontFace: F.heading, fontSize: 20, bold: true,
    color: C.white, valign: "middle", margin: 0,
  });
}

function addPageNumber(slide, num, total) {
  slide.addText(`${num} / ${total}`, {
    x: 8.5, y: 5.25, w: 1.2, h: 0.3,
    fontFace: F.body, fontSize: 9,
    color: C.text_muted, align: "right",
  });
}

// ── Slide builders ───────────────────────────────────────────────────────────

function buildCoverSlide(pres, totalReports) {
  const slide = pres.addSlide();
  slide.background = { color: C.bg_dark };

  // Large accent rectangle – left side
  slide.addShape("rect", {
    x: 0, y: 0, w: 0.22, h: 5.625,
    fill: { color: C.accent },
  });

  // Title
  slide.addText("Report\nSummaries", {
    x: 0.55, y: 1.4, w: 5.5, h: 2.2,
    fontFace: F.heading, fontSize: 52, bold: true,
    color: C.white, valign: "middle",
    lineSpacingMultiple: 1.1,
  });

  // Sub-line
  slide.addText(`${totalReports} report${totalReports !== 1 ? "s" : ""} summarised by briefr`, {
    x: 0.55, y: 3.55, w: 7, h: 0.5,
    fontFace: F.body, fontSize: 14,
    color: C.accent2, valign: "middle",
  });

  // Decorative teal box (right)
  slide.addShape("rect", {
    x: 7.2, y: 1.0, w: 2.6, h: 3.6,
    fill: { color: C.accent, transparency: 82 },
    shadow: makeShadow(),
  });

  // Footer
  slide.addText("briefr  ·  AI-Powered Report Intelligence", {
    x: 0.55, y: 5.1, w: 9, h: 0.35,
    fontFace: F.body, fontSize: 10,
    color: C.text_muted,
  });
}

function buildIndexSlide(pres, summaries) {
  const slide = pres.addSlide();
  slide.background = { color: C.bg_light };
  addTitleBar(slide, "Contents");

  const items = summaries.map((s, i) => ({
    text: `${i + 1}.  ${s.title}`,
    options: { bullet: false, breakLine: true, fontSize: 13, color: C.text_dark },
  }));
  // Remove breakLine from last item
  if (items.length) items[items.length - 1].options.breakLine = false;

  slide.addText(items, {
    x: 0.5, y: 1.1, w: 9, h: 4.2,
    fontFace: F.body, valign: "top",
    lineSpacingMultiple: 1.4,
  });

  addPageNumber(slide, 1, summaries.length + 2);
}

function buildSummarySlide(pres, summary, slideNum, totalSlides) {
  const slide = pres.addSlide();
  slide.background = { color: C.bg_light };

  // Dark left panel
  slide.addShape("rect", {
    x: 0, y: 0, w: 3.3, h: 5.625,
    fill: { color: C.bg_dark },
    shadow: makeShadow(),
  });

  // Accent strip
  slide.addShape("rect", {
    x: 3.3, y: 0, w: 0.06, h: 5.625,
    fill: { color: C.accent },
  });

  // ── Left panel content ────────────────────────────────────────────────────
  slide.addText("REPORT", {
    x: 0.22, y: 0.35, w: 2.8, h: 0.3,
    fontFace: F.body, fontSize: 8, bold: true,
    color: C.accent2, charSpacing: 3,
  });

  slide.addText(summary.title, {
    x: 0.22, y: 0.62, w: 2.8, h: 1.5,
    fontFace: F.heading, fontSize: 16, bold: true,
    color: C.white, valign: "top",
    lineSpacingMultiple: 1.2,
  });

  slide.addText(summary.filename, {
    x: 0.22, y: 2.25, w: 2.8, h: 0.35,
    fontFace: F.body, fontSize: 9, italic: true,
    color: C.text_muted, valign: "middle",
  });

  // Word count badge
  const wc = summary.word_count ? `~${summary.word_count.toLocaleString()} words` : "";
  if (wc) {
    slide.addShape("rect", {
      x: 0.22, y: 2.72, w: 1.4, h: 0.32,
      fill: { color: C.accent, transparency: 30 },
    });
    slide.addText(wc, {
      x: 0.22, y: 2.72, w: 1.4, h: 0.32,
      fontFace: F.body, fontSize: 9,
      color: C.white, align: "center", valign: "middle", margin: 0,
    });
  }

  // Conclusion label + text (bottom of left panel)
  slide.addText("CONCLUSION", {
    x: 0.22, y: 4.0, w: 2.8, h: 0.25,
    fontFace: F.body, fontSize: 8, bold: true,
    color: C.accent2, charSpacing: 2,
  });
  slide.addText(summary.conclusion || "—", {
    x: 0.22, y: 4.28, w: 2.8, h: 1.0,
    fontFace: F.body, fontSize: 10, italic: true,
    color: C.text_muted, valign: "top",
    lineSpacingMultiple: 1.3,
  });

  // ── Right panel: Overview ─────────────────────────────────────────────────
  slide.addText("Overview", {
    x: 3.6, y: 0.2, w: 6.1, h: 0.38,
    fontFace: F.heading, fontSize: 13, bold: true,
    color: C.accent,
  });
  slide.addText(summary.overview || "—", {
    x: 3.6, y: 0.58, w: 6.1, h: 1.1,
    fontFace: F.body, fontSize: 11,
    color: C.text_dark, valign: "top",
    lineSpacingMultiple: 1.35,
  });

  // ── Right panel: Key Points ───────────────────────────────────────────────
  slide.addText("Key Points", {
    x: 3.6, y: 1.82, w: 6.1, h: 0.35,
    fontFace: F.heading, fontSize: 13, bold: true,
    color: C.accent,
  });

  const points = (summary.key_points || []).slice(0, 6);
  if (points.length) {
    const bulletItems = points.map((pt, idx) => ({
      text: pt,
      options: {
        bullet: true,
        breakLine: idx < points.length - 1,
        fontSize: 11,
        color: C.text_dark,
      },
    }));
    slide.addText(bulletItems, {
      x: 3.6, y: 2.2, w: 6.1, h: 3.1,
      fontFace: F.body, valign: "top",
      lineSpacingMultiple: 1.4,
      paraSpaceAfter: 4,
    });
  } else {
    slide.addText("No key points extracted.", {
      x: 3.6, y: 2.2, w: 6.1, h: 0.4,
      fontFace: F.body, fontSize: 11, italic: true,
      color: C.text_muted,
    });
  }

  addPageNumber(slide, slideNum, totalSlides);
}

function buildEndSlide(pres, total) {
  const slide = pres.addSlide();
  slide.background = { color: C.bg_dark };

  slide.addShape("rect", {
    x: 0, y: 0, w: 0.22, h: 5.625,
    fill: { color: C.accent },
  });

  slide.addText("Analysis\nComplete", {
    x: 0.55, y: 1.6, w: 9, h: 2,
    fontFace: F.heading, fontSize: 48, bold: true,
    color: C.white, valign: "middle",
  });
  slide.addText(`${total} report${total !== 1 ? "s" : ""} summarised by briefr`, {
    x: 0.55, y: 3.55, w: 9, h: 0.4,
    fontFace: F.body, fontSize: 14,
    color: C.accent2,
  });
}

// ── Main ─────────────────────────────────────────────────────────────────────

function main() {
  const [,, jsonPath, outputPath] = process.argv;
  if (!jsonPath || !outputPath) {
    console.error("Usage: node pptx_builder.js <summaries.json> <output.pptx>");
    process.exit(1);
  }

  const summaries = JSON.parse(fs.readFileSync(jsonPath, "utf-8"));
  const pres = new pptxgen();
  pres.layout = "LAYOUT_16x9";
  pres.title  = "briefr — Report Summaries";
  pres.author = "briefr";

  const totalContentSlides = summaries.length;
  const totalSlides = totalContentSlides + 2; // index + end

  buildCoverSlide(pres, summaries.length);
  buildIndexSlide(pres, summaries);

  summaries.forEach((s, i) => {
    buildSummarySlide(pres, s, i + 2, totalSlides);
  });

  buildEndSlide(pres, summaries.length);

  pres.writeFile({ fileName: outputPath })
    .then(() => console.log(`✓ PowerPoint written: ${outputPath}`))
    .catch(err => { console.error(err); process.exit(1); });
}

main();
