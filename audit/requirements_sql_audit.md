# Project checklist and SQL results

Review date: 2026-12-11 (Asia/Karachi). Scope: course grading instructions, 47-slide template, SQL notebook and supporting repository files. These notes describe source-data and analysis checks; it does not certify a completed Coursera submission or independently verify the live GitHub branch.

## Submission checklist

The capstone submission requires a project GitHub URL and a completed presentation exported as **Data Science Capstone Project Report.pdf**. The presentation and PDF have since been generated separately from the repository ZIP. They should be reviewed and submitted through Coursera; the repository ZIP alone is not the complete final submission.

The Interactive Dashboard with Plotly Dash lab is required by the supplied rubric (criteria 1.10 and 1.14), alongside the Folium lab (1.10 and 1.13). A dashboard script or exported chart HTML is useful evidence, but the template also explicitly requires screenshots of the working dashboard and maps, plus explanations.

The rubric has **15 criteria, worth 1 point each, totaling 15**. A 70% passing threshold is shown in the source. These checks do not predict a grade.

## Course requirements

Every row below lists evidence expected in the final report. These items are a reference checklist for reviewing the completed presentation and repository.

| Rubric item | Required evidence | Template slides | Review guidance |
| --- | --- | --- | --- |
| 1.1 | Project GitHub URL | URLs distributed throughout methods | Publish completed files, verify the repository and individual file links are accessible. A repository URL alone is not evidence of completed notebook contents. |
| 1.2 | Completed slides in PDF format | Whole deck | Fill the template; export and inspect the exact final PDF. |
| 1.3 | Executive summary of methods and key results | 3 | Replace prompt text with concise, verified findings. |
| 1.4 | Background and clear problem statement | 4 | State the first-stage landing prediction question and project context. |
| 1.5 | SpaceX API collection process with flowchart/key phrases and GitHub URL | 7-8 | Describe the supplied API snapshot, filters, enrichment, and actual completed notebook link. Slide 8 explicitly asks for completed code and output cells. |
| 1.6 | Web-scraping process and GitHub URL | 9 | Explain the frozen source, table parsing, cleaning, and notebook link. |
| 1.7 | Data cleaning/wrangling method and GitHub URL | 10 | Explain missing values, filters, target mapping, and notebook link. |
| 1.8 | EDA chart methods, purposes, and GitHub URL | 11 | Explain chart choices and reference the completed visualization notebook. |
| 1.9 | SQL methods and GitHub URL | 12 | Summarize the ten queries; reference the completed SQL notebook. |
| 1.10 | Folium and Dash methods and GitHub URLs | 13-14 | Explain map layers, dashboard charts and controls, and link to both completed labs. |
| 1.11 | All required EDA visualization results | 18-23 | Flight number/site, payload/site, orbit success rate, flight number/orbit, payload/orbit, yearly success rate; include chart-specific explanations. |
| 1.12 | All required SQL results | 24-33 | Include all ten task outputs with short explanations and correct units/definitions. |
| 1.13 | Folium marker, launch-record, and proximity maps | 35-37 | Real screenshots: all sites, colored outcomes, selected-site proximity distances. Explain elements and findings. |
| 1.14 | Dash success pies and payload/outcome scatters | 39-41 | Real screenshots: all-site success counts; highest-success-ratio site's pie; payload/outcome scatters at different slider ranges. |
| 1.15 | Multiple predictive models, evaluation, confusion matrix, best-model explanation, clear conclusion | 15, 43-45 | Model-development flowchart/link; accuracy comparison bar; selected model confusion matrix; justified choice and conclusions with limitations. |

Template slide 46 is the appendix for relevant code, SQL, charts, outputs or data. Slides 1-2 establish title/author/date and outline; 5, 17, 34, 38, 42 are section separators; 47 is the closing slide. The supplied guidelines allow extra slides, charts, and tables. Use the submission route specified in Coursera.

## SQL query results

The SQL snapshot has 101 rows and 10 columns, dated 2010-06-04 through 2020-12-06. These are historical course data. Its counts must not be mixed with the separate 90-row API/ML and 56-row Folium/Dash datasets. Computation was checked against the supplied CSV; this does not independently establish the accuracy of every historical source record.

