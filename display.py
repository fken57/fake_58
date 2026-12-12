from hours import is_open


def reception_label(minute: int) -> str:
    return "受付中" if is_open(minute) else "受付終了"
