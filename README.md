# Rasad · From a trend to the headlines

**[Live demo](https://masoud1369-commits.github.io/rasad-media-monitor/)** · [فارسی](README.fa.md) · [Mobile screenshot](screens/mobile.png) · [Download demo](https://github.com/masoud1369-commits/rasad-media-monitor/archive/HEAD.zip) · [Portfolio](https://github.com/masoud1369-commits/project-portfolio)

**Python · Streamlit · AI Trainer** · [Relevance review in Streamlit](review/app.py)

How many alerts actually match the topic? Label eight fictional headlines, compare your choices with a fixed baseline and export query–document pairs as JSONL. Precision and recall use reviewed items only.

In the demo, digital economy coverage went from 50 to 69 stories. Select the rising filter and inspect the seven daily counts behind that 38% change.

![Demo: rising and falling topics with a daily timeline and two related headlines](screens/desktop.png)

*The screenshot shows this independent Persian demo with fictional data. The original application and its records are private.*

## What I built

I built a **Django and React** monitoring workflow that connects keyword matching and coverage across publishers to a trend view. Each point keeps its topic label, and analysts can narrow the results by direction, inspect the matching stories and export a filtered selection.

I kept volume and change distinct. A topic with 75 mentions can be declining while another with only 32 is rising. The list bars encode current volume; the percentages compare equal periods.

The [demo calculation](app.js) compares the seven-day sum with the previous total. The rising and falling filters use the sign of the change before rounding. A flat topic remains visible only in the full list.

### Project architecture

```mermaid
flowchart LR
    Publishers[Multiple publishers] --> Match[Keyword matching]
    Match --> Items[Matched stories]
    Items --> Windows[Comparable time windows]
    Windows --> Timeline[Topic timeline]
    Items --> Headlines[Filtered headlines]
    Timeline --> Review[Analyst workspace]
    Headlines --> Review
```

## Try the example

Extract the ZIP and open [index.html](index.html) in a browser. The demo runs offline and resets on reload. Select declining topics (نزولی), then محیط زیست. The detail panel changes to 52 stories against 65 in the previous week, a 20% decline. Hover over a day for the topic and count.

[app.js](app.js) computes a weekly total from seven daily counts. The demo uses nonzero baselines and two illustrative headlines per topic. It makes no requests to news sources.

[Browser logic](app.js) · [Styles](style.css) · [Masoud Moeini](https://github.com/masoud1369-commits)

## Run the companion example

In a Python 3.12 environment, run the review desk below. Mark the first three solar headlines relevant, irrelevant and relevant. Precision and recall both read 50%. The predictions are fixtures; this exercise produces human labels for evaluation.

```sh
python -m pip install -r review/requirements.txt
python -m streamlit run review/app.py
```
