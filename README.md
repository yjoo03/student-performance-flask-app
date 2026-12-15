# Student Performance Data Website (Flask)

**English** | [한국어](README.ko.md)

A small Flask website that shares a dataset of 1,000 students' exam scores, with live charts, a JSON API, an A/B test on the homepage and email sign-up.

Built with Python, Flask, pandas and Matplotlib.

## Features

- **Charts drawn on request:** a histogram of math scores (the `?bins=` query string sets the number of bins) and average reading score by parents' education, returned as SVG.
- **Data pages:** the full table at `/browse.html` and JSON at `/browse.json`.
- **Rate limiting:** `/browse.json` allows one request per IP per minute and otherwise answers `429 Too Many Requests` with a `Retry-After` header. `/visitors.json` lists the IPs that used it.
- **A/B test:** the first 10 visitors alternate between two homepage versions (different heading colors), and after that the site shows the version that brought more clicks to the donate page.
- **Email sign-up:** a POST to `/email` checks the address with a regular expression and saves valid ones.

![Math score histogram](images/dashboard1.svg)
![Reading score by parent education](images/dashboard2.svg)

## Run it

```bash
pip install -r requirements.txt
python main.py
```

Then open `http://127.0.0.1:5001`.

## Data

Student exam scores (gender, parental education, lunch type, test preparation, and math, reading and writing scores) from Kaggle: https://www.kaggle.com/datasets/sadiajavedd/students-academic-performance-dataset
