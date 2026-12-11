# How often is my train late? Swindon → Bath Spa

I commute to university from Swindon to Bath Spa station.
Swindon is one of the worst-performing stations in the country: only 30% of its services are on time, ranking it 2,498th out of 2,639 stations.

[Swindon Advertiser](https://www.swindonadvertiser.co.uk/news/25766133.swindon-train-station-remains-among-worst-country/)

I wanted to see how often my morning trains are actually late.
On my route, using my own definition, it was 43% late or cancelled.


## Key findings

Based on 1,923 weekday trains, June–November 2026.

- The journey typically takes about 26 minutes, but most trains are timetabled for only 22–23 - so they lose 3–4 minutes almost every day. The 07:32 is given 28 minutes, which is why it's the only train that makes up time and the most reliable train.
- Off-peak trains had a 56% chance of being late or cancelled overall compared to peak trains 34%. Off-peak was worse in every month.  
- Overall 43% of trains were late or cancelled and 39% were late by 5+ minutes plus 70 cancellations. That's 2 in every 5 journeys!
- Over half of trains (1,003) left Swindon on time but still lost a median of 3 minutes on the way to Bath. Later trains were already late leaving Swindon.
- Best train was the 07:32 being late or cancelled only 12% of the time and the worst was the 11:22 and 12:22 which are late or cancelled about 65% of the time
- Monday was the best at about 38% and Wednesday to Friday was the worst with about 45%.


![% of each train late or cancelled, coloured by fare band](late_by_train.png)

![The less time the timetable allows, the more time trains lose](scatter_graph_journey.png)

![Off-peak vs peak by month](fare_band_by_month.png)

![Where each train's delay comes from](journey_delay_chart.png)


## How I did it


- I collected the data from the National Rail Historical Service Performance (HSP) API, via the Rail Data Marketplace, using a Python script (collect.py).
- I defined a train being late when it was behind schedule by 5 minutes or more.
- I defined a train being cancelled when no arrival time was recorded.
- There were a few anomalous trains that only ran once each. These were removed.
- Train timings were also slightly shifted during engineering works so I combined them with their intended service time as they were still a valid service.
- Analysed in Python with pandas; charts with seaborn and matplotlib.

## What I learned

- Sample size matters. With about 29 journeys the 07:32 was seen as almost perfect with only 3% of the time being delayed. Increasing the sample size showed it at 12% but still proves that it is the most reliable.
- The mean time a train was delayed was 12 minutes. However this shouldn't be seen as the typical time a train is delayed as there were a few very long delays some being up to 80 minutes which can push the mean up so using the median (9 minutes) can be a more suitable fit.
- Check for data quirks before trusting a result. The 08:20 was "late" on every single day at a 1-minute threshold, which could have been a rounding quirk - but it was usually 2–3 minutes late, not exactly 1, so the lateness was real.
- I assumed the leaf-fall months would be the worst, as leaves on the tracks cause disruption. The data showed the opposite: October (40%) and November (34%) were among the best months, while the worst was September (53%).

## Limitations

- The API only keeps about 6 months of history, so this covers summer and autumn only. I'll do a part 2 around February.
- One route, one direction, mornings only (06:30–12:45).
- "Late" means 5+ minutes - my own cut-off. "Cancelled" means no arrival time was recorded.
- Covers June-November 2026 before GWR moved into public ownership.
- Planned and actual times are in whole minutes, so each journey time can be off by up to a minute.
- The stacked bar chart adds together two medians. That's approximately the typical arrival delay, but not exactly.


## Run it yourself

**Tools:** Python, pandas, seaborn, matplotlib, Jupyter, National Rail HSP API (via Rail Data Marketplace).

1. Get a free API key for *Historical Service Performance* from the [Rail Data Marketplace](https://raildata.org.uk/).
2. Set it as an environment variable (never put it in the code):
   ```
   $env:RDM_API_KEY = "your-key-here"      # PowerShell
   ```
3. Install packages: `pip install requests pandas seaborn matplotlib jupyter`
4. Edit `DATE_FROM` / `DATE_TO` in `collect.py`, then run `python collect.py`. This saves `morning_raw.csv` and can be stopped and restarted safely.
5. Open `analysis.ipynb` and Run All.

## Files

| File | What it does |
|---|---|
| `collect.py` | Downloads every train's delay from the API into `morning_raw.csv` |
| `analysis.ipynb` | Cleans the data, makes the charts, and writes up the conclusions |
| `log.md.txt` | My development log - what I did each session and what I learned |
| `*.png` | Charts saved from the notebook |
