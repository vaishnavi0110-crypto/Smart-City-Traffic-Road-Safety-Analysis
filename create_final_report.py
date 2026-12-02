from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.section import WD_SECTION
from pathlib import Path

OUT = Path("Smart_City_Traffic_Safety_Analysis_Final_Report.docx")

doc = Document()
section = doc.sections[0]
section.top_margin = Inches(0.65)
section.bottom_margin = Inches(0.65)
section.left_margin = Inches(0.75)
section.right_margin = Inches(0.75)

GREEN = "075B39"
LIGHT = "E8F5ED"

styles = doc.styles
styles["Normal"].font.name = "Aptos"
styles["Normal"].font.size = Pt(9)
styles["Normal"].paragraph_format.space_after = Pt(5)

for name in ["Title", "Heading 1", "Heading 2"]:
    styles[name].font.name = "Aptos Display"

styles["Title"].font.size = Pt(25)
styles["Title"].font.bold = True
styles["Title"].font.color.rgb = RGBColor(7, 91, 57)
styles["Heading 1"].font.size = Pt(15)
styles["Heading 1"].font.bold = True
styles["Heading 1"].font.color.rgb = RGBColor(7, 91, 57)
styles["Heading 2"].font.size = Pt(11)
styles["Heading 2"].font.color.rgb = RGBColor(22, 134, 83)

