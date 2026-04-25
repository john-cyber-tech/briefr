/**
 * pptx_builder.js
 * ---------------
 * Reads report summaries from a JSON file and generates a PowerPoint deck.
 *
 * Called by pptx_exporter.py as a subprocess:
 *   node pptx_builder.js <summaries.json> <output.pptx>
 *
 * Slide structure:
 *   1. Cover slide      — branding and total report count
 *   2. Contents slide   — numbered list of all report titles
 *   3–N. Summary slides — one per report (dark left panel + light right panel)
 *   N+1. End slide      — "Analysis Complete" closing card
 *
 * Dependencies:
 *   pptxgenjs — install with: npm install pptxgenjs
 */

"use strict";

const fs      = require("fs");
const path    = require("path");
const pptxgen = require("pptxgenjs");

// ── Colour palette (Ocean Gradient / dark executive theme) ───────────────────
// All values are hex strings without the leading '#', as required by pptxgenjs.
const C = {
  bg_dark:    "021526",   // near-black navy  — used on cover, end, and left panels
  bg_light:   "F0F4F8",   // off-white        — used on content slides
  accent:     "0D9488",   // teal             — primary accent colour
  accent2:    "14B8A6",   // lighter teal     — secondary accent / subheadings
  white:      "FFFFFF",
  text_dark:  "1E293B",   // slate-900        — body text on light backgrounds
  text_mid:   "475569",   // slate-600        — secondary body text
  text_muted: "94A3B8",   // slate-400        — metadata, page numbers, captions
};

// ── Typography ───────────────────────────────────────────────────────────────
const F = {
  heading: "Calibri",  // slide titles and section labels
  body:    "Calibri",  // body text and bullets
};

// ── Shared helpers ───────────────────────────────────────────────────────────

/**
 * Returns a pptxgenjs shadow configuration for a subtle drop shadow.
 * Used on panels and badges to add depth without being distracting.
 *
 * @returns {Object} pptxgenjs shadow options object.
 */
function makeShadow() {
  return {
    type: "outer",
    blur: 8,
    offset: 3,
    angle: 135,
    color: "000000",
    opacity: 0.12,
  };
}

/**
 * Adds a full-width teal title bar to the top of a slide.
 * Used on the Contents slide and any other light-background slides.
 *
 * @param {Object} slide - pptxgenjs slide instance.
 * @param {string} text  - Title text to display in the bar.
 */
function addTitleBar(slide, text) {
  // Teal background rectangle spanning the full slide width.
  slide.addShape("rect", {
    x: 0, y: 0, w: 10, h: 0.85,
    fill: { color: C.accent },
  });
  // White title text centred vertically within the bar.
  slide.addText(text, {
    x: 0.4, y: 0, w: 9.2, h: 0.85,
    fontFace: F.heading, fontSize: 20, bold: true,
    color: C.white, valign: "middle", margin: 0,
  });
}

/**
 * Adds a muted "current / total" page number to the bottom-right of a slide.
 *
 * @param {Object} slide - pptxgenjs slide instance.
 * @param {number} num   - Current slide number (1-based, excluding cover).
 * @param {number} total - Total number of slides (excluding cover).
 */
function addPageNumber(slide, num, total) {
  slide.addText(`${num} / ${total}`, {
    x: 8.5, y: 5.25, w: 1.2, h: 0.3,
    fontFace: F.body, fontSize: 9,
    color: C.text_muted, align: "right",
  });
}

// ── Slide builders ───────────────────────────────────────────────────────────

/**
 * Builds the cover slide — dark background with large title and report count.
 *
 * Layout:
 *   - Narrow teal strip on the left edge
 *   - Large "Report Summaries" title text (left-aligned)
 *   - Translucent teal decorative box (right side)
 *   - Sub-line showing report count
 *   - Footer with briefr branding
 *
 * @param {Object} pres          - pptxgenjs presentation instance.
 * @param {number} totalReports  - Total number of reports summarised.
 */
