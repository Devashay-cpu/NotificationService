from collections import defaultdict
from datetime import datetime, timedelta

user_requests = defaultdict(list)

MAX_REQUESTS = 100
TIME_WINDOW = timedelta(hours=1)


def check_rate_limit(user_id: int):

    now = datetime.now()

    user_requests[user_id] = [
        t
        for t in user_requests[user_id]
        if now - t < TIME_WINDOW
    ]

    if len(user_requests[user_id]) >= MAX_REQUESTS:
        return False

    user_requests[user_id].append(now)

    return True