#!/usr/bin/env python3
"""Valida el perfil y las sesiones, genera el visor HTML y muestra el progreso de los tests.

  python3 scripts/coach.py check                 # perfil, plan y tests
  python3 scripts/coach.py check 2026-11-29      # + una sesión (fecha o ruta .yaml)
  python3 scripts/coach.py render 2026-11-29     # valida y genera sessions/2026-11-29.html
  python3 scripts/coach.py progress              # evolución de los resultados de tests.json
  python3 scripts/coach.py figures               # monigotes y músculos disponibles para las sesiones

  --root DIR   carpeta del atleta (por defecto, la raíz del repo; p. ej. examples/alex)
  --force      genera el HTML aunque haya errores

Sale con código 1 si hay errores. Requiere PyYAML (pip install pyyaml).
"""
from __future__ import annotations

import argparse
import datetime as dt
import html as H
import json
import math
import re
import sys
import unicodedata
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("Falta PyYAML → pip install pyyaml")

REPO = Path(__file__).resolve().parent.parent
TEMPLATE = REPO / "templates" / "session.html"
FIGURES = REPO / "templates" / "figures.json"
DAYS_ES = ["lun", "mar", "mie", "jue", "vie", "sab", "dom"]
DAYS_EN = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]
BODYWEIGHT = {"", "none", "ninguno", "nada", "peso corporal", "bodyweight"}
SCREENING = ["heart_condition", "chest_pain", "high_blood_pressure",
             "dizziness_or_fainting", "pregnancy", "medication"]
REQUIRED = {
    "goals": ["main.goal", "main.deadline", "availability.days", "availability.minutes_per_session"],
    "athlete": ["basics.age", "basics.height_cm", "experience.level"],
    "material": ["places"],
}
# Palabras que el atleta no tiene por qué conocer. Se permiten si van seguidas de una explicación entre paréntesis.
JARGON = re.compile(r"\b(rpe|rir|ftp|1rm|amrap|emom|hiit|superseries?|core|goblet|tempo|negativas?|"
                    r"excentric[ao]s?|escapulas?|escapulares?|z[1-5]|zona [1-5])\b(?!\s*\()")
# id del test: (nombre, unidad, ¿menos es mejor?)  None = depende del objetivo
TESTS = {
    "resting_hr_bpm": ("Pulso en reposo", "ppm", True),
    "cooper_m": ("Distancia en 12 min", "m", False),
    "ftp_w": ("Potencia en bici", "W", False),
    "pushups": ("Flexiones", "rep.", False),
    "pushups_knees": ("Flexiones con rodillas", "rep.", False),
    "pushups_wall": ("Flexiones en pared", "rep.", False),
    "pull_ups": ("Dominadas", "rep.", False),
    "dead_hang_s": ("Colgado de la barra", "s", False),
    "chair_stand_30s": ("Levantarse de la silla (30 s)", "rep.", False),
    "plank_s": ("Plancha", "s", False),
    "weight_kg": ("Peso", "kg", None),
    "waist_cm": ("Cintura", "cm", True),
}


# ── utilidades ──────────────────────────────────────────────────────────────
def norm(text) -> str:
    text = unicodedata.normalize("NFKD", str(text or "")).encode("ascii", "ignore").decode()
    return " ".join(text.lower().split())


def get(data, dotted):
    for key in dotted.split("."):
        data = data.get(key) if isinstance(data, dict) else None
    return data


def empty(value) -> bool:
    return value is None or value == "" or value == [] or value == {}


def as_list(value) -> list:
    return value if isinstance(value, list) else [] if empty(value) else [value]


def day_index(day) -> int | None:
    d = norm(day)[:3]
    return DAYS_ES.index(d) if d in DAYS_ES else DAYS_EN.index(d) if d in DAYS_EN else None


def to_date(value) -> dt.date | None:
    if isinstance(value, dt.datetime):
        return value.date()
    if isinstance(value, dt.date):
        return value
    try:
        return dt.date.fromisoformat(str(value))
    except ValueError:
        return None


def number(value) -> float | None:
    """Mayor número de un texto: "3-5" → 5, "40 min" → 40."""
    nums = re.findall(r"\d+(?:[.,]\d+)?", str(value if value is not None else ""))
    return max(float(n.replace(",", ".")) for n in nums) if nums else None


def kg(value) -> float | None:
    m = re.search(r"(\d+(?:[.,]\d+)?)\s*kg", str(value or ""), re.I)
    return float(m.group(1).replace(",", ".")) if m else None


def load(path: Path) -> dict:
    if not path.exists():
        return {}
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    return data if isinstance(data, dict) else {}


def load_json(path: Path) -> dict:
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        return {"_error": f"JSON no válido ({e})"}
    return data if isinstance(data, dict) else {"_error": "debe ser un objeto JSON {…}"}


def exercises(session):
    for block in session.get("blocks") or []:
        for ex in (block or {}).get("exercises") or []:
            if isinstance(ex, dict):
                yield ex


