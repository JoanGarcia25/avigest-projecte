#!/usr/bin/env python3
"""
AviGest S.L. — Servei mínim de notificació d'alarmes (Requeriment R7)
Llegeix les alarmes noves de MariaDB (alarmes_incidencies) i envia un avís
a un webhook (Telegram / Slack / genèric) amb control anti-spam.
"""
import os
import time
import json
import urllib.request
import mysql.connector

DB_HOST = os.getenv("DB_HOST", "mariadb")
DB_PORT = int(os.getenv("DB_PORT", "3306"))
DB_USER = os.getenv("DB_USER", "avigest_portal")
DB_PASS = os.getenv("DB_PASSWORD", "")
DB_NAME = os.getenv("DB_NAME", "avigest_db")
WEBHOOK_URL = os.getenv("ALERT_WEBHOOK_URL", "")
POLL_SECONDS = int(os.getenv("POLL_SECONDS", "30"))

notified_ids = set()

def send_webhook(msg: str):
    if not WEBHOOK_URL:
        print(f"[SIMULACIÓ NOTIFICACIÓ] {msg}")
        return
    req = urllib.request.Request(
        WEBHOOK_URL,
        data=json.dumps({"text": msg}).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=5) as resp:
        print(f"[WEBHOOK {resp.status}] Enviat: {msg}")

def main():
    while True:
        try:
            conn = mysql.connector.connect(
                host=DB_HOST, port=DB_PORT, user=DB_USER, password=DB_PASS, database=DB_NAME
            )
            cur = conn.cursor(dictionary=True)
            cur.execute(
                "SELECT id_alarma, id_nau, nivell_gravetat, missatge, data_hora "
                "FROM alarmes_incidencies WHERE resolta = FALSE ORDER BY data_hora DESC LIMIT 20"
            )
            for row in cur.fetchall():
                if row["id_alarma"] not in notified_ids:
                    send_webhook(
                        f"[{row['nivell_gravetat'].upper()}] Nau {row['id_nau']}: {row['missatge']}"
                    )
                    notified_ids.add(row["id_alarma"])
            cur.close()
            conn.close()
        except Exception as exc:
            print(f"[ERROR] {exc}")
        time.sleep(POLL_SECONDS)

if __name__ == "__main__":
    main()
