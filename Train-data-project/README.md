# How often is my train late? Swindon ↔ Bath Spa

I commute to university from Swindon to Bath Spa station.
Swindon is one of the worst-performing stations in the country: only 30% of its services are on time, ranking it 2,498th out of 2,639 stations.

[Swindon Advertiser](https://www.swindonadvertiser.co.uk/news/25766133.swindon-train-station-remains-among-worst-country/)

I wanted to see how often my trains are actually late, in both directions.
Using my own definition, 43% of my morning trains and 33% of my evening trains were late or cancelled.

**Headline finding:** both directions take about 26 minutes, but the morning timetable only allows 23. If both were timetabled honestly, the result flips: the morning would be late or cancelled about 27% of the time and the evening 32%. The morning trains aren't worse - the timetable is. ([More on the fair test](#is-the-evening-really-more-reliable-the-fair-test))

![With an honest 26-minute timetable, morning trains would be more reliable](fair_test.png)

## Morning: Swindon → Bath Spa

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


## Evening: Bath Spa → Swindon

Based on 2,063 weekday trains leaving Bath between 15:00 and 22:00, June–November 2026 (`evening.ipynb`).

- 33% of evening trains were late or cancelled (28% late by 5+ minutes, 102 cancelled). That's better than the morning (43%), but with more cancellations (4.9% vs 3.6%).
- The 18:13 (~55%) and 21:13 (~52%) are the worst trains. They usually leave Bath about 5 minutes late, so their delay starts before Bath - which matches my own experience of catching them.
- Friday evenings are the worst day by far: about 47% late or cancelled, compared with 28–32% on other days, and worse for almost every train.
- The evening improved through the year: July was worst (~49%), October and November best (~22%).

## Is the evening really more reliable? The fair test

Both directions take about 26 minutes, but the morning timetable allows only 23 and the evening 25. So morning trains lose about 3 minutes on almost every journey and evening trains about 1.

![Both directions take about 26 minutes; the morning timetable just allows less time](scatter_both_directions.png)

To compare them fairly I recalculated every train's delay as if it had been timetabled for an honest 26 minutes. **The result flips:** the morning would be late or cancelled 26.7% of the time and the evening 32.4%. So the morning trains aren't really worse - most of their "lateness" comes from a timetable that promises a journey that can't be done in 23 minutes.

This is a "what if", not what passengers actually got: 26 minutes is a median estimate, and it can't remove delays that started before the station.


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
- Compare like with like. The evening looked clearly more reliable, until I gave both directions the same realistic journey time and the result flipped. The headline number depended on the timetable as much as the trains.
- I assumed the leaf-fall months would be the worst, as leaves on the tracks cause disruption. The data showed the opposite: October (40%) and November (34%) were among the best months, while the worst was September (53%).

## Limitations

- The API only keeps about 6 months of history, so this covers summer and autumn only. I'll do a part 2 around February.
- One route only: mornings Swindon → Bath (06:30–12:45) and evenings Bath → Swindon (15:00–22:00). The two directions run at different times of day, so they aren't a perfect like-for-like comparison.
- Evenings use time bands (afternoon / rush hour / late evening), not fare bands, because I don't know the evening fare times.
- One evening train couldn't be downloaded (the API returned a server error).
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
3. Install packages: `pip install -r requirements.txt`
4. Edit `DATE_FROM` / `DATE_TO` in `collect.py`, then run `python collect.py`. This saves `morning_raw.csv` and can be stopped and restarted safely.
5. For the evening, change `FROM_STATION` to `"BTH"`, `TO_STATION` to `"SWI"`, `FROM_TIME`/`TO_TIME` to `"1500"`/`"2200"` and `OUTPUT_FILE` to `"evening_raw.csv"`, then run it again.
6. Open `morning.ipynb` and Run All (this also saves the CSVs the evening notebook needs), then open `evening.ipynb` and Run All.

## Files

| File | What it does |
|---|---|
| `collect.py` | Downloads every train's delay from the API into `morning_raw.csv` |
| `morning.ipynb` | Morning analysis: cleans the data, makes the charts, and writes up the conclusions |
| `evening.ipynb` | Evening analysis, the morning vs evening comparison and the fair test |
| `log.md` | My development log - what I did each session and what I learned |
| `requirements.txt` | The Python packages needed to run it |
| `*.png` | Charts saved from the notebook |
