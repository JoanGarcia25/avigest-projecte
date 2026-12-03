# Pendents Humans (`PENDENTS_HUMANS.md`)

Llista de verificacions, dades reals i accions que requereixen intervenció humana:

1. **Secrets a l'historial de Git:** Hi ha contrasenyes de laboratori antigues en commits anteriors (`avigest_secret_2026`, `root_secret_2026`, `admin_ldap_pass_2026`). Cal rotar-les abans de qualsevol desplegament real.
2. **Prova de sintaxi SQL i `docker compose up`:** El sandbox no permet accedir al socket/config de Docker (`C:\Users\Mariam\.docker\config.json: Access is denied`). Cal executar en local:
   ```powershell
   cd docker
   cp .env.example .env
   docker compose up -d
   ```
   i verificar que `01_esquema.sql`, `02_triggers_procedures.sql` i `04_usuaris_rols_bd.sql` carreguen sense errors, i que `avigest_consulta` no pot fer `CALL sp_set_tenant(...)`.
3. **Preus i especificacions pendents de verificar:** Es marcaran amb `[VERIFICAR-HUMÀ: ...]` als documents E2/E3.
4. **Dates de defensa:** L'enunciat oficial fixa el 30 d'abril per a tot el projecte, però el calendari escolar acaba la 3a avaluació el 20/05/2027. Confirmar amb el professor la data exacta de defensa.
5. **Diari de treball:** Completar les hores reals dedicades per cada alumne a cada sessió.
6. **Advantech UNO-2271G:** Verificar CPU exacta i grau de protecció IP a la fitxa tècnica oficial del fabricant.
7. **Preus i càlculs E3:** Executar `python docs/E3_pla_intervencio/calculs_pressupost.py` en local i verificar tots els preus unitaris amb enllaços i data de consulta.
8. **Diari de treball (`docs/diari_treball/diari_treball.md`):** Revisar i substituir qualsevol hora idèntica o estimada per les hores reals dedicades per cada alumne.
9. **Declaració d'IA:** Afegir qualsevol altra eina d'IA utilitzada prèviament per l'equip a `docs/plantilles/declaracio_ia_annex.md` i a la bibliografia.
