# FinReport QA

A Python tool that searches financial reports for relevant passages, cites the source file and paragraph, and says when it can’t find enough evidence. The current version uses keyword matching and runs without an API key or extra packages.
## Quick start

From the repository folder, run:

```powershell
python app.py --reports reports "What was FY2025 revenue?"
```

**Expected output**

```text
FY2025 revenue was GBP 124 million. [test-revenue.txt, paragraph 1]
```

This example uses fictional data. The citation shows which file and paragraph the answer came from.
