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
