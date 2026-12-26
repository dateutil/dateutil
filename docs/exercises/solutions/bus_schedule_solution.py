from datetime import datetime, timedelta

from dateutil.rrule import DAILY, FR, MO, SA, SU, TH, TU, WE, rrule, rruleset


def make_bus_schedule():
    start = datetime(2026, 1, 5)
    schedule = rruleset()
    schedule.rrule(
        rrule(
            DAILY,
            dtstart=start,
            byweekday=(MO, TU, WE, TH, FR),
            byhour=(7, 8, 9),
            byminute=15,
        )
    )
    schedule.rrule(
        rrule(
            DAILY,
            dtstart=start,
            byweekday=(SA, SU),
            byhour=(9, 10),
            byminute=45,
        )
    )

    service_change = datetime(2026, 1, 7)
    regular_departures = schedule.between(
        service_change, service_change + timedelta(days=1)
    )
    for departure in regular_departures:
        schedule.exdate(departure)
    schedule.rdate(service_change.replace(hour=8, minute=30))
    return schedule


def test_bus_schedule():
    schedule = make_bus_schedule()
    for day, departure_times in (
        (4, ()),
        (5, ((7, 15), (8, 15), (9, 15))),
        (7, ((8, 30),)),
        (8, ((7, 15), (8, 15), (9, 15))),
        (10, ((9, 45), (10, 45))),
        (11, ((9, 45), (10, 45))),
    ):
        start = datetime(2026, 1, day)
        expected = [
            start.replace(hour=hour, minute=minute)
            for hour, minute in departure_times
        ]
        assert schedule.between(start, start + timedelta(days=1)) == expected

    assert schedule.after(datetime(2026, 1, 9, 9, 15)) == datetime(
        2026, 1, 10, 9, 45
    )


if __name__ == "__main__":
    test_bus_schedule()
    print("Success!")
