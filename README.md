# ACC102 Mini Assignment - GitHub Data Analysis Project

**Project title:** Economic Climate Monitor: A FRED-Based Python Data Product  
**Track:** Track 2 - GitHub Data Analysis Project  
**Module:** ACC102  
**Language:** English

## 1. Product overview
This repository is a small Python data product designed for business students, junior analysts, and non-technical users who need a compact and reproducible macroeconomic monitor. Instead of writing a traditional essay, the project packages the workflow as a reusable GitHub-style analysis product with code, a notebook, figures, summary tables, and a reflection report.

## 2. Analysis question and target user
**Analysis question:** How have US growth, inflation, unemployment, and short-term interest rates moved together since 2011, and what does that imply for a business user who needs quick economic context?  
**Target user:** Business students, internship candidates, and entry-level market analysts.

## 3. Dataset and source
This project uses four public macroeconomic series from **FRED (Federal Reserve Bank of St. Louis)**.

Series used:
- **GDPC1** – Real Gross Domestic Product
- **CPIAUCSL** – Consumer Price Index for All Urban Consumers: All Items
- **UNRATE** – Unemployment Rate
- **TB3MS** – 3-Month Treasury Bill Secondary Market Rate

For reproducibility, the source observations used in this package are stored as local CSV files in `data/raw/`. Quarterly analytical data are generated in `data/cleaned/`.

**Packaged data retrieval date:** 2026-04-18

## 4. Python methods used
The Python workflow includes:
- data import from local CSV files
- date parsing and time-series alignment
- monthly-to-quarterly resampling
- year-over-year growth and inflation calculations
- descriptive statistics
- correlation analysis
- business-facing visualisation

## 5. Repository structure
```
acc102_fred_package/
├── data/
│   ├── raw/
│   └── cleaned/
├── notebooks/
│   └── acc102_fred_macro_project.ipynb
├── outputs/
├── report/
│   ├── reflection_report.docx
│   └── reflection_report.md
├── src/
│   ├── data_processing.py
│   ├── analysis.py
│   ├── visualization.py
│   └── main.py
├── video/
│   ├── demo_video_script.md
│   ├── demo_subtitles.srt
│   ├── slides/
│   └── acc102_demo_video.mp4
├── submission_assets/
│   ├── github_submission_notes.md
│   └── submission_checklist.md
├── README.md
└── requirements.txt
```

## 6. Main findings
1. The pandemic shock in 2020 created the sharpest fall in GDP growth and the largest spike in unemployment in the sample.
2. Inflation accelerated strongly in 2021-2022, and short-term interest rates rose sharply afterwards.
3. By 2024-2025, inflation had moderated, but interest rates were still elevated compared with the pre-2022 period.
4. A small set of well-chosen indicators can provide a useful business context for discussion, interpretation, and presentation.

## 7. How to run the project
```bash
pip install -r requirements.txt
python src/main.py
```

## 8. Submission mapping for ACC102 Track 2
This package includes:
- Python notebook
- code files
- README
- reflection report
- demo video script, subtitles, and a simple packaged demo video

You still need to upload the project to your own GitHub account and place the final repository link in `submission_assets/github_submission_notes.md`.

## 9. Academic integrity and AI disclosure
The reflection report includes an AI disclosure section. Update the dates and tools to match your actual usage before submission.
