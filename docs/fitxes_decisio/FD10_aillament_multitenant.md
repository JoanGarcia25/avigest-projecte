# FD10 — Mètode d'Aïllament Multitenant a MariaDB

| Camp | Contingut |
| :--- | :--- |
| **Decisió** | Mecanisme per garantir que cada client/granja només veu les seves dades a MariaDB 10.11 (R3). |
| **Context i criteris** | MariaDB 10.11 no disposa de Row Level Security (RLS) natiu com PostgreSQL. L'ús simple de `@app_current_tenant_id` permetria a qualsevol sessió fer `SET @app_current_tenant_id = X`. |
| **Alternativa A** | Un usuari de BD per tenant amb `GRANT` sobre vistes dedicades. **Pros:** aïllament natiu per compte. **Contres:** proliferació d'usuaris SQL en donar d'alta granges noves. |
| **Alternativa B** | Vistes `SQL SECURITY DEFINER` filtrades per `CONNECTION_ID()` contra una taula `sessio_tenant` gestionada només per `sp_set_tenant` (`avigest_portal`), bloquejant `avigest_consulta` de taules base i de `sp_set_tenant`. **Pros:** aïllament real, no prolifera usuaris SQL, auditable. **Contres:** requereix que el portal cridi `sp_set_tenant` a l'inici de sessió. |
| **Decisió presa** | **Alternativa B**. |
| **Verificació** | Implementat a [01_esquema.sql](file:///c:/avigest-projecte/bd/sql/01_esquema.sql), [02_triggers_procedures.sql](file:///c:/avigest-projecte/bd/sql/02_triggers_procedures.sql) i [04_usuaris_rols_bd.sql](file:///c:/avigest-projecte/bd/sql/04_usuaris_rols_bd.sql). |
| **Fonts** | MariaDB 10.11 Knowledge Base — Views & Stored Programs Security. |
