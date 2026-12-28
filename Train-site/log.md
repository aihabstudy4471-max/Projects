# Train site - development log

## 2026-12-21 - Homepage and first Flask app

### What I did
- Learned HTML basics on Scrimba (up to lists)
- Built the homepage in plain HTML: intro, timetable section with fair_test.png,
  key numbers, best and worst trains
- Installed Flask and got Hello World running
- Moved the homepage into templates/ and the chart into static/, served with render_template
- Added routes and placeholder pages for /trains, /delay-repay and /methodology

### Problems I fixed
- 'flask' not recognised -> python -m flask --app app run --debug
- SyntaxError: needed a comma in "from flask import Flask, render_template"
- AssertionError: two functions called delay_repay - each route needs its own function name
- Links not showing - Live Server didn't refresh (Ctrl+F5)

### What I learned
- A route connects a web address to a Python function; what it returns is the page
- templates/ for HTML, static/ for images (src="/static/...")
- With Flask, links use the route (/trains), not the filename
- Read the top of an error page, not the long traceback

### Next
- Template inheritance: base.html with a shared header, nav and footer

### 2026-12-28 - Created base.html

### What I learned 
- View templates though Flask, not Go Live;
- Anything inside {% block %} in the base gets replaced.