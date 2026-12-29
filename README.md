# GradeLine

GradeLine is a browser app that looks for correlations between students' GPA, study habits, sleep and quality of life. It runs Python (pandas) in the browser with PyScript, so it can be hosted on GitHub Pages with no server.

## Features

- Upload a CSV file of student data
- Skips rows with missing or out-of-range values
- Shows a color-coded Pearson correlation table
- Ranks relationships from strongest to weakest

Uploaded files stay in your browser.

## Data format

One row per student. Extra columns, such as `student_id`, are ignored.

| Column | Meaning | Allowed values |
|---|---|---|
| `gpa` | Grade point average | 0 to 4 |
| `study_hours` | Hours studied per week | 0 to 168 |
| `study_days` | Days studied per week | 0 to 7 |
| `sleep_hours` | Hours of sleep per night | 0 to 24 |
| `qol` | Quality of life rating | 1 to 10 |

## Files

- `index.html`: the web page
- `app.py`: data cleaning and analysis
- `style.css`: page styling (link it from `index.html`)
- `sample_students.csv`: 1,000 simulated student profiles

## Run locally

In the project folder, run:

```
python -m http.server
```

Then open http://localhost:8000. An internet connection is needed to load PyScript and pandas.

## Deploy to GitHub Pages

1. Push the files to the top level of your repository.
2. Go to **Settings → Pages** and choose **Deploy from a branch**.
3. Select `main` and `/ (root)`, then save.

## Limitations

- The sample data is simulated. Its trends were built in and say nothing about real students.
- Correlation does not show cause.
- Pearson correlation only measures linear relationships.