function buildCoverSlide(pres, totalReports) {
  const slide = pres.addSlide();
  slide.background = { color: C.bg_dark };

  // Narrow teal accent strip along the left edge — a visual anchor used on
  // all dark slides for brand consistency.
  slide.addShape("rect", {
    x: 0, y: 0, w: 0.22, h: 5.625,
    fill: { color: C.accent },
  });

  // Main title — large and bold to fill the left two-thirds of the slide.
  slide.addText("Report\nSummaries", {
    x: 0.55, y: 1.4, w: 5.5, h: 2.2,
    fontFace: F.heading, fontSize: 52, bold: true,
    color: C.white, valign: "middle",
    lineSpacingMultiple: 1.1,
  });

  // Sub-line showing how many reports were processed.
  slide.addText(
    `${totalReports} report${totalReports !== 1 ? "s" : ""} summarised by briefr`,
    {
      x: 0.55, y: 3.55, w: 7, h: 0.5,
      fontFace: F.body, fontSize: 14,
      color: C.accent2, valign: "middle",
    }
  );

  // Decorative semi-transparent teal box on the right — adds visual balance
  // and offsets the large text block on the left.
  slide.addShape("rect", {
    x: 7.2, y: 1.0, w: 2.6, h: 3.6,
    fill: { color: C.accent, transparency: 82 },
    shadow: makeShadow(),
  });

  // Footer branding line.
  slide.addText("briefr  ·  AI-Powered Report Intelligence", {
    x: 0.55, y: 5.1, w: 9, h: 0.35,
    fontFace: F.body, fontSize: 10,
    color: C.text_muted,
  });
}

/**
 * Builds the contents / index slide listing all report titles.
 *
 * Displays a numbered list of report titles so the audience can see
 * the full scope before the individual summary slides begin.
 *
 * @param {Object}   pres      - pptxgenjs presentation instance.
 * @param {Object[]} summaries - Array of summary objects.
 */
function buildIndexSlide(pres, summaries) {
  const slide = pres.addSlide();
  slide.background = { color: C.bg_light };
  addTitleBar(slide, "Contents");

  // Build a rich-text array so each title sits on its own line with
  // consistent spacing, without using a bullet list.
  const items = summaries.map((s, i) => ({
    text: `${i + 1}.  ${s.title}`,
    options: {
      bullet: false,
      breakLine: true,
      fontSize: 13,
      color: C.text_dark,
    },
  }));

  // Remove the trailing line break from the last item to avoid a blank
  // line at the bottom of the text box.
  if (items.length) {
    items[items.length - 1].options.breakLine = false;
  }

  slide.addText(items, {
    x: 0.5, y: 1.1, w: 9, h: 4.2,
    fontFace: F.body, valign: "top",
    lineSpacingMultiple: 1.4,
  });

  addPageNumber(slide, 1, summaries.length + 2);
}

/**
 * Builds a summary slide for a single report.
 *
 * Layout uses a split-panel design:
 *   Left panel (dark navy, 3.3 in wide):
 *     - "REPORT" label
 *     - Report title
 *     - Source filename
 *     - Word count badge
 *     - Conclusion section
 *   Thin teal separator strip
 *   Right panel (light, remaining width):
 *     - Overview prose
 *     - Key Points bullet list (up to 6 items)
 *
 * @param {Object} pres       - pptxgenjs presentation instance.
 * @param {Object} summary    - Single summary object with title, overview,
 *                              key_points, conclusion, filename, word_count.
 * @param {number} slideNum   - 1-based slide number for the page counter.
 * @param {number} totalSlides - Total slide count for the page counter.
 */
