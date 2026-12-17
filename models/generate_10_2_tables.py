import csv
from pathlib import Path

MONTHS = 24

def data_revenue_month(m):
    insights = 0.0
    if m >= 8:
        insights += 500 * min(max(m - 7, 0) // 2 + 1, 8)
    if m >= 12:
        insights += 800 * min((m - 11) // 3, 4)
    api = 0.0
    if m >= 9:
        api += 350 * min(max(m - 8, 0) // 2 + 1, 5)
    if m >= 14:
        api += 600 * min((m - 13) // 2, 4)
    reports = 0.0
    if m >= 10:
        reports += 800
    if m >= 15:
        reports += 400
    if m >= 20:
        reports += 600
    return round(insights + api + reports, 2)

def build_data_projection():
    rows = []
    total = 0.0
    for m in range(1, MONTHS + 1):
        rev = data_revenue_month(m)
        infra = round(rev * 0.19 + (150 if rev > 0 else 0), 2)
        gross = round(rev - infra, 2)
        gm = round(gross / rev, 3) if rev > 0 else 0.0
        total += rev
        rows.append({
            "month": m,
            "data_revenue_usd": rev,
            "infra_cost_usd": infra,
            "gross_profit_usd": gross,
            "gross_margin": gm,
            "cumulative_data_revenue_usd": round(total, 2),
        })
    return rows

def write_csv(path, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

def write_aarrr(path):
    rows = [
        {"stage": "Acquisition", "channel_or_metric": "Content/SEO", "assumption": "CPL $120, conv 2.5%", "target_or_budget": "$2,500/mo", "kpi": "MQL/mo"},
        {"stage": "Acquisition", "channel_or_metric": "LinkedIn Ads", "assumption": "CPL $180, conv 1.8%", "target_or_budget": "$3,000/mo", "kpi": "SQL/mo"},
        {"stage": "Acquisition", "channel_or_metric": "Outbound SDR/AE", "assumption": "20 meetings/mo, 4% close", "target_or_budget": "$6,000/mo", "kpi": "Meetings/mo"},
        {"stage": "Acquisition", "channel_or_metric": "Partners/Installers", "assumption": "6% close, rev share 15%", "target_or_budget": "$2,000/mo", "kpi": "Partner deals"},
        {"stage": "Acquisition", "channel_or_metric": "Events", "assumption": "Smart City Expo", "target_or_budget": "$1,500/mo", "kpi": "Leads"},
        {"stage": "Acquisition", "channel_or_metric": "Referral", "assumption": "20% SaaS for 6 mo", "target_or_budget": "$1,000/mo", "kpi": "Referral deals"},
        {"stage": "Activation", "channel_or_metric": "Aha moment", "assumption": "80% spots + live map + rule", "target_or_budget": "< 15 min / < 7 days", "kpi": "Activation rate >= 75%"},
        {"stage": "Retention", "channel_or_metric": "D1/D7/D30/D90 B2B", "assumption": "Admin cohort", "target_or_budget": "85/75/70/65%", "kpi": "Cohort retention"},
        {"stage": "Retention", "channel_or_metric": "D1/D7/D30/D90 Driver app", "assumption": "Driver cohort", "target_or_budget": "45/30/22/15%", "kpi": "Cohort retention"},
        {"stage": "Revenue", "channel_or_metric": "Tier upsell + transaction", "assumption": "Annual -15%, volume -10-20%", "target_or_budget": "ARPU $565", "kpi": "NRR >= 110%"},
        {"stage": "Referral", "channel_or_metric": "B2B partner + B2C invite", "assumption": "Viral coeff 0.25-0.35", "target_or_budget": "1h free parking both", "kpi": "Referral rate"},
    ]
    write_csv(path, rows)

def write_kpis(path):
    rows = [
        {"category": "Revenue", "kpi": "MRR", "formula": "SUM(active_subs * monthly_price)", "target_m24": "$59.3K", "cadence": "Daily", "alert": "<80% target"},
        {"category": "Revenue", "kpi": "ARR", "formula": "MRR * 12", "target_m24": "$712K", "cadence": "Weekly", "alert": "<80% target"},
        {"category": "Revenue", "kpi": "ARPU", "formula": "TotalRevenue / ActiveCustomers", "target_m24": "$565", "cadence": "Monthly", "alert": "<90% target"},
        {"category": "Revenue", "kpi": "DataRevenueShare", "formula": "DataRev / TotalRev", "target_m24": ">=10%", "cadence": "Monthly", "alert": "<7%"},
        {"category": "Customer", "kpi": "ActiveCustomers", "formula": "count(active_subs)", "target_m24": "105", "cadence": "Daily", "alert": "<85% target"},
        {"category": "Customer", "kpi": "MonthlyChurn", "formula": "churned / start_active", "target_m24": "<=2.5%", "cadence": "Monthly", "alert": ">4% red"},
        {"category": "Customer", "kpi": "NRR", "formula": "(start+expansion-churn)/start", "target_m24": ">=110%", "cadence": "Monthly", "alert": "<95%"},
        {"category": "Customer", "kpi": "NPS", "formula": "survey", "target_m24": ">=45", "cadence": "Quarterly", "alert": "<30"},
        {"category": "UnitEcon", "kpi": "CACBlended", "formula": "S&M / new_customers", "target_m24": "<=$2500", "cadence": "Monthly", "alert": ">$3000"},
        {"category": "UnitEcon", "kpi": "LTV", "formula": "ARPU*GM*(1/churn)", "target_m24": ">=$16K", "cadence": "Quarterly", "alert": "<$12K"},
        {"category": "UnitEcon", "kpi": "LTV:CAC", "formula": "LTV / CAC", "target_m24": ">=5:1", "cadence": "Quarterly", "alert": "<3:1"},
        {"category": "UnitEcon", "kpi": "CACPayback", "formula": "CAC / (ARPU*GM)", "target_m24": "<=8m", "cadence": "Monthly", "alert": ">12m"},
        {"category": "Product", "kpi": "DeviceUptime", "formula": "online_hours/total_hours", "target_m24": ">=99.5%", "cadence": "Daily", "alert": "<99%"},
        {"category": "Product", "kpi": "SensorFalsePositive", "formula": "false_events/total_events", "target_m24": "<=2%", "cadence": "Weekly", "alert": ">4%"},
        {"category": "Product", "kpi": "TimeToFirstValue", "formula": "median setup to live map", "target_m24": "<=15m / <=7d", "cadence": "Weekly", "alert": ">24h"},
        {"category": "Growth", "kpi": "ActivationRate", "formula": "completed_setup / signups", "target_m24": ">=75%", "cadence": "Weekly", "alert": "<60%"},
        {"category": "Growth", "kpi": "TrialToPaid", "formula": "paid / trials", "target_m24": ">=35%", "cadence": "Monthly", "alert": "<25%"},
        {"category": "Ops", "kpi": "GrossMargin", "formula": "(Rev-COGS)/Rev", "target_m24": ">=75%", "cadence": "Monthly", "alert": "<65%"},
        {"category": "Ops", "kpi": "BurnRate", "formula": "monthly net cash outflow", "target_m24": "<=$45K", "cadence": "Monthly", "alert": ">$60K"},
        {"category": "Ops", "kpi": "RuleOf40", "formula": "growth% + profit margin%", "target_m24": ">=40", "cadence": "Quarterly", "alert": "<25"},
    ]
    write_csv(path, rows)

def write_scaling(path):
    rows = [
        {"month": 1, "headcount": 3, "roles": "Founders/Eng", "cloud_usd": 750, "milestone": "MVP, 1 pilot"},
        {"month": 4, "headcount": 5, "roles": "+SDR, +Install/Support", "cloud_usd": 950, "milestone": "3 pilots"},
        {"month": 7, "headcount": 7, "roles": "+AE, +Eng", "cloud_usd": 1200, "milestone": "10 customers"},
        {"month": 10, "headcount": 9, "roles": "+CS, +Eng", "cloud_usd": 1600, "milestone": "Data API v1"},
        {"month": 12, "headcount": 10, "roles": "+Marketing/Content", "cloud_usd": 1900, "milestone": "20 customers"},
        {"month": 15, "headcount": 12, "roles": "+ML Eng, +Sales", "cloud_usd": 2400, "milestone": "Poland pilot"},
        {"month": 18, "headcount": 14, "roles": "+CS, +Ops", "cloud_usd": 3000, "milestone": "Break-even"},
        {"month": 21, "headcount": 15, "roles": "+Partnerships", "cloud_usd": 3700, "milestone": "Series A prep"},
        {"month": 24, "headcount": 16, "roles": "+Support/G&A", "cloud_usd": 4500, "milestone": "Series A close, 105 customers"},
    ]
    write_csv(path, rows)

def write_xlsx(data_rows, aarrr_path, kpi_path, scaling_path, path):
    try:
        from openpyxl import Workbook
        from openpyxl.chart import LineChart, Reference
    except ImportError:
        print("openpyxl not installed - skipping XLSX")
        return
    wb = Workbook()
    ws = wb.active
    ws.title = "Data Monetization"
    headers = list(data_rows[0].keys())
    ws.append(headers)
    for r in data_rows:
        ws.append([r[h] for h in headers])
    chart = LineChart()
    chart.title = "Data Revenue & Gross Profit"
    chart.x_axis.title = "Month"
    chart.y_axis.title = "USD"
    rev_ref = Reference(ws, min_col=headers.index("data_revenue_usd") + 1, min_row=1, max_row=MONTHS + 1)
    gp_ref = Reference(ws, min_col=headers.index("gross_profit_usd") + 1, min_row=1, max_row=MONTHS + 1)
    cats = Reference(ws, min_col=1, min_row=2, max_row=MONTHS + 1)
    chart.add_data(rev_ref, titles_from_data=True)
    chart.add_data(gp_ref, titles_from_data=True)
    chart.set_categories(cats)
    ws.add_chart(chart, "H2")
    for title, csv_path in [("AARRR", aarrr_path), ("KPIs", kpi_path), ("Scaling", scaling_path)]:
        ws2 = wb.create_sheet(title)
        with open(csv_path, encoding="utf-8") as f:
            for row in csv.reader(f):
                ws2.append(row)
    wb.save(path)

def main():
    here = Path(__file__).parent
    data_rows = build_data_projection()
    p1 = here / "data_monetization_projection.csv"
    p2 = here / "aarrr_framework.csv"
    p3 = here / "kpi_definitions.csv"
    p4 = here / "scaling_plan.csv"
    p5 = here / "data_monetization_model.xlsx"
    write_csv(p1, data_rows)
    write_aarrr(p2)
    write_kpis(p3)
    write_scaling(p4)
    write_xlsx(data_rows, p2, p3, p4, p5)
    y1 = sum(r["data_revenue_usd"] for r in data_rows[:12])
    y2 = sum(r["data_revenue_usd"] for r in data_rows[12:])
    print(f"Data revenue Y1: ${y1:,.0f}")
    print(f"Data revenue Y2: ${y2:,.0f}")
    print(f"Data revenue total: ${y1+y2:,.0f}")
    print(f"M24 data revenue/mo: ${data_rows[-1]['data_revenue_usd']:,.0f}")
    print("Generated:", p1.name, p2.name, p3.name, p4.name, p5.name)

if __name__ == "__main__":
    main()