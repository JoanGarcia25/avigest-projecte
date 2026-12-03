# Revisió Final del Projecte AviGest S.L. (Punt 6.3)

| Comprovació | Estat | Detall / Evidència |
| :--- | :---: | :--- |
| **R1 (Alta i baixa de clients/granges)** | ✔ | `scripts/automatitzacio-granges/alta_granja.sh`, `baixa_granja.sh`, `test_alta_baixa.sh` |
| **R2 (Gestió d'usuaris i rols)** | ✔ | `bd/sql/04_usuaris_rols_bd.sql` (`avigest_admin`, `avigest_portal`, `avigest_consulta`, `avigest_iot`, `avigest_backup`) + `infra/ldap/ldif/` |
| **R3 (Aïllament multitenant)** | ✔ | `sessio_tenant` + `sp_set_tenant` (`SQL SECURITY DEFINER`) + vistes `v_tenant_*` a `bd/sql/` |
| **R4 (Registre i consulta de sensors)** | ✔ | `lectures_sensors` a `bd/sql/01_esquema.sql` + `iot/ingestio/mqtt_a_mariadb.py` |
| **R5 (Llindars dinàmics i actuadors)** | ✔ | `regles_llindar` + `trg_control_llindars_sensor` a `bd/sql/02_triggers_procedures.sql` |
| **R6 (Històric de lots)** | ✔ | `lots_crianca` a `bd/sql/01_esquema.sql` |
| **R7 (Alarmes i notificacions)** | ✔ | `alarmes_incidencies` + `iot/ingestio/notificador_alarmes.py` |
| **Auditoria d'accessos** | ✔ | `auditoria_accessos` + `v_auditoria_accessos` a `bd/sql/05_vistes_consultes_comparatives.sql` |
| **Tallafocs i DMZ** | ✔ | `infra/dmz-tallafocs/firewall_regles.sh` (WAN/DMZ/LAN/VPN, MQTT 1883, DNS, NTP, SSH) |
| **Còpies de seguretat (3-2-1)** | ✔ | `infra/backups-prd/backup_avigest.sh` (MariaDB, LDAP, `config.xml` OPNsense, sense secrets en clar) |
| **Fitxes de decisió (FD01–FD11)** | ✔ | `docs/fitxes_decisio/FD01_*.md` a `FD11_*.md` |
| **`docker compose up` i proves SQL** | ✘ | Bloquejat pel sandbox (`C:\Users\Mariam\.docker\config.json: Access is denied`). Pendent d'executar en local (`PENDENTS_HUMANS.md`). |
| **Execució `calculs_pressupost.py`** | ✘ | Bloquejat pel sandbox (`python.exe` sense accés). Pendent d'executar en local (`PENDENTS_HUMANS.md`). |
| **Regeneració de PDFs i `git commit`** | ✘ | Bloquejat pel sandbox (`.git/index.lock: Permission denied`). Pendent d'executar en local. |
