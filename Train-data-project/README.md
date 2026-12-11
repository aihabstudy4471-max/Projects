# How often is my train late? Swindon → Bath Spa

<!-- YOU WRITE: 2–3 sentences. Why did you make this?
     (You commute this route for uni, Swindon has a reputation for delays,
     you wanted real numbers instead of a feeling.) -->

I commute to university from Swindon to Bath.

Swindon is renowned to be one of the worst train stations in the country with approximately 1/3 of their trains being delayed or cancelled.

I wanted to see how often my mornings trains are actually late.


## Key findings

Based on 1,923 weekday trains, June–November 2026.

<!-- YOU WRITE: 4–5 bullet points, short and punchy, each with a number.
     Use the Conclusions section of analysis.ipynb, but in your own words.
     Lead with your strongest finding (hint: fare bands, every month).
     Don't list everything - pick what's most interesting. -->

-
-
-
-

![% of each train late or cancelled, coloured by fare band](late_by_train.png)

![Off-peak vs peak by month](fare_band_by_month.png)

## How I did it

<!-- YOU WRITE: 3–5 bullet points. The steps, not the code. e.g.
     - where the data came from and how you collected it
     - how you defined "late" and "cancelled"
     - one data-cleaning problem you found and fixed (engineering works is a great one)
     - what you used to analyse it -->

-
-
-

## What I learned

<!-- YOU WRITE: 2–4 bullets. Things you'd say in an interview.
     Ideas: sample size (the 07:32 going from 3% to 12%), median vs mean,
     checking your data before trusting it, being proved wrong about autumn. -->

-
-

## Limitations

- The API only keeps about 6 months of history, so this covers summer and autumn only. I'm adding each new month as it becomes available.
- One route, one direction, mornings only (06:30–12:45).
- "Late" means 5+ minutes - my own cut-off. "Cancelled" means no arrival time was recorded.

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