def session_load(s) -> float:
    """Carga = esfuerzo × minutos (real si hay feedback, planificada si no)."""
    fb = s.get("feedback") or {}
    if fb.get("done") == "no":
        return 0
    effort = number(fb.get("effort")) or number(s.get("effort")) or 0
    minutes = number(fb.get("minutes")) or number(s.get("duration_min")) or 0
    return effort * minutes


def history(folder: Path, before: dt.date):
    out = []
    for f in sorted(folder.glob("*.yaml")):
        data = load(f)
        d = to_date(data.get("date")) or to_date(f.stem)
        if d and d < before:
            out.append((d, data))
    return sorted(out, key=lambda x: x[0])


def figures() -> dict:
    data = json.loads(FIGURES.read_text(encoding="utf-8")) if FIGURES.exists() else {}
    return {"figures": data.get("figures") or {}, "muscles": data.get("muscles") or {}}


def figure_for(ex: dict, cat: dict) -> str | None:
    """El monigote de la sesión (figure) o el primero cuyas palabras clave encajan con el nombre."""
    if ex.get("figure") is False:
        return None
    if ex.get("figure") in cat["figures"]:
        return ex["figure"]
    name = norm(ex.get("name"))
    return next((k for k, f in cat["figures"].items() if any(re.search(r, name) for r in f.get("keywords") or [])), None)


def describe(test_id: str):
    if test_id in TESTS:
        return TESTS[test_id]
    m = re.fullmatch(r"rm1_(.+)_kg", test_id)
    if m:
        return (f"Peso máximo en {m.group(1).replace('_', ' ')}", "kg", False)
    suffixes = (("_bpm", "ppm"), ("_m", "m"), ("_w", "W"), ("_s", "s"), ("_kg", "kg"), ("_cm", "cm"))
    return (test_id, next((u for s, u in suffixes if test_id.endswith(s)), "rep."), False)


class Report:
    def __init__(self):
        self.errors, self.warnings, self.info = [], [], []

    def show(self):
        for m in self.info:
            print(f"ℹ {m}")
        for m in self.errors:
            print(f"✖ {m}")
        for m in self.warnings:
            print(f"⚠ {m}")
        if not self.errors:
            print("✔ Sin errores" + (f" ({len(self.warnings)} avisos)" if self.warnings else ""))


# ── comprobaciones ──────────────────────────────────────────────────────────
def check_profile(root: Path, rep: Report) -> dict:
    p = {name: load(root / f"{name}.yaml") for name in ("goals", "athlete", "material", "plan")}
    p["tests"] = load_json(root / "tests.json")
    for name, keys in REQUIRED.items():
        missing = [k for k in keys if empty(get(p[name], k))]
        if missing:
            rep.errors.append(f"{name}.yaml: falta {', '.join(missing)} → /alta")
    if get(p["athlete"], "current_activity") is None:
        rep.errors.append("athlete.yaml: falta current_activity ([] si no hace nada) → /alta")

    screening = get(p["athlete"], "health.screening") or {}
    unanswered = [k for k in SCREENING if not isinstance(screening.get(k), bool)]
    if unanswered:
        rep.errors.append(f"athlete.yaml: cribado sin responder ({', '.join(unanswered)}) → /alta")
    yes = [k for k in SCREENING if screening.get(k) is True]
    if yes and get(p["athlete"], "health.medical_clearance.cleared") is not True:
        rep.errors.append(f"Cribado con 'sí' en {', '.join(yes)}: primero el médico, luego el plan.")

    avail = get(p["goals"], "availability") or {}
    for d in avail.get("days") or []:
        if day_index(d) is None:
            rep.errors.append(f"goals.yaml: día '{d}' no reconocido (lun mar mie jue vie sab dom)")
    per_week = number(avail.get("days_per_week"))
    if per_week and avail.get("days") and per_week != len(avail["days"]):
        rep.warnings.append("goals.yaml: days_per_week no coincide con la lista de days")

    tests = p["tests"]
    if "_error" in tests:
        rep.errors.append(f"tests.json: {tests.pop('_error')}")
    for n, r in enumerate(tests.get("results") or [], 1):
        if not (isinstance(r, dict) and to_date(r.get("date")) and isinstance(r.get("values"), dict)):
            rep.errors.append(f"tests.json: el resultado {n} necesita date (AAAA-MM-DD) y values {{…}}")
    return p