def shade(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    tcPr.append(shd)

def set_cell_text(cell, value, bold=False, color=None):
    cell.text = str(value)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    for p in cell.paragraphs:
        for r in p.runs:
            r.font.name = "Aptos"
            r.font.size = Pt(8)
            r.bold = bold
            if color:
                r.font.color.rgb = RGBColor.from_string(color)

def table(headers, rows):
    t = doc.add_table(rows=1, cols=len(headers))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.style = "Table Grid"
    for i, h in enumerate(headers):
        set_cell_text(t.rows[0].cells[i], h, True, "FFFFFF")
        shade(t.rows[0].cells[i], GREEN)
    for row in rows:
        cells = t.add_row().cells
        for i, value in enumerate(row):
            set_cell_text(cells[i], value)
    doc.add_paragraph()
    return t

def bullet(text):
    doc.add_paragraph(text, style="List Bullet")

def numbered(text):
    doc.add_paragraph(text, style="List Number")

def note(text):
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.italic = True
    r.font.color.rgb = RGBColor(90, 90, 90)

# Header and footer
header = section.header.paragraphs[0]
header.text = "SMART CITY | TRAFFIC & ROAD SAFETY ANALYTICS"
header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
for r in header.runs:
    r.font.size = Pt(8)
    r.font.color.rgb = RGBColor(22, 134, 83)

footer = section.footer.paragraphs[0]
footer.text = "Smart City Traffic & Road Safety Analytics | Project Report"
footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
for r in footer.runs:
    r.font.size = Pt(8)
    r.font.color.rgb = RGBColor(100, 100, 100)

# Cover
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(65)
r = p.add_run("SMART CITY")
r.bold = True
r.font.size = Pt(30)
r.font.color.rgb = RGBColor(7, 91, 57)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("TRAFFIC CONGESTION & ROAD SAFETY ANALYSIS")
r.bold = True
r.font.size = Pt(18)
r.font.color.rgb = RGBColor(22, 134, 83)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.add_run("\nFINAL PROJECT REPORT\n").bold = True
p.add_run("Chicago, Illinois, USA\n")
p.add_run("Data analysis, machine learning and interactive dashboard")

doc.add_paragraph("\n")
table(
    ["Project information", "Details"],
    [
        ["Project", "Smart City Traffic Congestion & Road Safety Analysis"],
        ["Study location", "Chicago, Illinois, USA"],
        ["Common analysis period", "June 11, 2024 – April 30, 2026"],
        ["Primary outputs", "Python analysis, Jupyter Notebook, Power BI dashboard, report and presentation"],
        ["Project status", "Completed analysis with documented data and model limitations"],
    ],
)
doc.add_page_break()

# Executive summary
doc.add_heading("EXECUTIVE SUMMARY", 1)
doc.add_paragraph(
    "This project analyses Chicago traffic crashes, average daily traffic counts, "
    "historical weather and traffic-tracker congestion estimates. The objective is "
    "to identify temporal crash patterns, examine road-level crash burden, explore "
    "relationships between daily conditions and accidents, and communicate findings "
    "through an interactive Power BI dashboard."
)
doc.add_paragraph(
    "The crash dataset contains 1,117,933 records across its available historical "
    "period. For cross-dataset daily analysis, the four sources were aligned to "
    "June 11, 2024 through April 30, 2026. The aligned crash dataset contains "
    "207,615 records. Separate daily summaries were created because the datasets "
    "have different levels of detail."
)
table(
    ["Headline measure", "Result"],
    [
        ["All-period crash records", "1,117,933"],
        ["All-period total injuries", "225,093"],
        ["All-period fatal injuries", "1,261"],
        ["Aligned-period crash records", "207,615"],
        ["Aligned-period injuries", "47,516"],
        ["Aligned-period fatal injuries", "199"],
        ["Congestion source records downloaded", "701,785"],
        ["Combined daily analysis rows", "689"],
    ],
)
note(
    "Counts refer to the supplied datasets and defined analysis periods. "
    "They are not exposure-adjusted crash rates."
)

# 1-16 assignment sections
doc.add_heading("1. PROJECT DESCRIPTION", 1)
doc.add_paragraph(
    "The project is a data analytics study of urban traffic congestion and road "
    "safety in Chicago. It combines public crash, traffic-count, weather and "
    "congestion-estimate data to investigate patterns and present findings using "
    "Python, machine learning experiments and Power BI."
)

doc.add_heading("2. PROBLEM STATEMENT", 1)
doc.add_paragraph(
    "Urban authorities need evidence to understand where and when traffic crashes "
    "occur, how crash severity varies, and whether daily weather, traffic indicators "
    "or estimated congestion speeds are associated with crash counts. The project "
    "addresses the challenge of analysing multiple datasets with different time "
    "ranges, granularities and measurement definitions without treating proxies "
    "as direct measurements."
)

doc.add_heading("3. TASKS AND DELIVERABLES", 1)
for x in [
    "Collect and inspect public Chicago crash, traffic-count and congestion data, together with historical weather data.",
    "Clean and validate the datasets, inspect missing values and align the common study period.",
    "Create daily summaries and a combined date-level analytical dataset.",
    "Perform temporal, weather, road-level, weekday/weekend and injury-severity analysis.",
    "Calculate descriptive KPIs and perform correlation analysis.",
    "Experiment with crash-severity classification and K-Means street-level segmentation.",
    "Build an interactive Power BI dashboard and prepare a Jupyter Notebook, report and presentation.",
]:
    bullet(x)

doc.add_heading("4. PROJECT OBJECTIVES", 1)
for x in [
    "Measure crash, injury and fatal-injury counts.",
    "Identify hourly, weekday, monthly and weather-category patterns.",
    "Identify streets with high recorded crash counts.",
    "Explore associations between daily crashes and weather, traffic-count indicators and estimated congestion speed.",
    "Explore crash-severity classification while evaluating class imbalance and false positives.",
    "Group streets into descriptive crash-burden segments using K-Means.",
    "Present results in an accessible interactive dashboard.",
]:
    bullet(x)

doc.add_heading("5. PROJECT SCOPE", 1)
doc.add_paragraph(
    "The geographical scope is Chicago, Illinois, USA. The crash source spans "
    "March 2013 to November 2026 in the downloaded snapshot. Weather, traffic-count "
    "and congestion comparisons use the common period June 11, 2024 to April 30, 2026. "
    "The project is retrospective and exploratory; it is not a live traffic control "
    "system or a validated operational crash prediction service."
)
doc.add_paragraph(
    "The supplementary street-network file transportation_20261201.csv was "
    "collected but was not used in the final analysis or dashboard."
)

doc.add_heading("6. AUDIENCE AND STAKEHOLDERS", 1)
for x in [
    "City traffic and transportation departments.",
    "Road safety planners and urban infrastructure teams.",
    "Traffic operations and congestion-monitoring teams.",
    "Data analysts and data science learners.",
    "Public-sector decision-makers and researchers.",
]:
    bullet(x)

doc.add_heading("7. DATA NEEDS AND FEATURE LIST", 1)
table(
    ["Dataset", "Source / coverage", "Key fields and use"],
    [
        ["Chicago Traffic Crashes", "City of Chicago Data Portal; March 2013–November 2026 snapshot", "Crash date/time, location, street, crash type, weather/lighting/road conditions, injuries and severity."],
        ["Average Daily Traffic Counts", "City of Chicago Data Portal; common period used", "Road segment, date, direction and vehicle count. Count is a rolling 30-day segment average."],
        ["Historical Weather", "Open-Meteo; June 11, 2024–April 30, 2026", "Temperature, humidity, precipitation, wind speed and weather code."],
        ["Traffic Tracker Congestion", "City of Chicago Data Portal, dataset 4g9f-3jbs; June 11, 2024–April 30, 2026", "Segment, street, direction, estimated speed, bus/message counts and observation count."],
    ],
)
doc.add_paragraph(
    "The congestion download contains 701,785 records across monthly files. "
    "The combined daily dataset has 689 calendar-date rows and 20 columns. "
    "It is an outer date-level combination of separately aggregated datasets, "
    "not a row-level join of individual crashes to individual road segments."
)

doc.add_heading("8. METRICS AND KEY PERFORMANCE INDICATORS", 1)
table(
    ["Metric", "Value", "Interpretation"],
    [
        ["Total crashes", "1,117,933", "All-period crash records in the downloaded crash dataset."],
        ["Total injuries", "225,093", "Sum of reported total injuries."],
        ["Fatal injuries", "1,261", "Sum of INJURIES_FATAL; distinct from records whose most severe injury category is FATAL."],
        ["Peak-hour crashes", "396,001", "Crashes in defined peak periods; 35.42% of crash records."],
        ["Average posted speed limit", "28.42 mph", "Posted limit, not measured vehicle speed."],
        ["Missing crash coordinates", "8,796", "Records without usable latitude/longitude."],
        ["Street screening threshold", "1,271 crashes", "Project-defined 90th percentile crash-count threshold; not an official risk category."],
    ],
)
doc.add_paragraph(
    "Top streets by recorded crash count include Western Ave (30,607), Pulaski Rd "
    "(26,712), Cicero Ave (25,182), Ashland Ave (24,209) and Halsted St (21,272)."
)

doc.add_heading("9. ANALYTICAL APPROACH", 1)
doc.add_heading("9.1 Data preparation and validation", 2)
doc.add_paragraph(
    "The project inspected schemas, cleaned crash, weather and traffic data, "
    "validated source files, checked date coverage and missing dates, and generated "
    "aligned datasets. Daily summaries were built separately for crashes, weather, "
    "traffic counts and congestion estimates. The combined dataset uses an outer "
    "join by date to preserve source gaps."
)
doc.add_heading("9.2 Temporal and descriptive analysis", 2)
for x in [
    "Hourly crash analysis: highest count at 3 PM (87,097) and lowest at 4 AM (12,963) in the all-period hourly analysis.",
    "Day-of-week analysis: Friday had the highest all-period count (180,374); Sunday had the lowest (140,036).",
    "Weather-category analysis: clear conditions had the largest count (877,633), followed by other (106,337), rain (95,184), snow (36,963), fog (1,630) and wind (186).",
    "Peak-hour analysis: 7–9 AM and 4–6 PM were treated as peak periods.",
    "Road-level analysis ranked streets by recorded crash counts and applied a project-defined 90th percentile screening threshold.",
]:
    bullet(x)

doc.add_heading("9.3 Common-period daily analysis", 2)
doc.add_paragraph(
    "The common period contains 689 calendar days. The aligned crash dataset has "
    "207,615 records and the daily crash summary reports 47,516 injuries and "
    "199 fatal injuries. Weather has 689 daily summaries. Traffic and congestion "
    "have 687 observed dates each. The combined dataset preserves the two missing "
    "dates for each of those sources as missing values rather than zero."
)
doc.add_paragraph(
    "The original congestion source has no observations for January 19 and 20, 2025. "
    "The original traffic-count source has no observations for September 27 and "
    "October 20, 2025. These are source gaps, not dates inferred to have zero traffic."
)

doc.add_heading("9.4 Weekday versus weekend", 2)
table(
    ["Day group", "Observed days", "Average daily crashes"],
    [
        ["Weekdays", "493", "308.97"],
        ["Weekends", "196", "282.10"],
    ],
)
doc.add_paragraph(
    "The weekday daily average was approximately 9.52% higher than the weekend "
    "average. This is descriptive and does not establish that the day type causes "
    "the difference."
)

doc.add_heading("9.5 Correlation analysis", 2)
table(
    ["Daily variable compared with accidents", "Pearson r", "Pearson p-value", "Interpretation"],
    [
        ["Temperature", "0.2731", "<0.000001", "Positive association"],
        ["Humidity", "-0.0063", "0.868", "Not statistically significant"],
        ["Precipitation", "0.1091", "0.004132", "Weak positive association"],
        ["Wind speed", "0.0479", "0.209", "Not statistically significant"],
        ["Average rolling segment vehicle count", "0.1362", "0.000344", "Weak positive association"],
        ["Average estimated congestion speed", "-0.2991", "<0.000001", "Negative association"],
    ],
)
doc.add_paragraph(
    "Traffic and congestion correlations use 687 observed dates; weather comparisons "
    "use 689 dates. Spearman correlations were also calculated. Results are "
    "associations, not evidence of causation. Seasonality, weekday patterns, "
    "confounding and multiple comparisons may affect the results."
)

doc.add_heading("9.6 Crash severity by weekday", 2)
doc.add_paragraph(
    "In the aligned crash records, Sunday had the highest fatal-injury share "
    "(approximately 0.17%) and Saturday approximately 0.13%; Friday had the lowest "
    "share at approximately 0.05%. These are descriptive proportions of recorded "
    "crashes, not exposure-adjusted risk rates. The analysis does not show that "
    "weekends are inherently more dangerous."
)

doc.add_heading("9.7 K-Means street segmentation", 2)
table(
    ["Cluster", "Street count", "Average crashes", "Average injuries", "Average fatalities"],
    [
        ["Crash Burden Group 1", "1,645", "411.32", "74.27", "0.38"],
        ["Crash Burden Group 2", "36", "12,258.56", "2,858.83", "17.89"],
    ],
)
doc.add_paragraph(
    "Two clusters were selected from the tested range. The k=2 silhouette score "
    "was 0.9326. The groups are highly imbalanced and describe differences in "
    "recorded crash burden; they are not official safety ratings or exposure-adjusted "
    "risk categories."
)

doc.add_heading("9.8 Machine learning experiment", 2)
doc.add_paragraph(
    "A retrospective crash-severity classification experiment used a balanced-prior "
    "Naive Bayes model. The target was SEVERITY_GROUP, derived from recorded crash "
    "severity. It classifies recorded crash outcomes; it is not a pre-crash warning "
    "model or a live prediction system."
)
table(
    ["Class", "Precision", "Recall", "F1-score"],
    [
        ["NON-SEVERE", "0.9936", "0.6907", "0.8149"],
        ["SEVERE", "0.0395", "0.7407", "0.0750"],
    ],
)
doc.add_paragraph(
    "Overall accuracy was 0.6915. Severe-class recall improved to 74.07%, but "
    "severe precision was only 3.95%, indicating many false-positive severe "
    "predictions. FIRST_CRASH_TYPE is recorded after the crash and would not be "
    "available for a genuine pre-crash prediction. The model is experimental and "
    "not operationally ready."
)

doc.add_heading("10. TOOLS AND TECHNOLOGY STACK", 1)
table(
    ["Tool / technology", "Purpose"],
    [
        ["Python", "Data cleaning, validation, aggregation and analysis."],
        ["Pandas and NumPy", "Tabular data processing and numerical calculations."],
        ["Matplotlib", "Analytical visualisations and exported figures."],
        ["Scikit-learn / custom NumPy K-Means", "Machine-learning experiment and clustering; custom K-Means was used where the scikit-learn environment was blocked."],
        ["Jupyter Notebook", "Reproducible analysis and documentation."],
        ["Power BI Desktop", "Interactive dashboard, KPIs, charts, slicers and map."],
        ["PowerShell", "Project environment and script execution."],
    ],
)

doc.add_heading("11. DASHBOARD LAYOUT", 1)
doc.add_heading("Page 1 – Traffic and Road Safety Overview", 2)
for x in [
    "KPI cards: total accidents, total injuries, fatal injuries and peak-hour accidents.",
    "Hourly accident trend.",
    "Accidents by weather condition.",
    "Monthly accident trend.",
    "Top 10 high-crash roads.",
    "Road risk-level distribution using the project-defined 90th percentile screening threshold.",
    "Year and month slicers.",
]:
    bullet(x)
doc.add_heading("Page 2 – Chicago Accident Hotspot Map", 2)
for x in [
    "Geographical map showing available crash coordinates.",
    "Total accident and missing-coordinate KPI cards.",
    "Year and month slicers.",
]:
    bullet(x)
note(
    "Map coverage is limited to records with usable coordinates. Missing-coordinate "
    "records cannot be displayed as geographic points."
)

doc.add_heading("12. PROJECT DELIVERABLES", 1)
for x in [
    "Smart_City_Traffic_Safety_Analysis.ipynb – analysis notebook.",
    "Smart_City_Traffic_Safety_Dashboard.pbix – interactive Power BI dashboard.",
    "Smart_City_Traffic_Safety_Analysis_Final_Report.docx – this final report.",
    "Smart_City_Traffic_Safety_Analytics_Presentation.pptx – project presentation.",
    "cleaned_traffic_safety_data.csv and traffic_safety_kpis.csv – prepared data and KPI output.",
    "data/processed/aligned/ – aligned datasets, daily summaries and correlation outputs.",
    "reports/ – model results, confusion matrix, correlation heatmap, severity visualisation and project summary.",
    "src/ – Python scripts used for inspection, cleaning, validation and analysis.",
    "raw_dataset_sources.txt – source register and data notes.",
]:
    bullet(x)

doc.add_heading("13. SUCCESS METRICS", 1)
for x in [
    "Four analysed source datasets documented and their common period aligned.",
    "Source gaps and missing values identified rather than silently converted to zero.",
    "Daily combined dataset validated: 689 rows, 689 unique dates, no duplicate dates and no invalid dates.",
    "Descriptive KPIs and temporal/road-level analyses generated.",
    "Correlation, severity-by-weekday and clustering analyses completed with limitations documented.",
    "Power BI dashboard includes two pages, KPI cards, charts, slicers and an accident map.",
    "Machine-learning results evaluated using class-level precision, recall and F1 rather than accuracy alone.",
]:
    bullet(x)

doc.add_heading("14. RISKS, ASSUMPTIONS AND LIMITATIONS", 1)
for x in [
    "Traffic counts are rolling 30-day average counts per road segment, not instantaneous counts or unique citywide trips.",
    "Posted speed limit is not actual vehicle speed.",
    "Congestion speed is an estimated segment speed, not the speed of each individual vehicle.",
    "No road-capacity field was available; therefore a formal capacity-based congestion index was not calculated.",
    "Crash counts are not crash rates because reliable exposure denominators are not available for every road.",
    "Weather comparisons are limited to the overlapping period; the crash dataset has a longer historical range.",
    "Two congestion dates and two traffic-count dates have no source observations in the common period. Missing values were retained.",
    "Some crash records have missing coordinates and cannot appear on the map.",
    "Correlation results are observational and do not establish causation; seasonality and confounding may influence results.",
    "The K-Means clusters use recorded crash burden and are not official risk classifications.",
    "The severity model has low severe-class precision and is not suitable for operational deployment.",
    "The transportation street-network file was collected but not used in final analysis.",
    "Source portal licence and reuse conditions should be reviewed before redistribution.",
]:
    bullet(x)

doc.add_heading("15. EVALUATION SCHEME – 50 MARKS", 1)
table(
    ["Evaluation area", "Marks"],
    [
        ["Problem understanding and objectives", "5"],
        ["Data collection, preparation and validation", "10"],
        ["Exploratory and statistical analysis", "10"],
        ["Machine learning and analytical interpretation", "10"],
        ["Dashboard design and interactivity", "10"],
        ["Documentation and presentation", "5"],
        ["Total", "50"],
    ],
)
note(
    "This table records the 50-mark evaluation structure used for project review. "
    "Actual marks must be assigned by the evaluator."
)

doc.add_heading("16. SUBMISSION GUIDELINES", 1)
for x in [
    "Submit the final report, project presentation, Jupyter Notebook and Power BI PBIX file.",
    "Include the source register and relevant processed outputs.",
    "Keep raw datasets and source references available for traceability, subject to source terms.",
    "Ensure the notebook can be opened in the intended Python environment and that the dashboard opens in Power BI Desktop.",
    "Do not describe estimated speeds, rolling traffic counts or crash counts as direct measurements of individual vehicle speed, real-time traffic or exposure-adjusted risk.",
    "Clearly disclose missing source dates, model limitations and the retrospective nature of the analysis.",
]:
    bullet(x)

doc.add_heading("CONCLUSION", 1)
doc.add_paragraph(
    "The project brings together public crash, traffic-count, weather and congestion "
    "data to describe Chicago traffic-safety patterns. It delivers validated data "
    "preparation, descriptive and statistical analyses, experimental machine-learning "
    "results, street-level crash-burden segmentation and an interactive Power BI "
    "dashboard. The findings can support exploratory discussion and prioritisation "
    "of further investigation, but should not be interpreted as causal evidence, "
    "official road-risk ratings or a deployable prediction system."
)

doc.add_heading("DATA SOURCE REFERENCES", 1)
for x in [
    "City of Chicago – Traffic Crashes: https://data.cityofchicago.org/d/85ca-t3if",
    "City of Chicago – Average Daily Traffic Counts: https://data.cityofchicago.org/d/gc7y-n4xa",
    "City of Chicago – Traffic Tracker Historical Congestion Estimates by Segment: https://data.cityofchicago.org/d/4g9f-3jbs",
    "Open-Meteo Historical Weather API: https://archive-api.open-meteo.com/",
]:
    bullet(x)

doc.save(OUT)
print(f"REPORT CREATED: {OUT.resolve()}")
print(f"FILE SIZE: {OUT.stat().st_size:,} bytes")
