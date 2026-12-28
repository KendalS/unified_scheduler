import re
from datetime import date, datetime, time, timedelta
from math import ceil


DEFAULT_TASK_CODE_MAPPINGS = {
    "FAB": {"work_stream": "Build", "badge_label": "FAB"},
    "INS": {"work_stream": "Install", "badge_label": "INS"},
    "MNT": {"work_stream": "Maintain", "badge_label": "MNT"},
    "DEL": {"work_stream": "Rent", "badge_label": "DEL"},
    "PCK": {"work_stream": "Rent", "badge_label": "PCK"},
    "PR": {"work_stream": "Build", "badge_label": "PR"},
    "CI": {"work_stream": "Rent", "badge_label": "CI"},
}

TASK_CODE_ALIASES = {
    "FABRICATION": "FAB",
    "INSTALL": "INS",
    "INSTALLATION": "INS",
    "MAINTENANCE": "MNT",
    "PREP": "PR",
    "PREPARATION": "PR",
    "DELIVERY": "DEL",
    "PICKUP": "PCK",
    "PICK-UP": "PCK",
    "CHECK-IN": "CI",
    "CHECKIN": "CI",
}

STREAM_SKILL_KEYWORDS = {
    "Build": ("build", "fabrication", "fabricator", "workshop", "fab", "prep", "preparation"),
    "Install": ("install", "installation", "field service", "ins"),
    "Maintain": ("maintain", "maintenance", "service technician", "mnt"),
    "Rent": ("rent", "rental", "delivery", "logistics", "warehouse", "check-in", "checkin", "del", "pck"),
}


def normalize_task_code(value):
    code = str(value or "").strip().upper().strip("[]")
    return TASK_CODE_ALIASES.get(code, code)


def effective_task_code_mappings(configured=None):
    mappings = {code: dict(mapping) for code, mapping in DEFAULT_TASK_CODE_MAPPINGS.items()}
    for row in configured or ():
        code = normalize_task_code(row.get("task_code") if isinstance(row, dict) else row.task_code)
        if not code:
            continue
        source = row if isinstance(row, dict) else row.as_dict()
        mappings[code] = {
            "work_stream": source.get("work_stream") or mappings.get(code, {}).get("work_stream"),
            "badge_label": source.get("badge_label") or mappings.get(code, {}).get("badge_label") or code,
        }
    return mappings


def derive_task_code(subject="", explicit_code=""):
    if explicit_code:
        return normalize_task_code(explicit_code)

    subject = str(subject or "").strip()
    subject = re.sub(r"^\[DEMO\]\s*", "", subject, flags=re.IGNORECASE)
    match = re.match(r"^\[\s*(?:TENTATIVE\s+)?([A-Z][A-Z-]{0,20})", subject, re.IGNORECASE)
    if not match:
        match = re.match(r"^([A-Z]{2,5})(?=\s|[-:/]|$)", subject, re.IGNORECASE)
    return normalize_task_code(match.group(1)) if match else ""


def resolve_task_mapping(task, mappings):
    code = derive_task_code(task.get("subject"), task.get("task_code"))
    mapping = mappings.get(code)
    stream = (mapping or {}).get("work_stream") or task.get("work_stream") or "Build"
    badge = (mapping or {}).get("badge_label") or code
    return {"task_code": code, "badge_label": badge, "work_stream": stream}


def employee_stream_match(employee, stream):
    department = str(employee.get("department") or "").strip().lower()
    designation = str(employee.get("designation") or "").strip().lower()
    profile = " ".join((department, designation))
    if not profile.strip():
        return "fallback"

    keywords = STREAM_SKILL_KEYWORDS.get(stream, ())
    if any(
        re.search(rf"\b{re.escape(keyword)}\b", profile) if len(keyword) <= 3 else keyword in profile
        for keyword in keywords
    ):
        return "specialist"
    if "multi-skilled" in profile or "multiskilled" in profile or "operations" in profile:
        return "fallback"
    return ""


def eligible_employees(employees, stream):
    specialists = [employee for employee in employees if employee_stream_match(employee, stream) == "specialist"]
    fallback = [employee for employee in employees if employee_stream_match(employee, stream) == "fallback"]
    return specialists + fallback


def employee_preference_rank(employee, stream, priority_tier):
    match_rank = 0 if employee_stream_match(employee, stream) == "specialist" else 1
    if stream != "Install":
        return match_rank * 10
    priority = str(priority_tier or "").upper()
    profile = " ".join(
        str(employee.get(field) or "")
        for field in ("designation", "skill_level", "department")
    ).lower()
    senior = "lead" in profile or "senior" in profile
    if priority.startswith(("P1", "P2")):
        role_rank = 0 if senior else 2
    else:
        role_rank = 0 if senior else 1
    return match_rank * 10 + role_rank


def task_duration_hours(task):
    for field in ("expected_time", "duration_hrs", "budgeted_hours"):
        try:
            value = float(task.get(field) or 0)
        except (TypeError, ValueError):
            continue
        if value > 0:
            return value
    return 2.0


def _as_datetime(value):
    if not value:
        return None
    if isinstance(value, datetime):
        return value
    if isinstance(value, date):
        return datetime.combine(value, time.min)
    return datetime.fromisoformat(str(value).replace("Z", "+00:00")).replace(tzinfo=None)


