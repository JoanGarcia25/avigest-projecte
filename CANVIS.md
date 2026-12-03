# Registre de Canvis (Ús d'IA — Antigravity)

Aquest document registra tots els canvis realitzats sobre el repositori per garantir la traçabilitat i la defensa oral.

## Bloc 1 — Errors tècnics (prioritat màxima)
- **BD / SQL (`bd/sql/01_esquema.sql`, `02_triggers_procedures.sql`, `04_usuaris_rols_bd.sql` i `docker/initdb/`):**
  - Afegida taula `sessio_tenant` i procediment `sp_set_tenant` amb `SQL SECURITY DEFINER` per evitar que `avigest_consulta` pugui manipular `@app_current_tenant_id`.
  - Afegida taula `regles_llindar` per modelar llindars dinàmics per edat del lot (RD 692/2010) i actualitzat `trg_control_llindars_sensor`.
  - Afegida taula `auditoria_accessos` per registrar logins i canvis de tenant.
  - Eliminat `GRANT ALL PRIVILEGES` d'`avigest_app` i definits rols de mínim privilegi (`avigest_admin`, `avigest_portal`, `avigest_consulta`, `avigest_iot`, `avigest_backup`) sense contrasenyes en clar (ús de variables d'entorn i `docker/.env.example`).
  - *Verificació:* Pendent d'executar `docker compose up` fora del sandbox (vegeu `PENDENTS_HUMANS.md`).
- **Backups (`infra/backups-prd/backup_avigest.sh`):**
  - Eliminades contrasenyes en clar; afegit suport per `.my.cnf` / variables d'entorn i exportació de `config.xml` d'OPNsense.
- **Tallafocs (`infra/dmz-tallafocs/firewall_regles.sh`):**
  - Unificat MQTT 1883 dins WireGuard, documentat ordre R-08 abans de R-09, i afegides regles DNS (53), NTP (123) i SSH (22) només des de gestió.
- **Automatització (`scripts/automatitzacio-granges/alta_granja.sh`, `baixa_granja.sh`):**
  - Unificada fórmula VPN `10.0.100.<10 + (id - 1) * 10>` i creat `baixa_granja.sh` (baixa lògica per defecte, `--hard` opcional).

## Bloc 2 — Forats respecte a la guia (E2)
- **Fitxes de decisió (`docs/fitxes_decisio/`):** Creades `FD07_topologia_xarxa.md`, `FD08_raid_redundancia.md`, `FD09_gateway_granja.md`, `FD10_aillament_multitenant.md` i `FD11_acces_clients_mtls.md` seguint la plantilla oficial de la guia.
- **Auditoria d'accessos (`bd/sql/05_vistes_consultes_comparatives.sql`):** Afegida vista `v_auditoria_accessos`.
- **Notificacions (`iot/ingestio/notificador_alarmes.py`):** Implementat servei mínim Python de consulta d'alarmes i enviament a webhook.
- **Automatització (`scripts/automatitzacio-granges/test_alta_baixa.sh`):** Afegit script de prova automàtica d'alta i baixa de granja.

## Bloc 3 — IoT
- **Arquitectura IoT (`iot/comunicacions/arquitectura_flux_dades.md`):** Unificat rol de l'ESP32 (gateway de nau Modbus RTU/RS485 → MQTT), justificació numèrica de LoRaWAN, afegits sensors NH₃/CO₂ (RD 692/2010), estació exterior, tall elèctric i actuadors, balanç de RAM del gateway (4 GB) i sincronització de llindars per MQTT retingut.

## Bloc 4 — E3 (Pla d'intervenció)
- **Pressupost (`docs/E3_pla_intervencio/calculs_pressupost.py`):** Creat script de càlculs amb CapEx Seu, CapEx Granja (incloent nous sensors NH₃/estació exterior/tall elèctric), R+D intern, contingències (10%), IVA (21%), OpEx i ROI.
- **Plantilles (`docs/plantilles/`):** Creades `acta_reunio.md` i `fitxa_decisio_plantilla.md`.

## Bloc 5 — Diari, IA i Bibliografia
- **Plantilles (`docs/plantilles/`):** Creades `diari_treball_plantilla.md` (amb totes les columnes de l'enunciat) i `declaracio_ia_annex.md` (incloent aquesta revisió amb Antigravity).

## Bloc 6 — Format, entrega i revisió final
- **Revisió final (`REVISIO_FINAL.md`):** Generada taula de comprovació ✔/✘ de tots els requeriments i objectes del repositori.
- **Gantt diari (`docs/diagrames/gantt_diari.md`):** Creat diagrama de Gantt amb granularitat diària (`YYYY-MM-DD`) basat en les sessions reals del diari de treball i el calendari escolar 2026–2027.
