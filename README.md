# briefr

> AI-powered report summarisation agent

briefr scans a directory for reports (PDF, DOCX, TXT, Markdown), summarises
each one with Claude, prints the results to the terminal, and optionally
exports a polished PowerPoint deck.

---

## Project Structure

```
briefr/
├── agent.py          # Entry point — run this
├── reader.py         # Extracts text from PDF / DOCX / TXT / MD
├── summariser.py     # Calls the Claude API
├── printer.py        # Formats output for the terminal
├── pptx_exporter.py  # Bridges Python → Node.js for PPTX generation
├── pptx_builder.js   # Node.js script that creates the PowerPoint file
├── requirements.txt  # Python dependencies
├── test_reports/     # Sample reports for testing (see below)
├── .env              # API key — never commit this
├── .gitignore        # Excludes .env from git
└── README.md
```

---

## Prerequisites

| Tool | Purpose | Install |
|------|---------|---------|
| Python 3.10+ | Run the agent | https://python.org |
| Node.js 18+ | Generate PPTX files | https://nodejs.org |
| `pptxgenjs` npm package | PowerPoint creation | `npm install -g pptxgenjs` |

---

## Setup

### 1 — Clone / download the project

```bash
git clone <repo-url>
cd briefr
```

### 2 — Install Python dependencies

```bash
pip install -r requirements.txt
```

### 3 — Install the Node.js PPTX library (only needed for --pptx output)

```bash
npm install -g pptxgenjs
```

### 4 — Set your Anthropic API key

Create a `.env` file in the project root:

```
ANTHROPIC_API_KEY=sk-ant-...
```

Then load it before running:

```bash
source .env
```

The `.env` file is listed in `.gitignore` and will never be committed. Do not hardcode the key anywhere in the source code.

---

## Usage

### Summarise reports and print to terminal

```bash
source .env && python3 agent.py /path/to/reports/
```

### Summarise and also export a PowerPoint deck

```bash
source .env && python3 agent.py /path/to/reports/ --pptx summaries.pptx
```

### Use a different Claude model

```bash
source .env && python3 agent.py /path/to/reports/ --model claude-opus-4-6
```

### Full help

```bash
python3 agent.py --help
```

---

## Test Reports

A set of realistic sample reports is included in `test_reports/` for testing:

| File | Type | Topic |
|------|------|-------|
| `Q1_2026_Financial_Performance.txt` | TXT | Quarterly earnings — revenue, margins, guidance |
| `AI_Strategy_Roadmap_2026.md` | MD | 3-year AI strategy with pillars, investments, metrics |
| `Customer_Satisfaction_Survey_Results.txt` | TXT | NPS/CSAT survey results with churn risk signals |
| `Supply_Chain_Risk_Assessment.md` | MD | Risk matrix across hardware, software, and logistics |
| `Product_Launch_Postmortem.txt` | TXT | Post-launch retrospective — what worked and what didn't |
| `ESG_Annual_Report_2025.md` | MD | Sustainability report — emissions, DEI, governance |
| `IT_Security_Incident_Report.txt` | TXT | Security incident timeline, root cause, and remediation |

Run against the test reports:

```bash
source .env && python3 agent.py test_reports/
# or with PowerPoint export:
source .env && python3 agent.py test_reports/ --pptx test_output.pptx
```

---

## Supported File Types

| Extension | Reader |
|-----------|--------|
| `.pdf` | PyPDF2 (or pymupdf as fallback) |
| `.docx` / `.doc` | python-docx |
| `.txt` / `.md` / `.markdown` | built-in |

---

## Summary Structure

Each report is summarised with:

| Field | Description |
|-------|-------------|
| **Title** | Short descriptive title inferred from the content |
| **Overview** | 2-3 sentence executive summary |
| **Key Points** | 3-6 bullet points covering the main findings |
| **Conclusion** | 1-2 sentence closing insight or recommendation |

---

## PowerPoint Output

The exported deck contains:

1. **Cover slide** — briefr branding and report count
2. **Contents slide** — index of all reports
3. **One slide per report** — split-panel layout with overview and key points
4. **End slide**

The colour palette is dark navy + teal. No external assets are required.

---

## Troubleshooting

**`ANTHROPIC_API_KEY` not set**
```
RuntimeError: ANTHROPIC_API_KEY environment variable is not set.
```
→ Create a `.env` file with your key and run `source .env` before running the agent.

**No PDF library found**
```
RuntimeError: No PDF library found. Install one: pip install PyPDF2
```
→ Run `pip install PyPDF2`.

**Node.js not found when exporting PPTX**
```
RuntimeError: Node.js is required to export PowerPoint files.
```
→ Install Node.js from https://nodejs.org.

**pptxgenjs not found**
```
Error: Cannot find module 'pptxgenjs'
```
→ Run `npm install -g pptxgenjs`.

**Python version too old**
```
SyntaxError or unexpected behaviour on Python 3.9 or below
```
→ Upgrade to Python 3.10+. On macOS: `brew install python@3.11`.
