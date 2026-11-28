#!/usr/bin/env python3
"""Valida el perfil y las sesiones, y genera el visor HTML.

  python3 scripts/coach.py check                 # perfil, plan y tests
  python3 scripts/coach.py check 2026-11-29      # + una sesión (fecha o ruta .yaml)
  python3 scripts/coach.py render 2026-11-29     # valida y genera sessions/2026-11-29.html

  --root DIR   carpeta del atleta (por defecto, la raíz del repo; p. ej. examples/ana)
  --force      genera el HTML aunque haya errores

Sale con código 1 si hay errores. Requiere PyYAML (pip install pyyaml).
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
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
    """Mayor número de un texto: "7-8" → 8, "40 min" → 40."""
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


def exercises(session):
    for block in session.get("blocks") or []:
        for ex in (block or {}).get("exercises") or []:
            if isinstance(ex, dict):
                yield ex


def session_load(s) -> float:
    """Carga = RPE × minutos (real si hay feedback, planificada si no)."""
    fb = s.get("feedback") or {}
    if fb.get("done") == "no":
        return 0
    rpe = number(fb.get("rpe")) or number(s.get("rpe")) or 0
    minutes = number(fb.get("minutes")) or number(s.get("duration_min")) or 0
    return rpe * minutes


def history(folder: Path, before: dt.date):
    out = []
    for f in sorted(folder.glob("*.yaml")):
        data = load(f)
        d = to_date(data.get("date")) or to_date(f.stem)
        if d and d < before:
            out.append((d, data))
    return sorted(out, key=lambda x: x[0])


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
    p = {name: load(root / f"{name}.yaml") for name in ("goals", "athlete", "material", "tests", "plan")}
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
        rep.info.append(f"Bloque: {get(plan, 'block.name')} · semana {week}/{f'{weeks:g}' if weeks else '?'}" + (" (descarga)" if deload else ""))
        if weeks and week > weeks:
            rep.warnings.append("plan.yaml: el bloque ha terminado → test y bloque nuevo")

    due = to_date(tests.get("next_due"))
    if not tests.get("results"):
        rep.warnings.append("tests.yaml: sin resultados → /test")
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
    blocks_min = sum(number((b or {}).get("minutes")) or 0 for b in s.get("blocks") or [])
    total = max(number(s.get("duration_min")) or 0, blocks_min)
    limit = number(avail.get("minutes_per_session"))
    if not total:
        rep.warnings.append("Sin duración (duration_min)")
    elif limit and total > limit:
        rep.errors.append(f"Dura {total:g} min y solo hay {limit:g} disponibles")
    if number(s.get("rpe")) is None:
        rep.warnings.append("Sin RPE objetivo de la sesión (rpe)")
    if not any(norm((b or {}).get("name")).startswith(("calent", "warm")) for b in s.get("blocks") or []):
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
    for ex in exercises(s):
        name = ex.get("name") or "?"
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
        rpe = number(ex.get("rpe"))
        if rpe is not None and not 1 <= rpe <= 10:
            rep.errors.append(f"'{name}': RPE {rpe:g} fuera de 1–10")
        elif rpe and beginner and rpe > 8:
            rep.warnings.append(f"'{name}': RPE {rpe:g} alto para alguien que nunca ha entrenado")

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
        rep.info.append(f"Carga 7 días: {week:.0f} (RPE×min; poco historial para comparar)")
        return
    base = sum(session_load(o) for o in before) / 3
    rep.info.append(f"Carga 7 días: {week:.0f} · media de las 3 semanas previas: {base:.0f}")
    if base and week > 1.3 * base:
        rep.warnings.append(f"Carga de 7 días {week / base:.2f} × la media previa (> 1,3)")


# ── visor HTML ──────────────────────────────────────────────────────────────
def render(path: Path, s: dict) -> Path:
    html = TEMPLATE.read_text(encoding="utf-8")
    data = json.dumps(s, ensure_ascii=False, default=str).replace("</", "<\\/")
    html, n = re.subn(r'(<script id="session-data" type="application/json">).*?(</script>)',
                      lambda m: m.group(1) + data + m.group(2), html, count=1, flags=re.S)
    if n != 1:
        sys.exit(f"{TEMPLATE} no tiene <script id=\"session-data\">")
    out = path.with_suffix(".html")
    out.write_text(html, encoding="utf-8")
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=["check", "render"])
    ap.add_argument("session", nargs="?", help="fecha AAAA-MM-DD o ruta a la sesión .yaml")
    ap.add_argument("--root", type=Path, default=REPO, help="carpeta del atleta")
    ap.add_argument("--force", action="store_true", help="genera el HTML aunque haya errores")
    args = ap.parse_args()
    if args.command == "render" and not args.session:
        ap.error("render necesita una sesión")

    root, rep = args.root.resolve(), Report()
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
