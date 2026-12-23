# Cloud bill explainer

A prototype that compares the last two months of cloud costs by service and explains the changes in plain English using Claude.

## How to run

Needs Python 3 and an Anthropic API key (usage is paid).

1. Install the packages:
   `python -m pip install pandas streamlit anthropic`
2. Set your key:
   - Command Prompt: `set ANTHROPIC_API_KEY=your-key`
   - PowerShell: `$env:ANTHROPIC_API_KEY="your-key"`
3. Start the app:
   `python -m streamlit run app.py`
4. Upload `bill.csv`, or your own file, and click **Explain**.

## Input format

A CSV with the columns `month` (like 2026-11), `service` and `cost`, covering at least two months.

## Limitations

Tested only on sample data. It shows what changed, not why. The cost table is sent to Anthropic's API, so don't upload confidential data without permission.

![App screenshot](screenshot.png)
