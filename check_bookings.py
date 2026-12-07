import json, os, urllib.request, urllib.parse
from datetime import date, datetime, timedelta, timezone
from icalendar import Calendar, Event

BOOKING_ICAL = os.environ["BOOKING_ICAL_URL"]
WA_PHONE = os.environ["WHATSAPP_PHONE"]
WA_KEY = os.environ["CALLMEBOT_APIKEY"]

SEEN_FILE = "seen.json"
ACTIVE_FILE = "active.json"
BLOCK_FILE = "docs/blocked.ics"


def fetch_bookings():
    data = urllib.request.urlopen(BOOKING_ICAL).read()
    cal = Calendar.from_ical(data)
    out = []
    for ev in cal.walk("VEVENT"):
        out.append({
            "uid": str(ev.get("UID")),
            "start": ev.get("DTSTART").dt,
            "end": ev.get("DTEND").dt,
        })
    return out


def send_email(subject, text):
    # Envoie maintenant par WhatsApp (CallMeBot) au lieu du mail
    message = f"*{subject}*\n{text}"
    params = urllib.parse.urlencode({
        "phone": WA_PHONE,
        "text": message,
        "apikey": WA_KEY,
    })
    url = f"https://api.callmebot.com/whatsapp.php?{params}"
    try:
        urllib.request.urlopen(url, timeout=30).read()
    except Exception as e:
        print(f"Erreur WhatsApp : {e}")


def overlaps(a_start, a_end, b_start, b_end):
    return a_start < b_end and b_start < a_end


# Booking réémet chaque jour un nouvel UID pour un séjour en cours (date de
# début = aujourd'hui) : on identifie donc une réservation par sa date de
# check-out, pas par son UID.
# Booking ajoute aussi des « fermetures » automatiques très loin dans le futur
# (fenêtre glissante ~18 mois) : on les ignore pour les notifications.
HORIZON_DAYS = 365   # check-in plus loin que ça = pas une vraie réservation
MAX_NIGHTS = 30      # séjour plus long que ça = période fermée


def is_real(b, today):
    nights = (b["end"] - b["start"]).days
    return (b["start"] - today).days <= HORIZON_DAYS and nights <= MAX_NIGHTS


def load_state(bookings, today):
    raw = json.load(open(SEEN_FILE)) if os.path.exists(SEEN_FILE) else None
    if isinstance(raw, dict):
        return raw
    # Ancien format (liste d'UID) : on reprend les check-out actuels sans
    # renvoyer de messages.
    return {
        "checkouts": sorted({b["end"].isoformat()[:10] for b in bookings
                            if is_real(b, today)}),
        "alerts": [],
        "migrated": True,   # 1er passage : pas de renvoi des alertes déjà faites
    }


def main():
    bookings = fetch_bookings()
    today = date.today()
    today_s = today.isoformat()
    state = load_state(bookings, today)
    seen_co = set(state["checkouts"])
    alerts = set(state["alerts"])
    silent_alerts = state.get("migrated", False)

    old_active = json.load(open(ACTIVE_FILE)) if os.path.exists(ACTIVE_FILE) else {}
    if isinstance(old_active, dict):
        old_ends = {v["end"] if isinstance(v, dict) else k for k, v in old_active.items()}
    else:
        old_ends = set(old_active)

    real = [b for b in bookings if is_real(b, today)]
    current_ends = {b["end"].isoformat()[:10] for b in real}

    # Réservations annulées (check-out disparu du calendrier)
    for end in sorted(old_ends - current_ends):
        if end > today_s and end in seen_co:
            co = date.fromisoformat(end).strftime("%d/%m/%Y")
            send_email("Réservation annulée",
                       f"Bonjour, la réservation avec check-out le {co} "
                       f"a été annulée. Pas besoin de prévoir le nettoyage "
                       f"ce jour-là. Merci !")
            seen_co.discard(end)

    # Nouvelles réservations (nouveau check-out)
    for end in sorted(current_ends - seen_co):
        co = date.fromisoformat(end).strftime("%d/%m/%Y")
        send_email("Nouvelle réservation Booking",
                   f"Bonjour, on a un nouveau check-out le {co}. "
                   f"Est-ce que vous pouvez prévoir un nettoyage "
                   f"pour ce jour-là ? Merci !")
        seen_co.add(end)

    cal = Calendar()
    cal.add("prodid", "-//Blocage menage//FR")
    cal.add("version", "2.0")
    for b in bookings:
        blocks = [
            ("avant", b["start"] - timedelta(days=1), b["start"]),
            ("apres", b["end"], b["end"] + timedelta(days=2)),
        ]
        for label, s, e in blocks:
            conflict = any(
                o["uid"] != b["uid"] and overlaps(s, e, o["start"], o["end"])
                for o in bookings
            )
            if conflict:
                key = f"alert-{s.isoformat()[:10]}-{label}"
                # Pas d'alerte pour un séjour déjà commencé ou une fermeture
                if b["start"] > today and is_real(b, today) and key not in alerts:
                    if not silent_alerts:
                        send_email("Blocage impossible",
                            f"Le blocage {label} la réservation "
                            f"du {b['start'].strftime('%d/%m/%Y')} au "
                            f"{b['end'].strftime('%d/%m/%Y')} n'a pas pu "
                            f"se faire : ces jours sont déjà réservés.")
                    alerts.add(key)
                continue
            ev = Event()
            ev.add("uid", f"{b['uid']}-block-{label}")
            ev.add("dtstamp", datetime.now(timezone.utc))
            ev.add("summary", f"Bloque {label}")
            ev.add("dtstart", s)
            ev.add("dtend", e)
            cal.add_component(ev)

    # On oublie les check-out passés pour garder les fichiers petits
    seen_co = {e for e in seen_co if e >= today_s}
    os.makedirs("docs", exist_ok=True)
    open(BLOCK_FILE, "wb").write(cal.to_ical())
    json.dump({"checkouts": sorted(seen_co), "alerts": sorted(alerts)},
              open(SEEN_FILE, "w"))
    json.dump(sorted(current_ends), open(ACTIVE_FILE, "w"))


if __name__ == "__main__":
    main()
