from matplotlib.pyplot import title
from bar_chart import BarChart


def test_single_frame():
    chart = BarChart(title='The most populous countries in the world from 2016 to 2026', x_axis_label='Population (thousands)', data_source='Source: United Nations')
    chart.pause(2.0)

    chart.set_caption("2016-01-01")
    chart.add("China", 1401889, "Asia")
    chart.add("India", 1338636, "Asia")
    chart.add("United States", 327210, "Northern America")

    chart.draw()
    chart.leave_window_open()


if __name__ == "__main__":
    test_single_frame()