function buildSummarySlide(pres, summary, slideNum, totalSlides) {
  const slide = pres.addSlide();
  slide.background = { color: C.bg_light };

  // ── Left panel ─────────────────────────────────────────────────────────────

  // Dark background panel occupying the left ~33% of the slide.
  slide.addShape("rect", {
    x: 0, y: 0, w: 3.3, h: 5.625,
    fill: { color: C.bg_dark },
    shadow: makeShadow(),
  });

  // Thin teal strip acting as a visual separator between the two panels.
  slide.addShape("rect", {
    x: 3.3, y: 0, w: 0.06, h: 5.625,
    fill: { color: C.accent },
  });

  // "REPORT" eyebrow label in spaced-out capitals.
  slide.addText("REPORT", {
    x: 0.22, y: 0.35, w: 2.8, h: 0.3,
    fontFace: F.body, fontSize: 8, bold: true,
    color: C.accent2, charSpacing: 3,
  });

  // Report title — allows up to ~2 lines before overflowing the allotted box.
  slide.addText(summary.title, {
    x: 0.22, y: 0.62, w: 2.8, h: 1.5,
    fontFace: F.heading, fontSize: 16, bold: true,
    color: C.white, valign: "top",
    lineSpacingMultiple: 1.2,
  });

  // Source filename in italics below the title.
  slide.addText(summary.filename, {
    x: 0.22, y: 2.25, w: 2.8, h: 0.35,
    fontFace: F.body, fontSize: 9, italic: true,
    color: C.text_muted, valign: "middle",
  });

  // Word count badge — only rendered when word_count is available.
  const wc = summary.word_count
    ? `~${summary.word_count.toLocaleString()} words`
    : "";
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

  // Conclusion section at the bottom of the left panel.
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

  // ── Right panel ────────────────────────────────────────────────────────────

  // Overview section — 2-3 sentence executive summary.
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

  // Key Points section — bullet list, capped at 6 items to prevent overflow.
  slide.addText("Key Points", {
    x: 3.6, y: 1.82, w: 6.1, h: 0.35,
    fontFace: F.heading, fontSize: 13, bold: true,
    color: C.accent,
  });

  const points = (summary.key_points || []).slice(0, 6);
  if (points.length) {
    // Build a rich-text array so pptxgenjs renders each point as a proper
    // bullet without adding an unwanted trailing blank line after the last item.
    const bulletItems = points.map((pt, idx) => ({
      text: pt,
      options: {
        bullet: true,
        breakLine: idx < points.length - 1, // no trailing break after last item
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
    // Fallback text when Claude returned no key points.
    slide.addText("No key points extracted.", {
      x: 3.6, y: 2.2, w: 6.1, h: 0.4,
      fontFace: F.body, fontSize: 11, italic: true,
      color: C.text_muted,
    });
  }

  addPageNumber(slide, slideNum, totalSlides);
}

/**
 * Builds the closing end slide — dark background with "Analysis Complete".
 *
 * Mirrors the cover slide's visual style (dark background, left teal strip)
 * to bookend the deck consistently.
 *
 * @param {Object} pres  - pptxgenjs presentation instance.
 * @param {number} total - Total number of reports summarised.
 */
function buildEndSlide(pres, total) {
  const slide = pres.addSlide();
  slide.background = { color: C.bg_dark };

  // Left-edge teal strip — matches the cover slide.
  slide.addShape("rect", {
    x: 0, y: 0, w: 0.22, h: 5.625,
    fill: { color: C.accent },
  });

  slide.addText("Analysis\nComplete", {
    x: 0.55, y: 1.6, w: 9, h: 2,
    fontFace: F.heading, fontSize: 48, bold: true,
    color: C.white, valign: "middle",
  });

  slide.addText(
    `${total} report${total !== 1 ? "s" : ""} summarised by briefr`,
    {
      x: 0.55, y: 3.55, w: 9, h: 0.4,
      fontFace: F.body, fontSize: 14,
      color: C.accent2,
    }
  );
}

// ── Entry point ──────────────────────────────────────────────────────────────

/**
 * Main entry point — reads CLI arguments, builds the presentation, writes it.
 *
 * Expected arguments (via process.argv):
 *   [2] jsonPath    — path to the temporary summaries JSON file
 *   [3] outputPath  — destination path for the .pptx file
 *
 * Exits with code 1 on any error so pptx_exporter.py can detect failures.
 */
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

  // Total slide count = index slide + one per report + end slide.
  // The cover is excluded from the page counter shown on each content slide.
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
