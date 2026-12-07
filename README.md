# CSE163Project
Your README.md should include:

You should write instructions for us to run your project to reproduce your
results. Tell us which Python modules to run to get your results and anything
else we need to do to run them.
If there is anything we need to do to set up your project, like install
libraries or how to download your data (if you did not submit it), give us
instructions for how to do so.
Anything else we need to know about running your project!


To reproduce results for Research Question 1:
Run Cost_living_nums.py



## Research Question 2: Undergraduate Employment Trends

### Required Libraries
- pandas
- matplotlib
- math (built into Python)

### Files
- tabn503.40.csv: Undergraduate employment dataset.
- employment_analysis_clean.py: Cleans and analyzes
  employment data and generates graphs.
- test_employment_analysis.py: Tests the functions
  and calculations.
- employment_rates.png: Employment rates graph.
- working_hours.png: Weekly working hours graph.

### Reproducing Results

Make sure all files are in the same directory.

Install pandas and matplotlib if needed:

    pip install pandas matplotlib

To reproduce the results for Research Question 2:

    python employment_analysis_clean.py

To run the tests:

    python test_employment_analysis.py

The program generates two graphs and displays
descriptive statistics, statistical test results,
and changes in employment and working hours.