def check_status(p: dict, root: Path, day: dt.date, rep: Report, session: dict | None):
    goals, tests, plan = p["goals"], p["tests"], p["plan"]
    info, rep.info = rep.info, []  # el resumen va antes que la carga
    if get(goals, "main.goal"):
        rep.info.append(f"Objetivo: {get(goals, 'main.goal')} · {get(goals, 'main.deadline') or 'sin fecha'}")

    start, weeks = to_date(get(plan, "block.start")), number(get(plan, "block.weeks"))
    if not start:
        rep.warnings.append("plan.yaml: sin bloque → /plan lo crea")
    else:
        week = (day - start).days // 7 + 1
        deload = week in (get(plan, "block.deload_weeks") or [])
        rep.info.append(f"Bloque: {get(plan, 'block.name')} · semana {week}/{f'{weeks:g}' if weeks else '?'}"
                        + (" (semana suave)" if deload else ""))
        if weeks and week > weeks:
            rep.warnings.append("plan.yaml: el bloque ha terminado → test y bloque nuevo")

    due = to_date(tests.get("next_due"))
    if not tests.get("results"):
        rep.warnings.append("tests.json: sin resultados → /test")
    elif due:
        rep.info.append(f"Próximo test: {due}")
        if due <= day and (session or {}).get("type") != "test":
            rep.warnings.append(f"Toca test (next_due {due}) → /test")

    files = sorted((root / "sessions").glob("*.yaml"))
    if files:
        last = load(files[-1])
        rep.info.append(f"Sesiones: {len(files)} · última {files[-1].stem} ({'con' if last.get('feedback') else 'sin'} feedback)")
    rep.info += info


def check_session(path: Path, p: dict, rep: Report) -> dict:
    s = load(path)
    if not s:
        rep.errors.append(f"{path}: no existe o está vacío")
        return s
    day = to_date(s.get("date"))
    if not day:
        rep.errors.append(f"{path.name}: falta 'date' (AAAA-MM-DD)")
        return s

    # día y duración
    avail = get(p["goals"], "availability") or {}
    days = {day_index(d) for d in avail.get("days") or []}
    if days and day.weekday() not in days:
        rep.warnings.append(f"{day} ({DAYS_ES[day.weekday()]}) no es un día disponible en goals.yaml")
    total = number(s.get("duration_min")) or 0
    limit = number(avail.get("minutes_per_session"))
    if not total:
        rep.warnings.append("Sin duración (duration_min)")
    elif limit and total > limit:
        rep.errors.append(f"Dura {total:g} min y solo hay {limit:g} disponibles")
    if number(s.get("effort")) is None:
        rep.warnings.append("Sin esfuerzo objetivo de la sesión (effort)")
    blocks = [b or {} for b in s.get("blocks") or []]
    if s.get("type") != "test" and not any(norm(b.get("name")).startswith(("calent", "warm")) for b in blocks):
        rep.warnings.append("Sin bloque de calentamiento")

    # lugar y material
    places = get(p["material"], "places") or {}
    place = next((k for k in places if norm(k) == norm(s.get("place"))), None)
    if place is None:
        rep.errors.append(f"Lugar '{s.get('place')}' no está en material.yaml ({', '.join(map(str, places)) or 'vacío'})")
    kit = places.get(place)
    full_gym = isinstance(kit, str) and norm(kit) == "completo"
    have = [norm(k) for k in kit] if isinstance(kit, dict) else []

    avoid = [norm(a) for a in get(p["athlete"], "health.avoid") or [] if a]
    beginner = norm(get(p["athlete"], "experience.level")) == "nunca"
    battery = p["tests"].get("battery") or []
    cat = figures()
    has_test = False
    for ex in exercises(s):
        name = ex.get("name") or "?"
        steps = as_list(ex.get("how"))
        if not steps:
            rep.errors.append(f"'{name}': faltan los pasos de cómo se hace (how)")
        for n, text in enumerate(steps, 1):
            if not isinstance(text, str):
                rep.errors.append(f"'{name}': el paso {n} de how no es texto (si lleva ': ', ponlo entre comillas)")
        if all(empty(ex.get(k)) for k in ("reps", "seconds", "minutes", "test")):
            rep.errors.append(f"'{name}': falta cuánto hacer (reps, seconds, minutes o test)")
        fig = ex.get("figure")
        if fig not in (None, False) and fig not in cat["figures"]:
            rep.errors.append(f"'{name}': figure '{fig}' no existe → python3 scripts/coach.py figures")
        bad = [m for m in as_list(ex.get("muscles")) if m not in cat["muscles"]]
        if bad:
            rep.errors.append(f"'{name}': músculos desconocidos {bad} → python3 scripts/coach.py figures")
        if fig is None and not ex.get("test") and not figure_for(ex, cat):
            rep.warnings.append(f"'{name}': sin monigote → añade figure (python3 scripts/coach.py figures)")
        if ex.get("test"):
            has_test = True
            if battery and ex["test"] not in battery:
                rep.warnings.append(f"Test '{ex['test']}' no está en la batería de tests.json")
        for field in ("name", "alt"):
            hit = next((a for a in avoid if a in norm(ex.get(field))), None)
            if hit:
                rep.errors.append(f"'{ex.get(field)}' choca con health.avoid ('{hit}')")
        if place is not None and not full_gym:
            gear = ex.get("equipment")
            for item in gear if isinstance(gear, list) else [gear]:
                item = norm(item)
                if item not in BODYWEIGHT and not any(item in h or h in item for h in have if h):
                    rep.errors.append(f"'{name}' usa '{item}', que no hay en '{place}'")
        effort = number(ex.get("effort"))
        if effort is not None and not 1 <= effort <= 10:
            rep.errors.append(f"'{name}': esfuerzo {effort:g} fuera de 1–10")
        elif effort and beginner and effort > 8:
            rep.warnings.append(f"'{name}': esfuerzo {effort:g} alto para alguien que nunca ha entrenado")
    if s.get("type") == "test" and not has_test:
        rep.warnings.append("Sesión de test sin ningún ejercicio con 'test: <id>'")

    # lenguaje para alguien que no sabe nada de entrenamiento
    texts = [s.get("title"), s.get("why")]
    for b in blocks:
        texts += [b.get("name"), b.get("why"), b.get("rest_note")]
    for ex in exercises(s):
        texts += [ex.get("name"), ex.get("notes"), ex.get("alt"), *map(str, as_list(ex.get("how")))]
    jargon = sorted({m.group(1) for t in texts for m in JARGON.finditer(norm(t))})
    if jargon:
        rep.warnings.append(f"Palabras técnicas para el atleta: {', '.join(jargon)} → usa palabras sencillas o explícalas entre paréntesis")

    past = history(path.parent, day)
    check_progression(past, s, rep)
    check_weekly_load(past, s, day, rep)
    return s


