from bar import Bar
from datetime import datetime
bars_by_month={
    "2025-01-01": [
        Bar("India", 1451829, "Asia"),
        Bar("United States", 343256, "Northern America"),
        Bar("United Kingdom", 69074, "Europe")
    ],
    "2025-02-01": [
        Bar("India", 1452904, "Asia"),
        Bar("United States", 343451, "Northern America"),
        Bar("United Kingdom", 69101, "Europe")
    ],
    "2025-03-01":[
        Bar("India", 1453978, "Asia"),
        Bar("United States", 343647, "Northern America"),
        Bar("United Kingdom", 69127, "Europe")
    ],
    "2025-04-01": [
        Bar("India", 1455050, "Asia"),
        Bar("United States", 343843, "Northern America"),
        Bar("United Kingdom", 69154, "Europe")
    ],
    "2025-05-01": [
        Bar("India", 1456123, "Asia"),
        Bar("United States", 344000, "Northern America"),
        Bar("United Kingdom", 69180, "Europe")
    ],
    "2025-06-01": [
        Bar("India", 1457190, "Asia"),
        Bar("United States", 344196, "Northern America"),
        Bar("United Kingdom", 69207, "Europe")
    ],
    "2025-07-01": [
        Bar("India", 1458250, "Asia"),
        Bar("United States", 344392, "Northern America"),
        Bar("United Kingdom", 69234, "Europe")
    ],
    "2025-08-01":[
        Bar("India",1458320,"Asia"),
        Bar("United States",344588,"Northern America"),
        Bar("United Kingdom",69260,"Europe"),
    ],
    "2025-09-01": [
        Bar("India", 1459380, "Asia"),
        Bar("United States", 344784, "Northern America"),
        Bar("United Kingdom", 69287, "Europe")
    ],
    "2025-10-01": [
        Bar("India",1460450,"Asia"),
        Bar("United States",344980,"Northern America"),
        Bar("United Kingdom",69314,"Europe")
    ],
    "2025-11-01": [
        Bar("India",1461520,"Asia"),
        Bar("United States",345176,"Northern America"),
        Bar("United Kingdom",69340,"Europe")
    ],
    "2025-12-01": [
        Bar("India",1462590,"Asia"),
        Bar("United States",345372,"Northern America"),
        Bar("United Kingdom",69367,"Europe")
    ]
}
months = sorted(
    bars_by_month.keys(),
    key=lambda period: datetime.strptime(period, "%Y-%m-%d")
)


