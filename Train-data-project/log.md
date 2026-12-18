## Project: Swindon to Bath Spa train delay analysis
Goal: use historical delay data to estimate how likely a given train is to be late.

### 2026-11-16
- Data source: HSP API on Rail Data Marketplace (individual account, awaiting approval)
- Learned pandas on fake data: read_csv, filtering, new columns, groupby
- Existing tools found (Departure Bored, Fasteroute), so the angle is depth on one route, not "first ever"
- Plan: clean data, analyse by train time/weekday, chart it, then try a simple model

## 2026-11-16 - Getting real data

### Data source
- Using the HSP (Historical Service Performance) API via Rail Data Marketplace
- Registered as an individual and subscribed (free, open licence, runs until 16 Nov 2027)
- Old National Rail portal is being replaced by RDM, and the old wiki docs are out of date
- Only about 1 year of history is available, and the API can be flaky and rate-limited

### What I learned
- pandas: read_csv, selecting columns, filtering rows, new columns, sort_values, groupby
- True/False columns can be added up or averaged to get counts and percentages
- Blank delays probably mean cancelled trains, so they must be kept, not dropped
- Calling an API from Python with requests; API keys go in an environment variable, never in code
- Fixed a 403 error by adding a User-Agent header (the gateway blocked Python's default one)
- API replies are nested JSON: lists of dictionaries, read with square brackets

### What I built
- train-delays.py: small test that proved the connection works
- collect.py: pulls Swindon -> Bath Spa trains (06:30-09:30 departures, weekdays), fetches each train's actual times, works out departure and arrival delay in minutes, saves to delays_raw.csv. Skips trains already saved, pauses between requests and stops cleanly on rate limits.
- First run: 2-13 Nov 2026, 70 trains, no errors

### Decisions
- Idea is not new (Departure Bored, Fasteroute exist), so the angle is depth on one route, not "first ever"
- Start with historical probability ("how often is this train late"), then try a prediction model as a stretch goal
- Keep cancellations in the data

### Next
- Collect more weeks, a month at a time
- Check blanks and cancellations in delays_raw.csv
- Analyse by train time and weekday, then chart it

## 2026-11-22 - Tidying up and starting the analysis

### Setup
- Moved both projects out of OneDrive into C:\dev\personal projects (OneDrive syncing can break git repos)
- Re-cloned the repo from GitHub and fixed a mix-up where old A-Fighter code had overwritten the new version (git restore)
- Learned that .gitignore means "don't upload", not "don't need": delays_raw.csv and .env stay on my PC only
- Learned the git routine: pull first, then edit; add -> commit -> push to save work

### Data collection
- Updated collect.py to save every 10 trains, so a crash or rate limit no longer loses the whole run
- Started collecting October 2026 (141 trains); the API returned lots of 503 "server busy" errors, so some trains failed and need re-running later
- date(2026, 11, 2) is year, month, day

### Analysis (started)
- Set up analysis.ipynb, a Jupyter notebook using the Anaconda Python
- pandas: read_csv, df.head(), len(df), df.isna().sum()
- Learned the difference between functions (len(df)) and methods (df.head())
- Big lesson: pandas works on whole columns at once, so no loops needed. df.isna().sum() counts blanks in one line
- Found 1 blank arr_delay_mins out of 70 trains (probably a cancellation, to check)

### Next
- Re-run collect.py for October to retry the failed trains
- Look at the blank train: was it cancelled?
- Add "cancelled" and "late" (5+ minutes) columns
- First real question: what % of my trains are late?
## 2026-12-07 - First findings and first chart

### Since last time
- Took a 2-week break and did a pandas course
- Re-ran collect.py for October to retry the failed trains: now 210 trains (Oct-Nov 2026), about 30 per train time

### What I built
- New True/False columns in analysis.ipynb:
  - late: arrived 5+ minutes late (df["arr_delay_mins"] >= 5)
  - cancelled: no arrival time recorded (.isna())
  - late_or_cancelled: either one (| means "or")
- Late % by train time with groupby, and a first bar chart with .plot(kind="bar")

### Findings
- 25.2% of trains were 5+ minutes late; 29.0% were late or cancelled (8 cancelled out of 210)
- This matches the station's reputation for delaying about a third of its trains (sanity check)
- By departure time from Swindon (late or cancelled):
  - 06:59 24% | 07:20 25% | 07:32 3% | 07:56 32% | 08:20 50% | 08:56 39% | 09:25 28%
- The 07:32 is by far the most reliable (1 bad morning out of 29); the 08:20 is the worst (16 out of 32)

### What I learned
- df["new"] = ... makes a new column: name on the left, values on the right
- A blank compared to a number gives False, so cancelled trains don't count as "late" unless I add them
- .mean() of a True/False column gives the percentage that are True
- Only the last line of a notebook cell is shown; use print() for more
- groupby("col")["other"].mean() splits into groups and calculates per group
- .agg(["mean", "count"]) shows how many trains each % is based on
- Big differences (3% vs 50%) are trustworthy with ~30 trains; small ones (24% vs 25%) are not

### Caveats
- Data is only October-November, which is autumn (leaves on the line), so it may be worse than the rest of the year
- "Cancelled" just means no arrival time recorded; some could be part-cancellations or missing data (check reason_code)
- planned_dep loses its leading zero (659 instead of 0659) because pandas reads it as a number

### Next
- Doing a matplotlib course
- Make the chart readable: title, axis labels, % on the y-axis, 07:32 style times, highlight best/worst, save as an image
- Go deeper on my own: by weekday, how late (minutes), delay reasons, by month (needs more data)
- Collect more months to test whether autumn is worse

## 2026-12-08 - Seaborn course and a proper chart

### Learning
- Did Kaggle's Data Visualization course (seaborn): line, bar, heatmap, scatter, histogram charts
- Chose seaborn because it makes good-looking statistical charts with little code, and it sits on top of matplotlib, so plt.title(), plt.xlabel() etc. still work
- Loaded a Kaggle dataset in a Kaggle notebook: + Add Input, then copy the file's path (must point at the .csv file, in quotes)

### What I built
- Rebuilt the late % by train chart with sns.barplot:
  - plt.figure(figsize=(14, 6)) for a wider chart
  - Title and axis labels with plt.title(), plt.xlabel(), plt.ylabel()
  - Percentages instead of decimals (multiplied by 100)
  - Times shown as 07:32 instead of 732: astype(str), .str.zfill(4), then add a colon
- Started on highlighting the best (07:32, green) and worst (08:20, red) trains, with everything else grey

### What I learned
- "name 'x' is not defined" usually means the notebook restarted and forgot my variables: click Run All
- Code must come before the code that uses it, or Run All breaks on a fresh start
- The Text(...) line under a chart is just the last line's output; plt.show() hides it
- A red dot next to a line is a breakpoint (debugging marker), not an error

### Next
- Finish the chart: colours, plt.savefig("late_by_train.png", dpi=150, bbox_inches="tight"), plt.show()
- Move the by_train line to the top of the chart cells so Run All works from scratch
- Solo task: is any weekday worse? pd.to_datetime() + .dt.day_name(), groupby, bar chart, fix the day order with .reindex()
- Then: histogram of how late trains are, and a heatmap of train time x weekday

## 2026-12-10 - Weekdays, later trains, a data-quality fix and fare bands

### Charts
- Finished the train chart: by_train created before it's used, saved as late_by_train.png (savefig BEFORE plt.show(), or the image is blank)
- Weekday chart (late_by_day.png): pd.to_datetime(df["date"]).dt.day_name(), groupby, then .reindex() to put Monday-Friday in order
  - Morning trains only: Mon 19%, Tue 34%, Wed 35%, Thu 20%, Fri 37% late or cancelled
  - Caution: only ~8 of each weekday, and one bad morning (e.g. a signal failure) delays every train that day, so each bar is really ~8 mornings, not ~40 independent trains

### More data
- Changed TO_TIME in collect.py to 1245 (I sometimes leave up to 12:45) and re-ran Oct-Nov: 370 trains, no failures
- Adding later trains pushed late (5+ min) from 25% to 34%: the later trains are much less reliable

### Data-quality problem I spotted
- The chart showed train times that don't exist in real life (09:58 AND 10:00, 10:23 AND 10:26...)
- The odd times each had exactly 5 journeys, all in the same week, each 2-5 minutes after a regular train
- Conclusion: the regular trains were retimed for one week of engineering works
- Fix: a dictionary mapping each odd time to its regular train, then df["service"] = df["planned_dep"].replace(retimed)
  - Kept the data instead of dropping it: dropping would have hidden a bad week and made off-peak look better than it was
- Later trains also appear on fewer days (13-19 vs ~30). collect.py had no failures, so the API didn't list them; possibly cancellations it leaves out. If so, off-peak is even worse than my numbers show

### Fare bands (the headline finding)
- pd.cut(df["service"], bins=[0, 930, 1000, 2400], labels=["peak", "in-between", "off-peak"], right=False)
  - Peak: before 09:30 | In-between: 09:35 and 09:58 | Off-peak: 10:23 onwards (to double-check against real fare times)

| Fare band  | Late or cancelled | Trains |
|------------|-------------------|--------|
| Peak       | 29%               | 211    |
| In-between | 30%               | 37     |
| Off-peak   | 52%               | 122    |

- Off-peak trains were late or cancelled almost twice as often as peak (52% vs 29%)
- The in-between trains matched peak reliability at a cheaper fare (only 37 trains, so a bit less certain)
- This matches my own experience: peak trains feel reliable, off-peak ones are the annoying ones
- Possible reasons (guesses, not proven): engineering work outside peak, delays building up through the day, longer routes from London

### What I learned
- groupby: the first column decides which pile each train goes in, the second is what gets calculated on each pile. Group by categories, calculate on numbers or True/False
- df["col"] picks a column; df[True/False list] keeps rows; df["new"] = ... adds a column. The left side of = decides where the result goes
- agg count = total trains in each group, not how many were late
- Strange results (100% late!) are often a data problem: check the counts before believing them
- Started a pandas cheat sheet (pandas_cheatsheet.md)

### Next
- Colour the train chart by fare band and update its title
- Check the real fare cut-off times
- Histogram: when trains are late, how late? (sns.histplot on late_trains, plus mean, median, max)
- Heatmap of train time x weekday
- Tidy the notebook (remove experiments, add text notes) and write the README

## 2026-12-10 (session 2) - Full 6 months, conclusions, and "how late is late?"

### What I did
- Collected the full dataset: 1,923 weekday trains, 1 June - 30 November 2026
- Found the API only keeps about 6 months of history (a March test returned 0 trains with no error), so no winter/spring data yet - plan to collect each new month
- Removed 3 one-off trains (07:08, 11:51, 12:08) that only ran on a single day
- Added a month column (`.dt.to_period("M")`), a by-month bar chart, and a line chart of fare band by month
- Filled in the Conclusions and Limitations, and started the README

### Findings
- 43% of trains late (5+ min) or cancelled; 70 cancelled
- Peak 34%, in-between 35%, off-peak 56% - and off-peak was worse than peak in **every** month
- Best train 07:32 (~12%), worst 11:22 and 12:22 (~65%)
- September worst (~53%), November best (~34%) - autumn was NOT worse, which I expected it to be
- Tested "late" as 1, 3 and 5 minutes: off-peak was worst every time
- At 1 minute, about 89% of trains are late, and the 06:59, 07:56, 08:20 and 08:56 were late on 100% of days - something systematic, not bad luck

### What I learned
- Sample size: the 07:32 looked 3% late with 29 journeys, settled at 12% with 127
- Ceiling effect: when almost everything is "late", differences get squashed near 100%, which is why 5 minutes works better for comparisons
- A finding is stronger if it holds under different definitions (1/3/5 min) and in every month

### Next
- Write my parts of the README (intro, key findings, how I did it, what I learned)
- Check the 08:20: is it always exactly 1 min late (a rounding quirk) or 2-4 min (timetable too tight)?
- New section: minutes lost on the journey (arr delay - dep delay) to test "the timetable is unrealistic"
- "Did I miss my bus?" chart: % late for 0-20 min delays, lines at 1, 5 and my 6-minute bus buffer
- Later: evening commute (Bath -> Swindon) as a separate notebook

## 2026-12-11 - README, and was the timetable realistic?

### What I did
- Wrote the README myself (intro, key findings, how I did it, what I learned) and fixed the facts after review
- Checked the Swindon Advertiser article: only 30% of Swindon's services were on time (On Time Trains, 12 weeks), 2,498th of 2,639 stations - a stricter definition than my 5 minutes
- GWR moves into public ownership this weekend, so this analysis covers June–November 2026, before the change. Part 2 around February (the API only keeps ~6 months, so no later than May)
- New notebook section: "Was the timetable realistic?"

### Findings
- The 08:20 was never on time, but it was usually 2–3 minutes late, not exactly 1 - so it wasn't a rounding quirk
- Minutes lost on the journey = arrival delay − departure delay. Median: 3 minutes
- 1,003 of 1,923 trains left Swindon on time and still lost a median of 3 minutes before Bath
- Peak trains leave on time and lose time on the way; late-morning trains (11:33, 12:22) are already late leaving Swindon - delays build up through the morning
- Converted times to minutes since midnight to get each train's planned journey time: most trains are given 22–23 minutes, but the journey actually takes about 26 (median)
- The 07:32 is given 28 minutes - the only train that makes up time, and the reason it's the most reliable

### What I learned
- value_counts() counts each value; sort_index() puts them in order
- Filter first into a variable (t820 = df[...]), then pick a column from it
- Select two columns with double brackets [["a", "b"]]; .plot(kind="bar", stacked=True) for stacked bars
- // (whole-number division) and % (remainder) to turn 856 into 8 hours and 56 minutes
- .reset_index() turns the groupby index back into a normal column; seaborn needs data= to know which table to use
- plt.plot([x1, x2], [y1, y2]) draws a line; plt.legend() with no list uses each line's own label
- Rule out data quirks before trusting a surprising result
- Dropped the "missed my bus" idea: it relied on bus times I don't have data for

### Next
- Post on LinkedIn (draft ready)
- Fill in my own notes in pandas_cheatsheet.md
- Part 2 around February: did anything change after GWR moved into public ownership? Compare like-for-like months where possible

## 2026-12-12 - Evening commute (Bath Spa -> Swindon)

### What I did
- Collected the evening commute with collect.py: Bath Spa -> Swindon, 15:00-22:00, 1 June - 30 November 2026 (same period as the mornings). 2,067 trains; 1 train couldn't be downloaded (the API returned a server error, 500, every time)
- Renamed delays_raw.csv to morning_raw.csv and made .gitignore ignore every CSV
- Started evening.ipynb and did most of the analysis myself, reusing what I learned in the morning notebook
- Cleaning: engineering works on 26-28 October retimed six trains by a minute or so (merged back with a retimed dictionary); removed three one-off departure times (20:28, 21:08, 21:19 - 4 journeys)
- Used time bands (afternoon / rush hour 16:30-18:30 / late evening) instead of fare bands, because I don't know the evening fare times

### Findings
- Evening: 28.4% late, 33.3% late or cancelled, 102 cancelled (4.9%). Less often late than the morning (42.9%), but more cancellations (morning 3.6%)
- Time bands are close (29% / 36% / 34%) - it's specific trains, not a time of day
- Worst trains: 18:13 (~55%) and 21:13 (~52%). Both typically leave Bath about 5 minutes late, so their delay starts before Bath. Matches my experience: the 18:13 usually leaves around 18:17
- Evening trains lose a median of only 1 minute on the journey (morning: 3). 872 left on time and still only lost 1
- The evening timetable allows 25 minutes (morning: 23), and the actual journey takes about 26 minutes in BOTH directions - so the morning timetable is the problem, not the line. The 21:23 is given 29 minutes and gains time, like the 07:32
- Friday evenings are worst (~47%, other days 28-32%), for almost every train, not just the worst two
- Evening months improved through the year: July worst (~49%), October/November best (~22%). September was the worst morning month but a good evening month
- Made a morning vs evening comparison table

### What I learned
- Check the title, labels and savefig filename every time I copy a chart cell - I overwrote morning charts by accident (fixed with git restore)
- An if needs an else when every item needs a value (the colour dictionary crashed without it)
- `in` checks if something is in a list; `==` checks one value
- Markdown tables need the | characters - copying a displayed table loses them
- "Percentage points" is the right term for the gap between two percentages

### Next
- Fix the copied notes in evening.ipynb (engineering-works note, one-offs note, x-label)
- Save the morning per-train table with to_csv and plot morning + evening on one scatter chart
- Month line chart with morning and evening together
- "Fair test" idea: recalculate lateness as if every train were timetabled for a realistic 26 minutes - would mornings still look worse?
- Write up the evening findings, then add them to the README

## 2026-12-13 - Comparing directions and the fair test

### What I did
- Saved the morning per-train and by-month tables with to_csv so the evening notebook can read them
- Plotted morning and evening on one scatter chart (scatter_both_directions.png) and one month line chart (month_line_both_directions.png)
- Did the "fair test": recalculated every train's delay as if it were timetabled for 26 minutes, in both notebooks, and made fair_test.png
- Wrote up evening.ipynb: intro, notes under each chart, Conclusions and Limitations (with Claude's help)
- Added an evening section and a fair-test section to the README

### Findings
- Both directions take about 26 minutes; the morning timetable allows 23, the evening 25
- Month by month the evening was better than the morning except July; the worst months were different in each direction
- Fair test: with an honest 26-minute timetable, morning = 26.7% late or cancelled, evening = 32.4%. The result flips - the morning's lateness is mostly the timetable

### What I learned
- plt.plot takes x and y as positional lists, not x= / y=
- to_csv / read_csv to pass a table from one notebook to another
- Comparing like with like can change the conclusion completely

### Next
- Part 2 around February: after GWR's move to public ownership (13 Dec 2026). Include afternoon Swindon -> Bath trains for my 5pm lecture
- LinkedIn post about the fair test result
- Done: deleted train-delays.py, added requirements.txt, renamed log.md.txt to log.md
- Done: renamed analysis.ipynb to morning.ipynb (older entries above still use the old name)

## 2026-12-13 (later) - Interview practice and tidying up

### What I did
- Practised explaining the project out loud, interview style, with Claude asking the questions
- Tidied the repo: deleted train-delays.py, added requirements.txt, renamed log.md.txt to log.md and analysis.ipynb to morning.ipynb
- Put the fair-test headline and chart at the top of the README, so it's the first thing people see

### What I learned (from the practice)
- The article's 30% is trains ON TIME (probably within 1 minute); my 43% is late (5+ min) or cancelled. They measure different things, so my data supports the article rather than confirms it. At a 1-minute cut-off almost every morning train would count as late
- Lead with the punchline: the morning trains aren't worse, the timetable is
- The fair test is a "what if", so say "would be", not "are"
- Fair test weaknesses: 26 minutes is one median applied to every train; it can't fix delays that started before the station; cancellations stay the same
- Median vs mean: the median isn't pulled up by a few 80-minute delays, but it hides them - that's why my main measure is % late or cancelled, which still counts them
- Explaining data cleaning: say how I spotted the problem (counting days each train ran), the numbers, and why I removed one group but merged the other
- The missing train was a 500 error (server side, couldn't fix), not a 403 (access/key problem)

### Next
- Homework: find the six steps of collect.py in the code (list of trains, details per train, delay calculation, saving and skipping, pausing, API key from an environment variable)
- Part 2 around February: after GWR's move to public ownership, plus afternoon Swindon -> Bath trains for my 5pm lecture
- LinkedIn post about the fair test result

## 2026-12-13 (evening) - Delay Repay: the payout function

### What I did
- Started the next stage: a Flask site with four features (leave-by calculator, peak vs off-peak value, Delay Repay counter, and later an ML delay predictor compared honestly against the simple per-train average)
- Looked up GWR's Delay Repay rules (gwr.com):
  - 15-29 min: single 25%, return 12.5%, season 25% of one journey
  - 30-59 min: 50% / 25% / 50%
  - 60-119 min: 100% / 50% / 100%
  - 120+ min: 100% / 100% / 200%
  - claims within 28 days; no compensation for planned engineering works
- Bonus: GWR publishes its claim numbers. The busiest period this year was 28 June - 25 July (221,203 claims), which matches July being my worst evening month
- Started delay_repay.ipynb and wrote payout_percent(arrival_delay, ticket_type) myself
- Tested it on 10, 15, 29, 30, 60 and 130 minutes for single, return and season. All match GWR's table
- Assumption: a cancelled train (blank delay) counts as a 30-minute delay, because the next train is usually 20-30 minutes later

### Bugs I found and fixed
- Used a different name inside the function from the one in the def line
- No case for a single ticket at 120+ minutes, so p_percent never got a value
- Halving for returns also halved the 120+ band (should be 100%, not 50%)
- An else caught every ticket type, not just returns, so singles and seasons got halved too
- A blank (NaN) delay crashed it: every comparison with NaN is False, so no if ran

### What I learned
- Test edge cases (14/15, 29/30) and every ticket type - my tests caught every wrong answer
- Two separate ifs can BOTH run; if/elif/else means only one does
- Code indented under an if only runs when that if is True ("wrapping")
- pd.isna() checks for a blank value; handle blanks first, at the top
- Make it work first with lots of ifs, then tidy it up

### Next
- Load morning_raw.csv and add a payout column with .apply() and a lambda
- Remove the engineering-works days (no compensation for planned works)
- Work out the average payout per train, then "journeys per week -> pounds per term"
- Add a markdown note about the cancellation assumption

## 2026-12-18 - Delay Repay: £ per term

### What I did
- Posted part 2 on LinkedIn (evening + fair test, with fair_test.png and the scatter)
- Used .apply() with a lambda to add a payout column to the morning and evening data
- Removed the one-off and engineering-works trains as there is no compensation for them if delayed
- Used groupby to get average % payout pet train, then turned it into £ per term: % / 100 * price * journeys per week * week 
- Assumptions: £9.50 return, 5 days a week, 12-week term, cancellation = 30 min late
- Made the repay scenarios bar chart (best / any / worst)

### Findings
- Morning = £14.27, evening = £13.89, total = £28.16 a term catching any train
- Best pair (07:32 + 15:13) = £11.17
- Worst pair (11:22 + 21:13) = £57.73
- Worst pair is still only about 10% of £570 spent
- Morning is late more often but pays about the same because Delay Repay starts at 15 min and most morning lateness is a few minutes from the tight timetable
- 21:13 pays more than 18:13 - its delays are longer (more 30+ min ones)
- A return pays half the % of a single (12.5% vs 25%), even though mine costs about 4p more 

### What I learned 
- Expected value: averaging over every journey (including 0s) gives what you'd get back on average
- Which column of GWR's table to use depends on the ticket you bought, not the direction
- Bug: both £ figures were identical because both cells use df. This was fixed by giving each dataset its own name (morning_df and evening_df)
- Check the top of a sorted list - weird values usually mean bad data (one-off trains)
- One-column DataFrame = one colour; plot the column as a Series to colour each bar
- Copy-pasting a chart cell overwrote fair_test.png again - fixed with git restore

## Next 
- Start the flask site