def check_progression(past, s, rep: Report):
    last = {}
    for d, old in past:
        actual = {norm(e.get("name")): e for e in (old.get("feedback") or {}).get("exercises") or []
                  if isinstance(e, dict)}
        for ex in exercises(old):
            key = norm(ex.get("name"))
            weight = kg((actual.get(key) or {}).get("actual")) or kg(ex.get("load"))
            if weight:
                last[key] = (weight, d)
    for ex in exercises(s):
        key, weight = norm(ex.get("name")), kg(ex.get("load"))
        if weight and key in last:
            prev, d = last[key]
            if weight > prev * 1.10 and weight - prev > 2.5:
                rep.warnings.append(f"'{ex.get('name')}': {prev:g} → {weight:g} kg (+{(weight / prev - 1) * 100:.0f} %) desde el {d}")


def check_weekly_load(past, s, day: dt.date, rep: Report):
    week = session_load(s) + sum(session_load(o) for d, o in past if (day - d).days < 7)
    before = [o for d, o in past if 7 <= (day - d).days < 28]
    if len(before) < 3:
        rep.info.append(f"Carga 7 días: {week:.0f} (esfuerzo × min; poco historial para comparar)")
        return
    base = sum(session_load(o) for o in before) / 3
    rep.info.append(f"Carga 7 días: {week:.0f} · media de las 3 semanas previas: {base:.0f}")
    if base and week > 1.3 * base:
        rep.warnings.append(f"Carga de 7 días {week / base:.2f} × la media previa (> 1,3)")


# ── progreso de los tests ───────────────────────────────────────────────────
def progress(tests: dict):
    results = [r for r in tests.get("results") or [] if isinstance(r, dict)]
    if not results:
        print("tests.json todavía no tiene resultados → /test")
        return
    results.sort(key=lambda r: str(r.get("date")))
    ids = list(dict.fromkeys([*(tests.get("battery") or []), *(k for r in results for k in r.get("values") or {})]))
    rows = [["Test", *(str(r.get("date")) for r in results), "Cambio"]]
    for tid in ids:
        name, unit, lower = describe(tid)
        values = [(r.get("values") or {}).get(tid) for r in results]
        nums = [v for v in values if isinstance(v, (int, float))]
        change = ""
        if len(nums) >= 2 and nums[0]:
            diff = nums[-1] - nums[0]
            better = diff != 0 and lower is not None and ((diff < 0) == lower)
            change = f"{diff:+g} ({diff / nums[0] * 100:+.0f} %)" + (" ✓" if better else "")
        cells = ["–" if v is None else f"{v:g}" if isinstance(v, (int, float)) else str(v) for v in values]
        rows.append([f"{name} ({unit})", *cells, change])
    widths = [max(len(r[i]) for r in rows) for i in range(len(rows[0]))]
    for n, r in enumerate(rows):
        print("  ".join(c.ljust(w) if i == 0 else c.rjust(w) for i, (c, w) in enumerate(zip(r, widths))).rstrip())
        if n == 0:
            print("  ".join("─" * w for w in widths))
    if tests.get("next_due"):
        print(f"\nPróximo test: {tests['next_due']}")


# ── versión fija de la guía (se ve aunque el visor no ejecute JavaScript) ──
# Misma geometría que el monigote de templates/session.html (Monigote): si cambias una, cambia la otra.
LEN = {"torso": 50, "neck": 7, "head": 9, "uarm": 27, "farm": 25, "thigh": 38, "shin": 36, "foot": 12}
LIMBS = {"wrist": ("shoulder", "uarm", "farm", "Arm"), "wrist2": ("shoulder", "uarm2", "farm2", "Arm"),
         "ankle": ("hip", "thigh", "shin", "Leg"), "ankle2": ("hip", "thigh2", "shin2", "Leg")}
