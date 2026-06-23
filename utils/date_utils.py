from datetime import datetime

def validate_cart_dates_within_range(cart_dates, startdate, enddate):
    fmt = "%Y-%m-%d"

    start = datetime.strptime(startdate, fmt)
    end = datetime.strptime(enddate, fmt)

    for d in cart_dates:
        dt = datetime.strptime(d[0:10], fmt)
        if not (start <= dt <= end):
            return False

    return True
