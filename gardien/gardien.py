# -*- coding: utf-8 -*-
# Gardien Programme Avenir : bloque les jeux et Discord tant que l'exo du jour
# n'est pas repondu. Lis data.json (l'app Programme Avenir) toutes les 30 s.
# Debloquage automatique : reponse corrige = days[date]=true, ou garde-fou 12 h.
import json, os, subprocess, time, urllib.request
from datetime import datetime

DATA_URL = "https://raw.githubusercontent.com/Toutic/toutic/gh-pages/programme-avenir/data.json"
APPS_URL = "https://raw.githubusercontent.com/toutic/programme-avenir/master/gardien/locked_apps.json"
APPS_DEFAULT = ["discord.exe", "steam.exe"]
BASE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(BASE, "gardien_state.json")
LOG = os.path.join(BASE, "gardien.log")
CYCLE = 30
MAX_LOCK = 12 * 3600
NO_WINDOW = 0x08000000


def log(msg):
    try:
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(datetime.now().strftime("%Y-%m-%d %H:%M:%S") + " " + msg + "\n")
    except Exception:
        pass


def fetch(url, timeout=10):
    req = urllib.request.Request(url, headers={"User-Agent": "gardien/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)


def load_state():
    try:
        with open(STATE, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}


def save_state(s):
    try:
        with open(STATE, "w", encoding="utf-8") as f:
            json.dump(s, f)
    except Exception:
        pass


def kill(names):
    for n in names:
        subprocess.run(["taskkill", "/F", "/IM", n, "/T"],
                       creationflags=NO_WINDOW,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def main():
    log("gardien demarre")
    apps = None
    apps_at = 0
    while True:
        try:
            data = fetch(DATA_URL)
            today = datetime.now().strftime("%Y-%m-%d")
            days = data.get("days") or {}
            ex = data.get("exercise") or {}
            answered = bool(days.get(today))
            exo_today = (ex.get("sent") == today)
            now = time.time()
            if now - apps_at > 3600 or apps is None:
                try:
                    apps = fetch(APPS_URL).get("block", APPS_DEFAULT)
                    apps_at = now
                    log("liste apps chargee : %d programmes" % len(apps))
                except Exception:
                    pass
            st = load_state()
            if answered or not exo_today:
                if st.get("locked"):
                    log("debloque (exo fait ou pas d'exo du jour)")
                save_state({"locked": False})
            else:
                lock_start = st.get("lock_start") or now
                if now - lock_start > MAX_LOCK:
                    log("garde-fou 12 h atteint : debloquage auto")
                    save_state({"locked": False})
                else:
                    if not st.get("locked"):
                        log("verrouillage : exo du jour non fait")
                    save_state({"locked": True, "lock_start": lock_start})
                    if apps:
                        kill(apps)
        except Exception as e:
            log("erreur (pas de blocage ce cycle) : %s" % e)
        time.sleep(CYCLE)


if __name__ == "__main__":
    main()
