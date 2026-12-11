# Pandas cheat sheet

Patterns I've used in the train delay project. Each one has a real example from analysis.ipynb.
Under each one, write what it does **in your own words** - that's the part that makes it stick.

---

## Load a CSV
```python
df = pd.read_csv("morning_raw.csv")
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

# Things that tripped me up
- `name 'x' is not defined`: the notebook restarted, so click **Run All**
- Code must come **before** the code that uses it
- Numbers, not text: `930`, not `"930"` or `0930`
- Only the last line of a cell is shown; use `print()` for more