HINT = {"right": (1, 0), "left": (-1, 0), "up": (0, -1), "down": (0, 1)}
MONTHS = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
WEEKDAYS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]


def _dir(a):
    r = math.radians(a)
    return (math.sin(r), -math.cos(r))


def _add(p, v, length):
    return (p[0] + v[0] * length, p[1] + v[1] * length)


def _ik(p, t, l1, l2, hint):
    dx, dy = t[0] - p[0], t[1] - p[1]
    d = max(abs(l1 - l2) + 0.01, min(l1 + l2 - 0.01, math.hypot(dx, dy)))
    base = math.degrees(math.atan2(dx, -dy))
    off = math.degrees(math.acos(max(-1.0, min(1.0, (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d)))))
    end, h, best = _add(p, _dir(base), d), HINT.get(hint, HINT["right"]), None
    for sign in (1, -1):
        a1 = base + sign * off
        j = _add(p, _dir(a1), l1)
        score = (j[0] - (p[0] + end[0]) / 2) * h[0] + (j[1] - (p[1] + end[1]) / 2) * h[1]
        if best is None or score > best[0]:
            best = (score, a1, math.degrees(math.atan2(end[0] - j[0], j[1] - end[1])))
    return best[1], best[2]


def _joints(root, s):
    at = tuple(s["at"])
    if root == "ankle":
        hip = _add(_add(at, _dir(s["shin"]), -LEN["shin"]), _dir(s["thigh"]), -LEN["thigh"])
    elif root == "toe":
        hip = _add(_add(_add(at, _dir(s["foot"]), -LEN["foot"]), _dir(s["shin"]), -LEN["shin"]), _dir(s["thigh"]), -LEN["thigh"])
    elif root == "knee":
        hip = _add(at, _dir(s["thigh"]), -LEN["thigh"])
    elif root == "shoulder":
        hip = _add(at, _dir(s["torso"]), -(LEN["torso"] + s["shrug"]))
    else:
        hip = at
    J = {"hip": hip, "base": _add(hip, _dir(s["torso"]), LEN["torso"]), "shoulder": _add(hip, _dir(s["torso"]), LEN["torso"] + s["shrug"])}
    J["neck"] = _add(J["base"], _dir(s["neck"]), LEN["neck"])
    J["head"] = _add(J["base"], _dir(s["neck"]), LEN["neck"] + LEN["head"])
    for k in ("", "2"):
        J["elbow" + k] = _add(J["shoulder"], _dir(s["uarm" + k]), LEN["uarm"])
        J["wrist" + k] = _add(J["elbow" + k], _dir(s["farm" + k]), LEN["farm"])
        J["knee" + k] = _add(J["hip"], _dir(s["thigh" + k]), LEN["thigh"])
        J["ankle" + k] = _add(J["knee" + k], _dir(s["shin" + k]), LEN["shin"])
        J["toe" + k] = _add(J["ankle" + k], _dir(s["foot" + k]), LEN["foot"])
    return J


def _pose(fig, f):
    s = {"torso": 0, "shrug": 0, "uarm": 180, "farm": 180, "thigh": 180, "shin": 180, "foot": 95, **f}
    if f.get("neck") is None:
        s["neck"] = s["torso"]
    for k in ("uarm", "farm", "thigh", "shin", "foot"):
        if f.get(k + "2") is None:
            s[k + "2"] = s[k]
    s["at"] = f.get("at") or [0, 0]
    J = _joints(fig.get("root"), s)
    for tip, (frm, a1, a2, kind) in LIMBS.items():
        near, t = tip.rstrip("2"), f.get(tip + "T")
        if not t and tip != near and f.get(near + "T") and f.get(a1) is None:
            t = f[near + "T"]
        if t:
            lens = (LEN["uarm"], LEN["farm"]) if kind == "Arm" else (LEN["thigh"], LEN["shin"])
            hint = f.get("bend" + kind) or fig.get("bend" + kind) or ("left" if kind == "Arm" else "right")
            s[a1], s[a2] = _ik(J[frm], t, *lens, hint)
    return _joints(fig.get("root"), s)


