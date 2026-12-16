# Rasad · From a trend to the headlines

[فارسی](README.fa.md) · [Mobile screenshot](screens/mobile.png) · [Download demo](https://github.com/masoud1369-commits/rasad-media-monitor/archive/HEAD.zip) · [Portfolio](https://github.com/masoud1369-commits/project-portfolio)

A rise in coverage only becomes useful when an analyst can see which topic moved, by how much, and which headlines explain it.

![Demo: rising and falling topics with a daily timeline and two related headlines](screens/desktop.png)

*The screenshot shows this independent Persian demo with fictional data. The original application and its records are private.*

## What I built

I built a **Django and React** monitoring workflow that connects keyword matching and coverage across publishers to a trend view. Each point keeps its topic label, and analysts can narrow the results by direction, inspect the matching stories and export a filtered selection.

I kept volume and change distinct. A topic with 75 mentions can be declining while another with only 32 is rising. The list bars encode current volume; the percentages compare equal periods.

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