| Task | Independently verified result | Interpretation to preserve |
| --- | --- | --- |
| 1 | Four unique sites: CCAFS LC-40, CCAFS SLC-40, KSC LC-39A, VAFB SLC-4E | Preserve the historical labels; do not merge the two CCAFS labels without an explicit analysis decision. |
| 2 | Five CCA-prefix records, dated 2010-06-04, 2010-12-08, 2012-05-22, 2012-10-08, 2013-03-01 | Added chronological order so `LIMIT 5` is deterministic. |
| 3 | 45,596 kg across 20 exact NASA (CRS) customer records | Exact customer filter, not every string containing NASA. |
| 4 | 2,928.4 kg across five exact F9 v1.1 labels | The family-wide prefix filter would include 15 records and yield 2,534.67 kg; do not describe the exact-filter value as the whole family. |
| 5 | 2015-12-22 | First successful ground-pad landing recorded in this snapshot. |
| 6 | Four booster labels: F9 FT B1022, F9 FT B1026, F9 FT B1021.2, F9 FT B1031.2 | Strictly greater than 4,000 kg and less than 6,000 kg, with recorded successful drone-ship landings. Source interior spaces are retained in raw results. |
| 7 | 100 success-labelled missions, one failure-labelled mission | Detailed labels are 99 Success, one Success (payload status unclear), one Failure (in flight). Do not omit the unclear-payload qualification or confuse mission success with landing success. |
| 8 | Maximum payload 15,600 kg; 12 tied booster-version labels | All ties retained by the aggregate subquery. |
| 9 | January 2015: B1012; April 2015: B1015; both CCAFS LC-40 | Both are recorded drone-ship landing failures. Readable month names added; the original lab explicitly permits numeric months. |
| 10 | 31 records within the inclusive date interval | Counts: No attempt 10; Failure (drone ship) 5; Success (drone ship) 5; Controlled (ocean) 3; Success (ground pad) 3; Failure (parachute) 2; Uncontrolled (ocean) 2; Precluded (drone ship) 1. |

The machine-readable complete outputs, including all maximum-payload booster labels, are in `requirements_sql_results.json`.

## SQL notebook notes

- Corrected its introduction to describe the SQLite database actually used, and made the portable SQLite approach explicit.
- Added robust local data-path handling for execution from either the repository root or the notebooks directory.
- Retained the original CSV; trimmed surrounding spaces in relevant SQL comparisons and grouping so the source's `Success` and `Success ` labels do not become separate logical classes.
- Qualified the success/failure aggregation and added a detailed mission-outcome table. Unknown outcomes are no longer automatically classified as failures by an `ELSE` branch.
- Added stable ordering, payload units, record counts, all maximum ties, and month names; added interpretation notes for the easily misread filters.
- Added independent pandas comparisons for all ten SQL tasks and refreshed real outputs from sequential Python/SQLite execution. All ten comparisons passed.
- Fixed notebook structure: original working-copy markdown cells incorrectly had `outputs` keys, and IDs were not compatible with its old minor schema. The revised notebook validates as nbformat 4.5 with 51 cells (22 code cells), no stored error outputs, and valid IDs.
- Preserved original IBM authorship and copyright notices.

## Execution notes

The SQL cells were executed directly in Python and their actual tabular/text outputs saved. Attempts to use a Jupyter kernel through `nbclient`, first via TCP and then local IPC, were blocked by the environment with `Operation not permitted`. No successful Jupyter front-end/kernel run is claimed.

The SQL extension checkpoint also loads ipython-sql and connects it to SQLite. Its launch-site query runs through IPython SQL magic and the four site counts sum to 101. This was checked with an in-process IPython shell. The ten full analysis queries use sqlite3 and pandas.

GitHub publication and live notebook rendering are outside these local checks. The separately generated final PDF was exported and checked; dashboard and map visuals include figures reproduced from the project datasets rather than all being live-application screenshots. The final report should be checked against the rubric before submission.

## Reference materials

- `upload/gofullpage-mark-skills-network-learner-2977-2026-12-09-21_13_59.pdf`, pages 1-2: rubric and final PDF/GitHub requirements; rendered and visually inspected after OCR.
- `upload/Option 1  AI Graded   Final Project  Submission and Evaluation   Coursera (1).pdf`, page 1: course submission route and Mark launch page; OCR reviewed.
- `upload/ds-capstone-template-coursera.pptx`, all 47 slides: text placeholders and explicit chart/map/dashboard evidence requirements.
- `upload/jupyter-labs-eda-sql-coursera_sqllite.ipynb`: original SQL tasks and numeric-month allowance.
- `capstone_work/data/Spacex.csv`: the local source snapshot used to independently check the SQL calculations.
- User-provided Final Project Submission Guidelines and Deliverables text: final PDF naming and one-route submission guidance.