def figure_html(cat: dict, fid: str, muscles: list) -> str:
    """Las posiciones clave del monigote, quietas, como SVG."""
    fig = cat["figures"][fid]
    frames = fig["frames"] if not fig.get("loop") else [fig["frames"][0], fig["frames"][len(fig["frames"]) // 2]]
    poses = [_pose(fig, f) for f in frames]
    pts = [q for J in poses for q in J.values()]
    pts += [(J["head"][0] + dx, J["head"][1] + dy) for J in poses for dx in (-9, 9) for dy in (-9, 9)]
    for pr in fig.get("props") or []:
        if pr["t"] == "line":
            pts += [tuple(pr["p"][:2]), tuple(pr["p"][2:])]
        elif pr["t"] == "circle":
            x, y, r = pr["p"]
            pts += [(x - r, y - r), (x + r, y + r)]
        elif pr["t"] == "band":
            pts.append(tuple(pr["to"]))
        elif pr["t"] == "floor":
            pts.append((pts[0][0], 2))
    x0, y0 = min(q[0] for q in pts) - 10, min(q[1] for q in pts) - 10
    w, h = max(q[0] for q in pts) - x0 + 10, max(q[1] for q in pts) - y0 + 10
    ln = lambda a, b, extra="": f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}"{extra}/>'
    out = []
    for i, J in enumerate(poses):
        seg = {"torso": (J["hip"], J["base"]), "neck": (J["base"], J["neck"])}
        for k in ("", "2"):
            seg.update({"uarm" + k: (J["shoulder"], J["elbow" + k]), "farm" + k: (J["elbow" + k], J["wrist" + k]),
                        "thigh" + k: (J["hip"], J["knee" + k]), "shin" + k: (J["knee" + k], J["ankle" + k]), "foot" + k: (J["ankle" + k], J["toe" + k])})
        props, dyn, mus = [], [], {"far": [], "near": []}
        for pr in fig.get("props") or []:
            if pr["t"] == "floor":
                props.append(f'<line x1="{x0:.1f}" y1="0" x2="{x0 + w:.1f}" y2="0" class="floor"/>')
            elif pr["t"] == "line":
                props.append(ln(pr["p"][:2], pr["p"][2:], f' stroke-width="{pr.get("w", 2.5)}"'))
            elif pr["t"] == "circle":
                props.append('<circle cx="{}" cy="{}" r="{}"/>'.format(*pr["p"]))
            elif pr["t"] == "band":
                props.append(ln(J[pr.get("at", "wrist")], pr["to"], ' stroke-dasharray="3 2"'))
            elif pr["t"] == "dumbbell":
                wr, el = J[pr.get("at", "wrist")], J[pr.get("at", "wrist").replace("wrist", "elbow")]
                n = math.hypot(wr[0] - el[0], wr[1] - el[1]) or 1
                v = (0, 7) if pr.get("upright") else (-(wr[1] - el[1]) / n * 7, (wr[0] - el[0]) / n * 7)
                a, b = (wr[0] - v[0], wr[1] - v[1]), (wr[0] + v[0], wr[1] + v[1])
                dyn.append(f'<g class="db">{ln(a, b, " stroke-width=\"3.5\"")}<circle cx="{a[0]:.1f}" cy="{a[1]:.1f}" r="4"/><circle cx="{b[0]:.1f}" cy="{b[1]:.1f}" r="4"/></g>')
        for mid in muscles:
            m = cat["muscles"].get(mid)
            if not m:
                continue
            for far in ((False,) if m["seg"] == "torso" else (True, False)):
                P, Q = seg[m["seg"] + ("2" if far else "")]
                length = math.hypot(Q[0] - P[0], Q[1] - P[1]) or 1
                d = ((Q[0] - P[0]) / length, (Q[1] - P[1]) / length)
                off = m["side"] * (6 if m["seg"] == "torso" else 5)
                nv = (d[1] * off, -d[0] * off)
                width = (8 if m["seg"] == "torso" else 7) if m["side"] else 11
                a = (P[0] + d[0] * length * m["a"] + nv[0], P[1] + d[1] * length * m["a"] + nv[1])
                b = (P[0] + d[0] * length * m["b"] + nv[0], P[1] + d[1] * length * m["b"] + nv[1])
                mus["far" if far else "near"].append(ln(a, b, f' stroke-width="{width}"'))
        far_b = "".join(ln(*seg[n], ' stroke-width="5"') for n in ("uarm2", "farm2", "thigh2", "shin2", "foot2"))
        near_b = "".join(ln(*seg[n], f' stroke-width="{7 if n == "torso" else 5}"') for n in ("thigh", "shin", "foot", "torso", "neck", "uarm", "farm"))
        svg = (f'<svg viewBox="{x0:.1f} {y0:.1f} {w:.1f} {h:.1f}" class="fig-svg" role="img" aria-label="{H.escape(fig["name"])}">'
               f'<g class="prop">{"".join(props)}</g><g class="mus far">{"".join(mus["far"])}</g><g class="bone far">{far_b}</g>'
               f'<g class="mus">{"".join(mus["near"])}</g><g class="bone">{near_b}<circle cx="{J["head"][0]:.1f}" cy="{J["head"][1]:.1f}" r="9" class="head"/></g>{"".join(dyn)}</svg>')
        label = frames[i].get("label") if not fig.get("loop") else None
        cap = f"<figcaption>{i + 1}. {H.escape(label)}</figcaption>" if label and len(frames) > 1 else ""
        out.append(f"<figure>{svg}{cap}</figure>")
    single = fig["frames"][0].get("label") if len(frames) == 1 else fig.get("label")
    chips = "".join(f'<span class="mchip">{H.escape(cat["muscles"][m]["name"])}</span>' for m in muscles if m in cat["muscles"])
    return (f'<div class="figbox">{"".join(out)}</div>' + (f'<p class="figlabel">{H.escape(single)}</p>' if single else "")
            + (f'<p class="lbl">Músculos que trabajan:</p><div class="mchips">{chips}</div>' if chips else ""))


def effort_words(n, strength: bool) -> str:
    n = round(number(n) or 0)
    if not n:
        return ""
    label = "muy fácil" if n <= 2 else "suave" if n <= 4 else "moderado" if n <= 6 else "duro" if n <= 8 else "muy duro" if n == 9 else "máximo"
    left = 10 - n
    if strength:
        tail = ("para con margen, sintiendo que podrías hacer 4 o más" if left >= 4
                else f"para cuando sientas que podrías hacer {left} más" if left >= 1 else "hasta que no salga ni una más")
    else:
        tail = ("podrías ir cantando" if n <= 2 else "puedes charlar con frases largas" if n <= 4 else "puedes hablar con frases cortas"
                if n <= 6 else "solo te salen unas palabras" if n <= 8 else "no puedes hablar")
    return f"Esfuerzo {n} de 10 ({label}): {tail}."


def _dur(t) -> str:
    t = int(number(t) or 0)
    return f"{t // 60} min" if t >= 60 and t % 60 == 0 else f"{t // 60}:{t % 60:02d}" if t > 60 else f"{t} s"


def static_html(s: dict) -> str:
    """La sesión entera en HTML fijo: lo que se ve si el visor no ejecuta JavaScript (p. ej. la app de ChatGPT en el móvil)."""
    e, cat = H.escape, figures()
    day = to_date(s.get("date"))
    when = f"{WEEKDAYS[day.weekday()]}, {day.day} de {MONTHS[day.month - 1]}" if day else ""
    eff = round(number(s.get("effort")) or 0)
    chips = [c for c in (when, s.get("place"), effort_words(eff, False).split(":")[0] if eff else "") if c]
    out = [f'<div class="top"><h1>{e(str(s.get("title") or "Sesión"))}</h1><div class="meta">~{number(s.get("duration_min")) or "?":g} min</div></div>' if number(s.get("duration_min")) else
           f'<div class="top"><h1>{e(str(s.get("title") or "Sesión"))}</h1></div>',
           '<section class="card"><div class="tag">' + ("Día de test" if s.get("type") == "test" else "Tu sesión") + "</div>",
           '<div class="chips">' + "".join(f'<span class="chip">{e(str(c))}</span>' for c in chips) + "</div>"]
    if s.get("why"):
        out.append(f'<p class="note">{e(str(s["why"]))}</p>')
    out.append('<p class="note"><b>Versión sin animaciones.</b> Esta app no muestra la guía interactiva (temporizador, voz y monigote en movimiento). '
               "Para usarla completa, abre este archivo con el navegador (Safari o Chrome).</p></section>")
    for b in s.get("blocks") or []:
        b = b or {}
        rounds = int(number(b.get("rounds")) or 1)
        head = e(str(b.get("name") or "Bloque")) + (f" <small>{rounds} rondas</small>" if rounds > 1 else "")
        out.append(f'<section class="sblk"><h2>{head}</h2>')
        if b.get("why"):
            out.append(f'<p class="why">{e(str(b["why"]))}</p>')
        for ex in b.get("exercises") or []:
            if not isinstance(ex, dict):
                continue
            reps, sets = ex.get("reps"), int(number(ex.get("sets")) or 1)
            times = f"{rounds} × " if rounds > 1 else f"{sets} × " if sets > 1 else ""
            if ex.get("test"):
                unit = describe(ex["test"])[1]
                amt = f"Test: apunta tu resultado ({ {'ppm': 'pulsaciones por minuto', 'W': 'vatios', 'rep.': 'repeticiones', 's': 'segundos', 'm': 'metros'}.get(unit, unit)})"
            elif reps not in (None, ""):
                nums = re.findall(r"\d+(?:[.,]\d+)?", str(reps))
                big = f"{nums[0]}–{nums[-1]}" if len(nums) >= 2 else nums[0] if nums else str(reps)
                extra = re.sub(r"\d+(?:[.,]\d+)?(\s*[-–]\s*\d+(?:[.,]\d+)?)?", "", str(reps)).strip()
                amt = f"{times}{big} repeticiones" + (f" {extra}" if extra else "")
            elif ex.get("seconds") not in (None, ""):
                amt = times + (f"{ex['seconds']} s" if re.search(r"\d\s*[-–]\s*\d", str(ex["seconds"])) else _dur(ex["seconds"]))
            elif ex.get("minutes") not in (None, ""):
                amt = times + f"{ex['minutes']} min"
            else:
                amt = ""
            bits = [amt] + ([f"con {ex['load']}"] if ex.get("load") else []) + ([f"descanso {_dur(ex['rest_s'])}"] if ex.get("rest_s") else [])
            out.append(f'<article class="sx"><h3>{e(str(ex.get("name") or "Ejercicio"))}</h3><p class="amt">{e(" · ".join(x for x in bits if x))}</p>')
            if ex.get("effort"):
                out.append(f'<p class="note">{e(effort_words(ex["effort"], reps not in (None, "")))}</p>')
            steps = [str(x) for x in as_list(ex.get("how"))]
            if steps:
                out.append("<ol>" + "".join(f"<li>{e(x)}</li>" for x in steps) + "</ol>")
            if ex.get("notes"):
                out.append(f'<p class="note">{e(str(ex["notes"]))}</p>')
            if ex.get("alt"):
                out.append(f'<p class="note"><b>Si no te sale o te molesta:</b> {e(str(ex["alt"]))}</p>')
            fid = figure_for(ex, cat)
            if fid:
                muscles = [m for m in (as_list(ex.get("muscles")) or cat["figures"][fid].get("muscles") or []) if m in cat["muscles"]]
                out.append(figure_html(cat, fid, muscles))
            out.append("</article>")
        rests = ([f"Entre rondas: descanso {_dur(b['rest_s'])}"] if rounds > 1 and b.get("rest_s") else []) + \
                ([f"Al acabar el bloque: descanso {_dur(b['rest_after_s'])}"] if b.get("rest_after_s") else [])
        if rests:
            out.append(f'<p class="why">{e(" · ".join(rests))}</p>')
        out.append("</section>")
    out.append('<p class="note">Al acabar, el coach te preguntará cómo te ha ido: si la hiciste entera, cuánto te costó del 1 al 10, si te dolió algo y tus repeticiones.</p>')
    return "\n".join(out)


# ── visor HTML ──────────────────────────────────────────────────────────────
def render(path: Path, s: dict) -> Path:
    html = TEMPLATE.read_text(encoding="utf-8")
    data = json.dumps(s, ensure_ascii=False, default=str).replace("</", "<\\/")
    html, n = re.subn(r'(<script id="session-data" type="application/json">).*?(</script>)',
                      lambda m: m.group(1) + data + m.group(2), html, count=1, flags=re.S)
    if n != 1:
        sys.exit(f"{TEMPLATE} no tiene <script id=\"session-data\">")
    figs = json.dumps(json.loads(FIGURES.read_text(encoding="utf-8")), ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    html = re.sub(r'(<script id="figures-data" type="application/json">).*?(</script>)',
                  lambda m: m.group(1) + figs + m.group(2), html, count=1, flags=re.S)
    html, n = re.subn(r'(<div id="static" class="wrap">).*?(</div><!-- /static -->)',
                      lambda m: m.group(1) + static_html(s) + m.group(2), html, count=1, flags=re.S)
    if n != 1:
        sys.exit(f"{TEMPLATE} no tiene <div id=\"static\">")
    out = path.with_suffix(".html")
    out.write_text(html, encoding="utf-8")
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=["check", "render", "progress", "figures"])
    ap.add_argument("session", nargs="?", help="fecha AAAA-MM-DD o ruta a la sesión .yaml")
    ap.add_argument("--root", type=Path, default=REPO, help="carpeta del atleta")
    ap.add_argument("--force", action="store_true", help="genera el HTML aunque haya errores")
    args = ap.parse_args()
    root = args.root.resolve()

    if args.command == "figures":
        cat = figures()
        print("figure                 movimiento                              músculos por defecto")
        for k, f in cat["figures"].items():
            print(f"{k:<22} {f.get('name', ''):<39} {', '.join(f.get('muscles') or [])}")
        print("\nmuscles: " + ", ".join(f"{k} ({m['name']})" for k, m in cat["muscles"].items()))
        return
    if args.command == "progress":
        tests = load_json(root / "tests.json")
        if "_error" in tests:
            sys.exit(f"tests.json: {tests['_error']}")
        progress(tests)
        return
    if args.command == "render" and not args.session:
        ap.error("render necesita una sesión")

    rep = Report()
    profile = check_profile(root, rep)
    session, path = None, None
    if args.session:
        path = Path(args.session)
        if path.suffix != ".yaml":
            path = root / "sessions" / f"{args.session}.yaml"
        session = check_session(path, profile, rep)
    day = to_date((session or {}).get("date")) or dt.date.today()
    check_status(profile, root, day, rep, session)
    rep.show()

    if args.command == "render" and session:
        if rep.errors and not args.force:
            sys.exit("No se genera el HTML: corrige los errores (o usa --force).")
        print(f"→ {render(path, session)}")
    sys.exit(1 if rep.errors else 0)


if __name__ == "__main__":
    main()
