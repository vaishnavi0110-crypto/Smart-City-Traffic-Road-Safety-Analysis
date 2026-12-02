from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.dml import MSO_THEME_COLOR
from pathlib import Path

ROOT = Path.cwd()
OUT = ROOT / "Smart_City_Traffic_Safety_Analytics_Presentation.pptx"

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

GREEN = RGBColor(7, 91, 57)
ACCENT = RGBColor(22, 134, 83)
LIGHT = RGBColor(232, 245, 237)
DARK = RGBColor(30, 45, 38)
GREY = RGBColor(100, 112, 105)
WHITE = RGBColor(255, 255, 255)
RED = RGBColor(190, 65, 60)

def textbox(slide, x, y, w, h, text, size=18, color=DARK,
            bold=False, align=PP_ALIGN.LEFT):
    shape = slide.shapes.add_textbox(
        Inches(x), Inches(y), Inches(w), Inches(h)
    )
    tf = shape.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.margin_left = Inches(0.08)
    tf.margin_right = Inches(0.08)
    tf.margin_top = Inches(0.04)
    tf.margin_bottom = Inches(0.04)

    for i, line in enumerate(text.split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = line
        p.font.name = "Aptos"
        p.font.size = Pt(size)
        p.font.bold = bold
        p.font.color.rgb = color
        p.space_after = Pt(9)
        p.alignment = align
    return shape

def rect(slide, x, y, w, h, fill, radius=False):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE,
        Inches(x), Inches(y), Inches(w), Inches(h)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill
    shape.line.fill.background()
    return shape

def new_slide(title, number, subtitle=None):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    rect(slide, 0, 0, 13.333, 0.16, ACCENT)
    textbox(slide, 0.55, 0.35, 12.1, 0.55, title, 27, GREEN, True)
    if subtitle:
        textbox(slide, 0.58, 0.95, 12, 0.42, subtitle, 11, GREY)
    rect(slide, 0.55, 7.08, 12.2, 0.015, LIGHT)
    textbox(slide, 0.58, 7.12, 9, 0.22,
            "SMART CITY | TRAFFIC & ROAD SAFETY ANALYTICS",
            8, GREY)
    textbox(slide, 12.0, 7.10, 0.7, 0.25, f"{number:02d}",
            9, GREEN, True, PP_ALIGN.RIGHT)
    return slide

def card(slide, x, y, w, h, heading, body, accent=ACCENT):
    rect(slide, x, y, w, h, LIGHT, True)
    rect(slide, x, y, 0.08, h, accent)
    textbox(slide, x+0.2, y+0.15, w-0.35, 0.35, heading,
            14, GREEN, True)
    textbox(slide, x+0.2, y+0.58, w-0.35, h-0.65, body,
            12, DARK)

def bullets(slide, x, y, w, h, items, size=16):
    textbox(slide, x, y, w, h, "\n".join("•  " + s for s in items),
            size, DARK)

def add_picture_if_exists(slide, path, x, y, w, h):
    p = ROOT / path
    if p.exists():
        slide.shapes.add_picture(
            str(p), Inches(x), Inches(y),
            width=Inches(w), height=Inches(h)
        )
    else:
        textbox(slide, x, y, w, h,
                f"Visual file not found:\n{path}", 12, RED)

# 1. Cover
s = prs.slides.add_slide(prs.slide_layouts[6])
rect(s, 0, 0, 13.333, 7.5, GREEN)
rect(s, 0, 0, 0.22, 7.5, ACCENT)
textbox(s, 0.9, 1.05, 11.5, 0.5,
        "INTERNSHIP PROJECT PRESENTATION", 16, LIGHT, True)
textbox(s, 0.9, 2.0, 11.5, 1.5,
        "SMART CITY\nTRAFFIC & ROAD SAFETY ANALYTICS",
        31, WHITE, True)
textbox(s, 0.95, 4.05, 10.8, 0.9,
        "Accident patterns  •  Traffic characteristics\n"
        "Road risk intelligence  •  Machine Learning  •  Power BI",
        17, LIGHT)
textbox(s, 0.95, 6.25, 11, 0.45,
        "Data Analytics | Chicago, Illinois, USA | December 2026",
        12, WHITE)

# 2. Overview
s = new_slide("Project Overview", 2,
    "Turning public traffic, crash and weather data into road-safety insights")
card(s, 0.65, 1.65, 3.85, 2.0, "01  Understand patterns",
     "Explore when crashes occur, how conditions vary and which roads record higher crash counts.")
card(s, 4.75, 1.65, 3.85, 2.0, "02  Quantify indicators",
     "Build consistent KPIs, road-level screening and descriptive statistical comparisons.")
card(s, 8.85, 1.65, 3.85, 2.0, "03  Communicate findings",
     "Present findings through a Power BI dashboard, visual analysis and a severity-classification experiment.")
textbox(s, 0.8, 4.25, 11.8, 0.4, "PROJECT WORKFLOW", 16, GREEN, True)
textbox(s, 0.85, 4.9, 11.8, 1.0,
        "COLLECT  →  CLEAN  →  VALIDATE  →  ANALYZE  →  MODEL  →  VISUALIZE",
        21, ACCENT, True, PP_ALIGN.CENTER)

# 3. Data sources
s = new_slide("Data Sources & Coverage", 3,
    "Four analysed sources; a shared period is used for aligned daily comparisons")
card(s, 0.65, 1.55, 5.9, 1.65, "Traffic Crashes | City of Chicago",
     "Reported crash time, location, crash type, roadway conditions and injury details.\nHistorical source coverage: March 2013 – November 2026.")
card(s, 6.8, 1.55, 5.9, 1.65, "Average Daily Traffic | City of Chicago",
     "Road-segment traffic observations. Values represent rolling 30-day averages, not live counts or unique citywide trips.")
card(s, 0.65, 3.45, 5.9, 1.65, "Historical Weather | Open-Meteo",
     "Temperature, humidity, precipitation, wind speed and weather code.\nAligned coverage: June 11, 2024 – April 30, 2026.")
card(s, 6.8, 3.45, 5.9, 1.65, "Traffic Tracker Congestion Estimates",
     "Historical segment-level estimated speed and related observations.\nCoverage: June 11, 2024 – April 30, 2026.")
textbox(s, 0.8, 5.55, 11.8, 0.7,
        "COMMON ANALYSIS PERIOD:  June 11, 2024 – April 30, 2026",
        17, GREEN, True, PP_ALIGN.CENTER)

# 4. Data quality
s = new_slide("Data Preparation & Quality", 4,
    "Cleaning, validation and date alignment before analysis")
card(s, 0.65, 1.55, 2.85, 1.45, "CRASH RECORDS",
     "1,117,933 historical records")
card(s, 3.65, 1.55, 2.85, 1.45, "TRAFFIC",
     "1,203,880 segment observations")
card(s, 6.65, 1.55, 2.85, 1.45, "WEATHER",
     "16,536 hourly observations")
card(s, 9.65, 1.55, 2.85, 1.45, "CONGESTION",
     "701,785 segment observations")
bullets(s, 0.85, 3.55, 11.7, 2.4, [
    "Standardized dates, time fields and categorical variables.",
    "Checked missing values, duplicate records and invalid dates.",
    "Created derived features such as crash hour, month, weekday and severity group.",
    "Aligned four sources to the common analysis period.",
    "Created a 689-day combined daily dataset; retained source gaps as missing values."
], 15)
textbox(s, 0.9, 6.25, 11.5, 0.35,
        "Source gaps: traffic counts – 2 dates; congestion estimates – 2 dates.",
        11, RED, True)

# 5. KPIs
s = new_slide("Key Safety Indicators", 5,
    "Headline measures from the cleaned historical Chicago crash dataset")
card(s, 0.65, 1.65, 2.85, 1.55, "TOTAL ACCIDENTS",
     "1,117,933", ACCENT)
card(s, 3.65, 1.65, 2.85, 1.55, "TOTAL INJURIES",
     "225,093", ACCENT)
card(s, 6.65, 1.65, 2.85, 1.55, "FATAL INJURIES",
     "1,261", RED)
card(s, 9.65, 1.65, 2.85, 1.55, "PEAK-HOUR CRASHES",
     "396,001 | 35.42%", ACCENT)
bullets(s, 0.9, 3.75, 11.6, 2.2, [
    "Project-defined peak periods: 7–9 AM and 4–6 PM.",
    "Average posted speed limit: 28.42 mph; this is not measured vehicle speed.",
    "Fatal injury total and records classified with a fatal most-severe-injury category are different measures.",
    "KPI values describe recorded crash data, not exposure-adjusted crash rates."
], 15)

# 6. EDA
s = new_slide("Exploratory Data Analysis", 6,
    "Time-of-day, weekday and weather patterns in historical crash records")
card(s, 0.7, 1.7, 3.8, 1.75, "HOURLY PATTERN",
     "3 PM: highest hourly count (87,097)\n4 AM: lowest hourly count (12,963)")
card(s, 4.75, 1.7, 3.8, 1.75, "WEEKDAY PATTERN",
     "Friday: highest count (180,374)\nSunday: lowest count (140,036)")
card(s, 8.8, 1.7, 3.8, 1.75, "WEATHER CATEGORIES",
     "Clear: 877,633\nRain: 95,184\nSnow: 36,963")
textbox(s, 0.9, 4.2, 11.5, 1.1,
        "Interpretation: These are descriptive patterns from reported crash records. "
        "They do not establish that a particular hour, day or weather condition causes crashes.",
        16, DARK)

# 7. Road concentration
s = new_slide("Road-Level Crash Concentration", 7,
    "High recorded crash counts are screening signals, not exposure-adjusted risk rates")
card(s, 0.7, 1.65, 3.8, 1.65, "WESTERN AVENUE",
     "30,607 recorded crashes")
card(s, 4.75, 1.65, 3.8, 1.65, "PULASKI ROAD",
     "26,712 recorded crashes")
card(s, 8.8, 1.65, 3.8, 1.65, "CICERO AVENUE",
     "25,182 recorded crashes")
bullets(s, 0.9, 3.85, 11.5, 1.8, [
    "Project screening threshold: 90th percentile of street-level crash counts (at least 1,271).",
    "The threshold is project-defined, not an official city risk classification.",
    "Crash counts are not adjusted for traffic exposure, road length or vehicle kilometres travelled."
], 15)

# 8. Congestion
s = new_slide("Traffic & Congestion Analysis", 8,
    "Aligned daily summaries from traffic counts and historical congestion estimates")
card(s, 0.7, 1.65, 3.8, 1.7, "TRAFFIC COUNTS",
     "1,203,880 segment observations\nAverage rolling segment vehicle count: 8,713.37")
card(s, 4.75, 1.65, 3.8, 1.7, "CONGESTION ESTIMATES",
     "701,785 segment records\nAverage estimated segment speed: 24.98 mph")
card(s, 8.8, 1.65, 3.8, 1.7, "DAILY COVERAGE",
     "687 observed dates in each summary\n2 source-gap dates retained as missing")
bullets(s, 0.9, 3.9, 11.5, 1.7, [
    "Traffic counts are rolling 30-day segment averages.",
    "Congestion speed is an estimated segment-level speed, not individual vehicle speed.",
    "No formal capacity-based congestion index was calculated because road capacity and a free-flow baseline were unavailable."
], 14)

# 9. Correlation
s = new_slide("Correlation Analysis", 9,
    "Daily associations with accident counts during the common analysis period")
add_picture_if_exists(s, "reports/correlation_heatmap.png",
                       0.65, 1.5, 6.0, 4.9)
card(s, 6.95, 1.55, 5.6, 1.05, "TEMPERATURE",
     "Pearson r = 0.2731 | Spearman ρ = 0.4154")
card(s, 6.95, 2.8, 5.6, 1.05, "CONGESTION ESTIMATED SPEED",
     "Pearson r = -0.2991 | Spearman ρ = -0.1998")
card(s, 6.95, 4.05, 5.6, 1.05, "TRAFFIC ROLLING COUNT",
     "Pearson r = 0.1362 | Spearman ρ = 0.3821")
textbox(s, 7.05, 5.45, 5.35, 0.75,
        "Associations are not causation. Daily aggregation, seasonality and confounding may influence results.",
        11, RED, True)

# 10. Weekday / weekend
s = new_slide("Weekday vs Weekend Analysis", 10,
    "Daily average crash counts calculated after grouping individual dates")
card(s, 1.0, 1.85, 4.8, 2.0, "WEEKDAYS",
     "493 days\n308.97 average crashes per day")
card(s, 7.0, 1.85, 4.8, 2.0, "WEEKENDS",
     "196 days\n282.10 average crashes per day")
textbox(s, 1.0, 4.45, 11.3, 0.75,
        "Weekday daily average was approximately 9.52% higher than the weekend average.",
        19, GREEN, True, PP_ALIGN.CENTER)
textbox(s, 1.0, 5.4, 11.3, 0.65,
        "Descriptive comparison only; differences may reflect travel exposure, activity patterns and other factors.",
        12, GREY, False, PP_ALIGN.CENTER)

# 11. Severity weekday
s = new_slide("Severity by Weekday", 11,
    "Distribution of recorded injury severity across days of the week")
add_picture_if_exists(s, "reports/severity_by_weekday.png",
                       0.7, 1.5, 6.0, 4.7)
card(s, 7.0, 1.65, 5.5, 1.25, "SUNDAY",
     "Highest fatal-injury share: 0.17% (45 fatal injuries)")
card(s, 7.0, 3.15, 5.5, 1.25, "SATURDAY",
     "Fatal-injury share: 0.13% (37 fatal injuries)")
card(s, 7.0, 4.65, 5.5, 1.25, "FRIDAY",
     "Lowest fatal-injury share: 0.05%")
textbox(s, 7.1, 6.1, 5.2, 0.45,
        "No exposure adjustment; descriptive only.", 11, RED, True)

# 12. K-means
s = new_slide("K-Means Street Segmentation", 12,
    "Exploratory grouping of streets by recorded crash burden")
card(s, 0.7, 1.65, 3.8, 1.55, "STREETS ANALYSED",
     "1,681")
card(s, 4.75, 1.65, 3.8, 1.55, "SELECTED CLUSTERS",
     "2")
card(s, 8.8, 1.65, 3.8, 1.55, "SILHOUETTE SCORE",
     "0.9326 at k = 2")
card(s, 0.85, 3.65, 5.55, 1.65, "CRASH BURDEN GROUP 1",
     "1,645 streets\nAverage crashes: 411.32\nAverage injuries: 74.27")
card(s, 6.85, 3.65, 5.55, 1.65, "CRASH BURDEN GROUP 2",
     "36 streets\nAverage crashes: 12,258.56\nAverage injuries: 2,858.83")
textbox(s, 0.95, 5.8, 11.4, 0.7,
        "Groups are highly imbalanced. They are exploratory crash-burden segments, not official risk categories or exposure-adjusted rates.",
        12, RED, True)

# 13. ML and dashboard
s = new_slide("Machine Learning & Power BI Dashboard", 13,
    "Retrospective severity classification and interactive reporting")
card(s, 0.7, 1.55, 5.8, 1.55, "SEVERE-CLASS RECALL",
     "Baseline model: 0.74%\nBalanced model: 74.07%")
card(s, 6.8, 1.55, 5.8, 1.55, "SEVERE-CLASS PRECISION",
     "Balanced model: 3.95%\nMany predicted severe cases were false positives.", RED)
bullets(s, 0.9, 3.55, 5.6, 1.9, [
    "Retrospective crash-severity classification.",
    "Not a live pre-crash prediction system.",
    "Not operationally ready; precision remains low."
], 13)
bullets(s, 6.95, 3.55, 5.5, 1.9, [
    "Three pages: Traffic & Congestion, Road Safety, and Prediction & Segmentation.",
    "KPI cards, analytical charts and a street-level cluster table.",
    "Interactive slicers for year, road, direction, time period, severity and crash-burden group."
], 13)
textbox(s, 1.0, 6.15, 11.3, 0.45,
        "Dashboard provides historical monitoring and exploratory analysis, not real-time traffic control.",
        12, GREEN, True, PP_ALIGN.CENTER)

# 14. Conclusion
s = new_slide("Recommendations, Limitations & Conclusion", 14,
    "Using historical evidence to support further road-safety investigation")
card(s, 0.7, 1.55, 5.8, 2.0, "RECOMMENDED NEXT STEPS",
     "• Prioritize detailed audits on high-crash corridors.\n"
     "• Align enforcement and awareness with peak periods.\n"
     "• Add vehicle exposure and road-length denominators.\n"
     "• Improve coverage of speed and weather observations.")
card(s, 6.8, 1.55, 5.8, 2.0, "KEY LIMITATIONS",
     "• Weather coverage is limited to the common period.\n"
     "• Posted limits are not observed vehicle speeds.\n"
     "• Traffic counts are rolling segment averages.\n"
     "• Crash counts are not exposure-adjusted rates.")
textbox(s, 0.95, 4.15, 11.4, 0.65,
        "CONCLUSION", 19, GREEN, True, PP_ALIGN.CENTER)
textbox(s, 1.0, 4.9, 11.3, 1.0,
        "The project integrates public datasets, validated analysis, statistical comparisons, "
        "machine-learning experimentation and an interactive Power BI dashboard to make "
        "historical Chicago traffic-safety patterns easier to understand.",
        16, DARK, False, PP_ALIGN.CENTER)
textbox(s, 1.0, 6.25, 11.3, 0.4,
        "THANK YOU  |  QUESTIONS & DISCUSSION",
        17, ACCENT, True, PP_ALIGN.CENTER)

prs.save(OUT)

print("PRESENTATION CREATED SUCCESSFULLY")
print("File:", OUT)
print("Slides:", len(prs.slides))
print("Size:", OUT.stat().st_size, "bytes")

