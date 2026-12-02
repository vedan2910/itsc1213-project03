import os
os.environ["MPLBACKEND"] = "TkAgg"

from datetime import datetime
from bar import Bar
from bar_chart import BarChart


SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
FILENAME = os.path.join(SCRIPT_DIR, "dataset.csv")
REPORT_FILENAME = os.path.join(SCRIPT_DIR, "data_report.txt")

K = 10
PAUSE_SECONDS = 0.6
START_PERIOD = "2016-01-01"
END_PERIOD = "2026-01-01"


def read_dataset(filename, start_period=None, end_period=None):
    """Read chart headers and group Bar objects by YYYY-MM-DD period."""
    bars_by_period = {}

    with open(filename, "r", encoding="utf-8") as infile:
        title = infile.readline().rstrip("\r\n")
        x_axis_label = infile.readline().rstrip("\r\n")
        data_source = infile.readline().rstrip("\r\n")

        for line in infile:
            stripped = line.strip()
            if not stripped:
                continue

            parts = stripped.split(",")
            period = parts[0].strip()

            if start_period and period < start_period:
                continue
            if end_period and period > end_period:
                continue

            name = parts[1].strip()
            # parts[2] is the detail field (not stored in Bar)
            value = int(parts[3].strip())
            category = parts[4].strip()

            bar = Bar(name, value, category)

            if period not in bars_by_period:
                bars_by_period[period] = []
            bars_by_period[period].append(bar)

    return title, x_axis_label, data_source, bars_by_period


def get_sorted_periods(bars_by_period):
    """Return period keys sorted chronologically by YYYY-MM-DD date."""
    return sorted(
        bars_by_period.keys(),
        key=lambda period: datetime.strptime(period, "%Y-%m-%d"),
    )


def write_data_report(bars_by_period, k, report_filename):
    """Write chronological period counts and top-k rankings to a report file."""
    periods = get_sorted_periods(bars_by_period)

    with open(report_filename, "w", encoding="utf-8") as report:
        for period in periods:
            records = bars_by_period[period]
            ranked = sorted(records, reverse=True)
            top_bars = ranked[:k]

            report.write(f"Period: {period} (Total records: {len(records)})\n")
            for rank, bar in enumerate(top_bars, start=1):
                report.write(
                    f"  {rank}. {bar.get_name()} - {bar.get_value()} ({bar.get_category()})\n"
                )
            report.write("\n")


def animate_chart(title, x_axis_label, data_source, bars_by_period, k, pause_seconds):
    """Animate the top-k bars chronologically across all periods."""
    periods = get_sorted_periods(bars_by_period)
    chart = BarChart(title, x_axis_label, data_source)
    chart.pause(2.0)

    for period in periods:
        ranked_bars = sorted(bars_by_period[period], reverse=True)
        top_bars = ranked_bars[:k]

        chart.reset()
        chart.set_caption(period)
        for bar in top_bars:
            chart.add(bar.get_name(), bar.get_value(), bar.get_category())

        chart.draw()
        chart.pause(pause_seconds)

    chart.leave_window_open()


def main():
    title, x_axis_label, data_source, bars_by_period = read_dataset(
        FILENAME, START_PERIOD, END_PERIOD
    )
    write_data_report(bars_by_period, K, REPORT_FILENAME)
    animate_chart(title, x_axis_label, data_source, bars_by_period, K, PAUSE_SECONDS)


if __name__ == "__main__":
    main()


