# 15 areas reported at least 1,000 long musculoskeletal waits in each of three months

Prepared for Flok Health by Rounak Das, 16 December 2026

32 areas had complete adult community figures from August to October 2026. In West and North London, the count above 18 weeks never fell below 7,090. North East and North Cumbria and Central East came next on the same measure. The figures show where to ask for a separate count of back pain referrals.

## Data and checks

Pulled on 16 December 2026.

- [August 2026](https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2026/10/Community-health-services-waiting-lists-2026-27-August.xlsx)
- [September 2026](https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2026/11/Community-health-services-waiting-lists-2026-27-September.xlsx)
- [October 2026](https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2026/12/Community-health-services-waiting-lists-2026-27-October.xlsx)
- [NHS England · releases](https://www.england.nhs.uk/statistics/statistical-work-areas/community-health-services-waiting-lists/)

Use NHS England community waiting lists for adult musculoskeletal services. Add the three bands from 127 days onwards (tables 4f–h). Require all eight bands to sum to the total in table 4 in each month and exclude incomplete areas. A thousand waits is a descriptive threshold.

Highest three-month minimum first, then October count and area code. This rewards persistence across months.

These counts include many conditions besides back pain. The same wait can appear in several months. Do not add the monthly figures or infer eligibility, previously commissioned services or waits a new service would remove.

## Reproduce the analysis

Use Python 3.12 and curl. In a new virtual environment run the following commands in this directory.

```sh
python -m pip install openpyxl==3.1.5
python analyse.py
python render.py
```

The first command installs the spreadsheet reader used for workbook sources. The analysis downloads public data into a local .cache directory. Use a fresh directory to check for source revisions. It writes data.csv, analysis.json and quality-report.txt, including ten rows sampled with seed 161226. The second script builds index.html. Open it directly in a browser. Data are embedded in the page and search works locally.

The published text reflects the dated extract. Check the findings, order and suggested follow-up questions before using a later release. Original data rights remain with the respective publishers.
