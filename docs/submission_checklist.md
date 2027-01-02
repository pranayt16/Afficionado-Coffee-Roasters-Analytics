# Final Submission Checklist

- [x] Dataset inspected: 149,116 rows, 11 columns.
- [x] Revenue and hourly demand calculations reproduced.
- [x] Store, category and product reports generated.
- [x] Forecasting limitation documented; unsupported model scores removed.
- [x] Streamlit dashboard retains monochrome dark/light styling and system-font stack.
- [x] Dashboard includes store/category filters and quantity/revenue hourly view.
- [x] Research report and executive summary included.
- [x] README, requirements and `.gitignore` included.
- [ ] Install dependencies and run Streamlit locally on the user's machine.
- [ ] Push reviewed files to GitHub and confirm deployment.
- [ ] Request dated transaction-level data to complete genuine forecasting.

## Local verification commands

```bash
python -m pip install -r requirements.txt
python src/forecasting.py
streamlit run dashboard/app.py
```

## Git commands after reviewing the generated files

```bash
git status
git add .
git commit -m "Complete retail analytics dashboard and reporting"
git push origin main
```

Do not add `.venv/` or `.streamlit/secrets.toml` to Git.