def task_time_window(task, day, duration_hours, opening=time(7, 30), closing=time(17, 0)):
    day = day.date() if isinstance(day, datetime) else day
    duration = timedelta(hours=duration_hours)
    opening_dt = datetime.combine(day, opening)
    closing_dt = datetime.combine(day, closing)

    lower_bounds = [opening_dt]
    for field in ("arrival_start_dt", "hard_start_dt"):
        value = _as_datetime(task.get(field))
        if value:
            lower_bounds.append(value)
    earliest = max(lower_bounds)

    upper_bounds = [closing_dt - duration]
    arrival_end = _as_datetime(task.get("arrival_end_dt"))
    hard_finish = _as_datetime(task.get("hard_finish_dt"))
    if arrival_end:
        upper_bounds.append(arrival_end)
    if hard_finish:
        upper_bounds.append(hard_finish - duration)
    latest = min(upper_bounds)

    expected = _as_datetime(task.get("exp_start_date") or task.get("scheduled_start_dt"))
    if earliest > latest:
        return None
    if not expected:
        expected = earliest

    return {
        "earliest_start": earliest,
        "expected_start": expected,
        "latest_start": latest,
        "earliest_finish": earliest + duration,
        "expected_finish": expected + duration,
        "latest_finish": latest + duration,
    }


def _travel_before_minutes(task, previous):
    try:
        configured = int(float(task.get("est_travel_mins") or 0))
    except (TypeError, ValueError):
        configured = 0
    if configured > 0:
        return configured
    if previous is None:
        try:
            round_trip = int(float(task.get("round_trip_mins") or 0))
        except (TypeError, ValueError):
            round_trip = 0
        return max(30, round_trip // 2) if task.get("work_stream") == "Rent" else 30

    previous_zone = str(previous.get("service_zone") or "")
    task_zone = str(task.get("service_zone") or "")
    return 0 if previous_zone and previous_zone == task_zone else 25


def _return_travel_minutes(task):
    if task.get("work_stream") != "Rent":
        return 30
    try:
        return max(0, int(float(task.get("round_trip_mins") or 60)) // 2)
    except (TypeError, ValueError):
        return 30


def _record_datetime(record, field):
    return _as_datetime(record.get(field))


def find_candidate_slot(
    task,
    day,
    duration_hours,
    day_tasks,
    vehicle_tasks=(),
    opening=time(7, 30),
    closing=time(17, 0),
    step_minutes=15,
):
    window = task_time_window(task, day, duration_hours, opening, closing)
    if not window:
        return None

    expected = window["expected_start"]
    midnight = datetime.combine(day, time.min)
    earliest_minute = int((window["earliest_start"] - midnight).total_seconds() // 60)
    latest_minute = int((window["latest_start"] - midnight).total_seconds() // 60)
    step = max(1, int(step_minutes))
    first_slot = ceil(earliest_minute / step) * step
    candidate_minutes = list(range(first_slot, latest_minute + 1, step))
    candidate_minutes.append(int((expected - midnight).total_seconds() // 60))
    candidate_minutes = sorted(
        {
            minute
            for minute in candidate_minutes
            if earliest_minute <= minute <= latest_minute
        },
        key=lambda minute: (abs(minute - int((expected - midnight).total_seconds() // 60)), minute),
    )

    day_start = datetime.combine(day, opening)
    day_end = datetime.combine(day, closing)
    duration = timedelta(hours=duration_hours)
    records = []
    for record in day_tasks:
        start = _record_datetime(record, "scheduled_start_dt")
        end = _record_datetime(record, "scheduled_end_dt")
        if start and end and start.date() == day:
            records.append((start, end, record))
    records.sort(key=lambda entry: entry[0])

    vehicle = task.get("assigned_vehicle") or task.get("scheduled_vehicle")
    return_minutes = _return_travel_minutes(task)
    for minute in candidate_minutes:
        start = midnight + timedelta(minutes=minute)
        end = start + duration
        previous = next((record for _, busy_end, record in reversed(records) if busy_end <= start), None)
        following = next((record for busy_start, _, record in records if busy_start >= end), None)
        if any(start < busy_end and end > busy_start for busy_start, busy_end, _ in records):
            continue

        travel_before = _travel_before_minutes(task, previous)
        travel_start = start - timedelta(minutes=travel_before)
        if previous:
            if travel_start < _record_datetime(previous, "scheduled_end_dt"):
                continue
        elif travel_start < day_start:
            continue

        if following:
            next_travel = _travel_before_minutes(following, task)
            if end + timedelta(minutes=next_travel) > _record_datetime(following, "scheduled_start_dt"):
                continue
        elif end + timedelta(minutes=return_minutes) > day_end:
            continue

        if vehicle:
            candidate_vehicle_start = travel_start
            clash = False
            for record in vehicle_tasks:
                other_vehicle = record.get("assigned_vehicle") or record.get("scheduled_vehicle")
                if other_vehicle != vehicle:
                    continue
                other_start = _record_datetime(record, "scheduled_start_dt")
                other_end = _record_datetime(record, "scheduled_end_dt")
                if not other_start or not other_end or other_start.date() != day:
                    continue
                other_start -= timedelta(minutes=max(0, int(float(record.get("est_travel_mins") or 0))))
                if candidate_vehicle_start < other_end and end > other_start:
                    clash = True
                    break
            if clash:
                continue

        return {
            "scheduled_start_dt": start,
            "scheduled_end_dt": end,
            "travel_before_mins": travel_before,
            "window": window,
        }
    return None


def candidate_load_score(weekly_hours, daily_hours, preference_rank, tie_breaker):
    return (weekly_hours, daily_hours, preference_rank, tie_breaker)
