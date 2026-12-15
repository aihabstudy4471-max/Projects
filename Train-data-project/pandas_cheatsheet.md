# Pandas cheat sheet

Patterns I've used in the train delay project, with real examples from morning.ipynb, evening.ipynb and delay_repay.ipynb.
Under each one, write what it does **in your own words** - that's the part that makes it stick.

---

## Imports (top of every notebook)
```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
```
My notes:

## Load a CSV
```python
df = pd.read_csv("morning_raw.csv")      # or "evening_raw.csv"
```
My notes:

## Look at the data
```python
df.head()          # first 5 rows
len(df)            # number of rows (trains)
df.isna().sum()    # blanks in each column
```
My notes:

## Pick a column
```python
df["arr_delay_mins"]
```
My notes:

## Make a new column
```python
df["late"] = df["arr_delay_mins"] >= 5            # True/False from a comparison
df["cancelled"] = df["arr_delay_mins"].isna()     # True where blank
df["late_or_cancelled"] = df["late"] | df["cancelled"]   # | means "or"
```
My notes:

## Keep only some rows (filter)
```python
late_trains = df[df["late"]]                      # rows where late is True
df[df["arr_delay_mins"] >= 30]                    # condition goes INSIDE the outer brackets
df[df["planned_dep"] == 1000]                     # one specific train time
```
My notes:

## Percentage of True values
```python
df["late"].mean()                        # 0.25 = 25%
round(df["late"].mean() * 100, 1)        # 25.2
```
My notes:

## groupby
```python
df.groupby("service")["late_or_cancelled"].mean()
df.groupby("service")["late_or_cancelled"].agg(["mean", "count"])
```
My notes:

## Dates to weekdays
```python
df["weekday"] = pd.to_datetime(df["date"]).dt.day_name()
```
My notes:

## Put rows in a set order
```python
by_day = by_day.reindex(["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"])
```
My notes:

## Swap values using a dictionary
```python
retimed = {1000: 958, 1026: 1023}
df["service"] = df["planned_dep"].replace(retimed)
```
My notes:

## Sort numbers into bands
```python
df["fare_band"] = pd.cut(
    df["service"],
    bins=[0, 930, 1000, 2400],
    labels=["peak", "in-between", "off-peak"],
    right=False
)
```
My notes:

## Count each value
```python
df["mins_lost"].value_counts().sort_index()      # how many of each value, in order
df["planned_journey"].describe()                 # count, mean, min, max, median (50%)
```
My notes:

## Several columns at once (double brackets)
```python
df.groupby("service")[["planned_journey", "mins_lost"]].median()
```
My notes:

## Turn the index back into a normal column
```python
per_train = df.groupby("service")[["planned_journey", "mins_lost"]].median().reset_index()
```
My notes:

## Time like 923 into minutes since midnight
```python
t = df["planned_dep"]
df["dep_mins"] = (t // 100) * 60 + t % 100     # // = whole division, % = remainder
```
My notes:

## Remove rows that are in a list (~ means "not")
```python
df = df[~df["planned_dep"].isin([2028, 2119, 2108])]
```
My notes:

## Make a table by hand
```python
fair = pd.DataFrame(
    {"Real timetable": [42.9, 33.3], "Honest 26-min timetable": [26.7, 32.4]},
    index=["Morning", "Evening"],
)
```
My notes:

## Save a table and load it in another notebook
```python
per_train.to_csv("morning_per_train.csv", index=False)   # in morning.ipynb
morning_train = pd.read_csv("morning_per_train.csv")      # in evening.ipynb
```
My notes:

---

# Python (functions)

## Write your own function
```python
def payout_percent(arrival_delay, ticket_type):
    if pd.isna(arrival_delay):       # deal with blanks FIRST
        arrival_delay = 30
    if arrival_delay < 15:
        p_percent = 0
    elif ...
    return p_percent
```
My notes:

## Test a function on edge cases
```python
for d in [10, 15, 29, 30, 60, 130]:
    print(d, payout_percent(d, "Single"), payout_percent(d, "Return"))
```
My notes:

## Run a function on every value in a column
```python
df["repay_return"] = df["arr_delay_mins"].apply(lambda d: payout_percent(d, "Return"))
# lambda d: ...  = "for each value, call it d, then do this"
```
My notes:

---

# Charts (seaborn + matplotlib)

## Bar chart, titled and saved
```python
plt.figure(figsize=(14, 6))
sns.barplot(x=by_day.index, y=by_day_pct)
plt.title("...")
plt.xlabel("...")
plt.ylabel("...")
plt.savefig("late_by_day.png", dpi=150, bbox_inches="tight")   # BEFORE plt.show()
plt.show()
```
My notes:

## Colour specific bars
```python
colours = {t: "grey" for t in times}
colours["07:32"] = "green"
sns.barplot(x=times, y=by_train_pct, hue=times, palette=colours, legend=False)
```
My notes:

## Times as 07:32 instead of 732
```python
times = by_train.index.astype(str).str.zfill(4)
times = times.str[:2] + ":" + times.str[2:]
```
My notes:

---

## Stacked bar chart from a table
```python
where_lost.plot(kind="bar", stacked=True, figsize=(14, 6), rot=0)
```
My notes:

## Scatter chart (seaborn needs data=)
```python
sns.scatterplot(data=per_train, x="planned_journey", y="mins_lost")
```
My notes:

## Draw a line, add a label and a legend
```python
plt.plot([22, 29], [4, -3], linestyle="--", label="Actual journey ≈ 26 min")   # x list, y list
plt.text(28.2, -1, "07:32")                                                    # x, y, text
plt.legend()                                                                   # uses each label=
```
My notes:

## Line chart over time
```python
plt.plot(by_month.index.astype(str), by_month * 100, marker="o", label="Evening")
```
My notes:

## Heatmap
```python
grid = df.pivot_table(index="service", columns="weekday", values="late_or_cancelled", aggfunc="mean")
sns.heatmap(grid * 100, annot=True, fmt=".0f", cmap="Reds")
```
My notes:

---

# Things that tripped me up
- `name 'x' is not defined`: the notebook restarted, so click **Run All**
- Code must come **before** the code that uses it
- Numbers, not text: `930`, not `"930"` or `0930`
- Only the last line of a cell is shown; use `print()` for more
- `plt.plot(x=..., y=...)` doesn't work; give the lists in order: `plt.plot(x_list, y_list)`
- `plt.legend(["a", "b"])` relabels in drawing order; use `label=` on each line, then `plt.legend()`
- A colour dictionary needs an `else`, or some bars get no colour and it crashes
- `in` checks a list, `==` checks one value
- Copying a chart cell: change the title, labels AND the savefig filename, or you overwrite the old chart
- Any comparison with a blank (NaN) is False, so check `pd.isna()` first
- Two separate `if`s can both run; `if` / `elif` / `else` means only one does
