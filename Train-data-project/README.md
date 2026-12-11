# How often is my train late? Swindon → Bath Spa

<!-- YOU WRITE: 2–3 sentences. Why did you make this?
     (You commute this route for uni, Swindon has a reputation for delays,
     you wanted real numbers instead of a feeling.) -->

I commute to university from Swindon to Bath Spa station.
Swindon is known to be one of the worst train stations in the country with approximately 1/3 of their trains being delayed or cancelled.
My data actually shows its 43%.

(https://www.swindonadvertiser.co.uk/news/25766133.swindon-train-station-remains-among-worst-country/)

I wanted to see how often my morning trains are actually late.


## Key findings

Based on 1,923 weekday trains, June–November 2026.

<!-- YOU WRITE: 4–5 bullet points, short and punchy, each with a number.
     Use the Conclusions section of analysis.ipynb, but in your own words.
     Lead with your strongest finding (hint: fare bands, every month).
     Don't list everything - pick what's most interesting. -->

- Off-peak trains had a 56% chance of being late or cancelled compared to peak trains 34%. 
- Off-peak trains were by far the worst every month. This means in general all the off-peak trains are unreliable. i.e. the cheaper the train the more unreliable it is. 
- Overall 43% of trains were late or cancelled with 39% of them delayed by 5+ minutes plus 70 cancellations. That's 2 in every 5 journeys!
- Best train was the 07:32 being late or cancelled only 12% of the time and the worst was the 11:22 and 12:22 which are late or cancelled about 65% of the time
- Monday was the best at about 38% and Wenesday to Friday was the worst with about 45%.

![% of each train late or cancelled, coloured by fare band](late_by_train.png)

![Off-peak vs peak by month](fare_band_by_month.png)

## How I did it

<!-- YOU WRITE: 3–5 bullet points. The steps, not the code. e.g.
     - where the data came from and how you collected it
     - how you defined "late" and "cancelled"
     - one data-cleaning problem you found and fixed (engineering works is a great one)
     - what you used to analyse it -->

- I collected the data from the National Rail Historical Service Performance (HSP) API, via the Rail Data Marketplace, using a Python script (collect.py).
- I defined a train being late when it was behind schedule by 5 minutes or more.
- I defined a train being cancelled when no arrival time was recorded.
- There were a few anomalous trains that only ran once each. These were removed.
- Train timings were also slightly shifted during engineering works so I combined them with their intended service time as they were still a valid service.
- Analysed in Python with pandas; charts with seaborn and matplotlib.

## What I learned

<!-- YOU WRITE: 2–4 bullets. Things you'd say in an interview.
     Ideas: sample size (the 07:32 going from 3% to 12%), median vs mean,
     checking your data before trusting it, being proved wrong about autumn. -->

- Sample size matters. With about 29 journeys the 07:32 was seen as almost perfect with only 3% of the time being delayed. Increasing the sample size showed it at 12% but still proves that it is the most reliable.
- The mean time a train was delayed was 12 minutes. However this shouldn't be seen as the typical time a train is delayed as there were a few very long delays some being over 40+ mins which can push the mean up so using the median (9 minutes) can be a more suitable fit.
- I assumed the leaf-fall months would be the worst as leaves on tracks can cause disruptions. This theory was in fact refuted as the worst month was September at 53% and the best month was November at 34%.

## Limitations

- The API only keeps about 6 months of history, so this covers summer and autumn only. I'll do a part 2 around february.
- One route, one direction, mornings only (06:30–12:45).
- "Late" means 5+ minutes - my own cut-off. "Cancelled" means no arrival time was recorded.
- Covers June-November 2026 before GWR moved into public ownership.

## Run it yourself

**Tools:** Python, pandas, seaborn, matplotlib, Jupyter, National Rail HSP API (via Rail Data Marketplace).

1. Get a free API key for *Historical Service Performance* from the [Rail Data Marketplace](https://raildata.org.uk/).
2. Set it as an environment variable (never put it in the code):
   ```
   $env:RDM_API_KEY = "your-key-here"      # PowerShell
   ```
3. Install packages: `pip install requests pandas seaborn matplotlib jupyter`
4. Edit `DATE_FROM` / `DATE_TO` in `collect.py`, then run `python collect.py`. This saves `delays_raw.csv` and can be stopped and restarted safely.
5. Open `analysis.ipynb` and Run All.

## Files

| File | What it does |
|---|---|
| `collect.py` | Downloads every train's delay from the API into `delays_raw.csv` |
| `analysis.ipynb` | Cleans the data, makes the charts, and writes up the conclusions |
| `log.md.txt` | My development log - what I did each session and what I learned |
| `*.png` | Charts saved from the notebook |
