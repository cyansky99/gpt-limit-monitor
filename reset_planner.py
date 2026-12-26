"""공개 예고로 소진 목표를 계산한다. 실제 잔량과 정기 초기화 시각은 건드리지 않는다."""
import re
import urllib.request
from datetime import datetime, timedelta, timezone

FEED = "https://raw.githubusercontent.com/PengZoneLab/thsottiaux-Tibo-x-monitor/master/latest.md"
PROFILE = "https://x.com/thsottiaux"
POLL_SEC = 15 * 60
MARGINS = (1, 3, 6, 12)
ZONES = {"pst": -8, "pdt": -7, "utc": 0, "gmt": 0}
RESET = r"(?:the |second |next |another )?(?:(?:codex|usage|rate|weekly) )?(?:limits? )?resets?"
VERB = r"(?: (?:lands?|landing|will land|coming|will happen|will be applied))?"
AT = re.compile(RESET + VERB + r" (tomorrow |today )?(?:by|before|at) "
                r"(1[0-2]|0?[1-9])(?::([0-5]\d))? *(am|pm) +(pst|pdt|utc|gmt)( today| tomorrow)?$")
WITHIN = re.compile(RESET + VERB + r" (?:within|in) (?:the next )?(\d{1,2}) (hours?|hrs?|minutes?|mins?)$")


def parse_deadline(text, posted):
    """시각이 분명한 짧은 예고만 처리한다. 날짜는 글을 쓴 시점의 해당 시간대 기준."""
    for sentence in re.split(r"[.!\n]", text.lower()):
        sentence = " ".join(sentence.split())
        m = WITHIN.fullmatch(sentence)
        if m:
            seconds = int(m[1]) * (3600 if m[2].startswith("h") else 60)
            if 0 < seconds <= 48 * 3600:
                return posted + seconds
        m = AT.fullmatch(sentence)
        if m and not (m[1] and m[6]):
            zone = timezone(timedelta(hours=ZONES[m[5]]))
            dt = datetime.fromtimestamp(posted, zone)
            hour = int(m[2]) % 12 + 12 * (m[4] == "pm")
            dt = dt.replace(hour=hour, minute=int(m[3] or 0), second=0, microsecond=0)
            if (m[1] or m[6] or "").strip() == "tomorrow":
                dt += timedelta(days=1)
            if dt.timestamp() > posted:
                return int(dt.timestamp())


def parse_feed(markdown, now):
    # 본인 글에 딸린 인용문, 답글의 원글과 링크는 읽지 않는다.
    if not re.search(r"(?m)^\*\*Scan time\*\*:|^# Latest Scan", markdown):
        raise ValueError("Unknown archive format")
    latest = None
    for block in re.split(r"(?m)^\*\*Time\*\*:", markdown)[1:]:
        body = re.search(r"(?m)^\*\*(?:Content|His words)\*\*:\s*(.+)", block)
        link = re.search(r"(?m)^\*\*Link\*\*: https://x\.com/thsottiaux/status/([0-9]{19})\s*$", block)
        if not body or not link:
            continue
        # X Snowflake의 상위 비트가 게시 시각이다. 스캔 날짜로 '내일'을 계산하면 매일 밀린다.
        post = link[1]
        posted = ((int(post) >> 22) + 1288834974657) // 1000
        if not now - 48 * 3600 <= posted <= now:
            continue
        deadline = parse_deadline(body[1], posted)
        if deadline and deadline > now and (latest is None or post > latest[0]):
            latest = [post, deadline]
    return latest


def fetch_notice(now):
    with urllib.request.urlopen(FEED, timeout=10) as response:
        raw = response.read(128 * 1024 + 1)
    if len(raw) > 128 * 1024:
        raise ValueError("Archive too large")
    return parse_feed(raw.decode("utf-8"), now)


def valid_notice(v):
    return (isinstance(v, list) and len(v) == 2 and isinstance(v[0], str)
            and (v[0] == "" or re.fullmatch(r"[0-9]{19}", v[0]))
            and type(v[1]) is int and 0 < v[1] < 4102444800)


def target(notice, hours, now, week):
    """정기 초기화가 먼저 오거나 쓸 잔량이 없으면 별도 목표가 필요 없다."""
    if not notice or not week or week[0] <= 0 or not now < notice[1] < week[1]:
        return None
    return notice[1] - hours * 3600
