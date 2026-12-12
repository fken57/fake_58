def is_open(minute: int) -> bool:
    """当日 0 時からの経過分が受付時間に入っていれば True を返す。"""
    return 10 * 60 <= minute < 18 * 60
