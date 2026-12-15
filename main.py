"""Flask web app that shares a student exam-score dataset.

Routes
- /                 home page with charts; two versions (A/B test) of the donate link
- /browse.html      the full dataset as an HTML table
- /browse.json      the dataset as JSON, limited to one request per IP per minute
- /visitors.json    IPs that have used the JSON endpoint
- /donate.html      donation page; counts which homepage version sent the visitor
- /email (POST)     newsletter sign-up with email format validation
- /dashboard1.svg   histogram of math scores (?bins= sets the number of bins)
- /dashboard2.svg   average reading score by parental education
"""
import io
import re
import time

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from flask import Flask, Response, jsonify, request

# Data source: https://www.kaggle.com/datasets/sadiajavedd/students-academic-performance-dataset

app = Flask(__name__)
df = pd.read_csv("main.csv")

visit_count = 0
donations_A = 0
donations_B = 0
last_visit_times = {}
visitors_log = []

@app.route('/')
def home():
    global visit_count
    visit_count += 1
    
    with open("index.html") as f:
        html = f.read()

    # A/B test: alternate versions for the first 10 visits, then show the one with more donations
    if visit_count <= 10:
        version = "A" if visit_count % 2 != 0 else "B"
    else:
        version = "A" if donations_A >= donations_B else "B"

    if version == "A":
        return html.replace("donate.html", "donate.html?from=A").replace("VERSION_COLOR", "blue")
    else:
        return html.replace("donate.html", "donate.html?from=B").replace("VERSION_COLOR", "red")

@app.route('/browse.html')
def browse():
    # create HTML table
    table = df.to_html(index=False)
    return f"<html><body><h1>Data Browser</h1>{table}</body></html>"

@app.route('/browse.json')
def browse_json():
    client_ip = request.remote_addr
    current_time = time.time()

    # Rate limiting: one request per IP every 60 seconds
    if client_ip in last_visit_times and (current_time - last_visit_times[client_ip] < 60):
        retry_after = int(60 - (current_time - last_visit_times[client_ip]))
        resp = Response("Too Many Requests", status=429)
        resp.headers["Retry-After"] = retry_after
        return resp

    last_visit_times[client_ip] = current_time
    if client_ip not in visitors_log:
        visitors_log.append(client_ip)
    
    return jsonify(df.to_dict(orient="records"))

@app.route('/visitors.json')
def visitors():
    return jsonify(visitors_log)

@app.route('/donate.html')
def donate():
    global donations_A, donations_B
    from_ver = request.args.get("from")
    if from_ver == "A":
        donations_A += 1
    elif from_ver == "B":
        donations_B += 1
    
    with open("donate.html") as f:
        return f.read()

@app.route('/email', methods=["POST"])
def email():
    email_addr = str(request.data, "utf-8")
    # accepts addresses like abc@xyz.com
    if re.fullmatch(r"[a-zA-Z0-9]+@[a-zA-Z0-9]+\.[a-zA-Z]{3}", email_addr):
        with open("emails.txt", "a") as f:
            f.write(email_addr + "\n")
        
        with open("emails.txt", "r") as f:
            num_subscribed = len(f.readlines())
        
        return jsonify(f"thanks, your subscriber number is {num_subscribed}!")
    return jsonify("Invalid email format! Please be more careful.")

# Dashboard charts
@app.route('/dashboard1.svg')
def plot1():
    bins = request.args.get("bins", default=10, type=int)
    fig, ax = plt.subplots()
    
    df["math score"].hist(ax=ax, bins=bins)
    ax.set_xlabel("Math Score")
    ax.set_ylabel("Number of Students")
    ax.set_title("Distribution of Math Scores")
    
    img = io.StringIO()
    fig.savefig(img, format='svg')
    plt.close(fig)
    return Response(img.getvalue(), headers={'Content-Type': 'image/svg+xml'})

@app.route('/dashboard2.svg')
def plot2():
    fig, ax = plt.subplots()
    
    df.groupby("parental level of education")["reading score"].mean().sort_values().plot.bar(ax=ax)
    ax.set_ylabel("Average Reading Score")
    ax.set_xlabel("Parental Education")
    ax.set_title("Reading Performance by Parent Education")
    plt.xticks(rotation=45, ha='right') 
    plt.tight_layout()
    
    img = io.StringIO()
    fig.savefig(img, format='svg')
    plt.close(fig)
    return Response(img.getvalue(), headers={'Content-Type': 'image/svg+xml'})

if __name__ == '__main__':
    app.run(host="127.0.0.1", port=5001, threaded=False)
