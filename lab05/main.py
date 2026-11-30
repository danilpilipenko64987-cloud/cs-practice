from logstats import count_levels, top_errors, format_report

filename = input().strip()

with open(filename, "r", encoding="utf-8") as file:
    counts = count_levels(file)
with open(filename, "r", encoding="utf-8") as file:
    errors = top_errors(file, 3)

report_text = format_report(counts, errors)
with open("report.txt", "w", encoding="utf-8") as rep:
    rep.write(report_text)

print(sum(counts.values()))
print(counts.get("ERROR", 0))
print(counts.get("BROKEN", 0))