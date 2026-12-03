# Diagrama de Gantt Diari Complet — AviGest S.L. (2026–2027)

Granularitat diària amb responsables (`[Joan]`, `[Mariam]`), dependències i dies no lectius basats en el [Diari de Treball](../diari_treball/diari_treball.md) i el [Calendari Escolar 2026–2027](../Calendari-Escolar-2026-2027-Institut-Mollerussa.pdf).

```mermaid
gantt
    title Planificació Diària Completa — AviGest S.L. (14/09/2026 – 30/04/2027)
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m
    excludes    weekends

    section Fase 0-1: E0 i E1 (Realitzat)
    S1 E0 Constitució equip i rols (6h) [Joan+Mariam]       :done, s1, 2026-09-14, 1d
    S2 E1 Estudi necessitats sector (6h) [Joan+Mariam]      :done, s2, 2026-09-21, 1d
    S3 E1 Tancament i diapositives (6h) [Joan+Mariam]       :done, s3, 2026-09-28, 1d
    S4 E1 Defensa oral E1 (6h) [Joan+Mariam]                :done, s4, 2026-10-05, 1d
    Festiu El Pilar (0h)                                    :crit, f1, 2026-10-12, 1d

    section Fase 2-3: E2 i E3 (Realitzat)
    S5 POC SQL, LDAP, DMZ, IoT (6h) [Joan+Mariam]           :done, s5, 2026-10-19, 1d
    S6 Fitxes decisió FD01-06 i ER (6h) [Joan+Mariam]       :done, s6, 2026-10-26, 1d
    S7 Disseny xarxa i tallafocs (6h) [Joan]                :done, s7, 2026-11-02, 1d
    S8 SQL triggers, vistes i IoT (6h) [Mariam]             :done, s8, 2026-11-09, 1d
    S9 Backups PRD i pressupost E3 (6h) [Joan+Mariam]       :done, s9, 2026-11-16, 1d
    S10 Revisió E2/E3 i automatització (6h) [Joan+Mariam]   :done, s10, 2026-11-23, 1d
    S11 Auditoria tècnica i tancament [Joan+Mariam]         :active, s11, 2026-11-30, 4d
    Entrega E2 i E3 (4 de desembre)                         :milestone, m1, 2026-12-04, 0d

    section Fase 4-5a: Infraestructura i Serveis (Previst)
    Plantilla ubuntu-base i xarxes VBox [Joan]              :p1, 2026-12-14, 2d
    Desplegament fw-seu OPNsense i WireGuard [Joan]         :p2, after p1, 3d
    Vacances de Nadal                                       :crit, nad, 2026-12-21, 18d
    Desplegament dmz-web Nginx mTLS i Grafana [Joan]        :p3, 2027-01-11, 3d
    OpenLDAP, DIT i grups/usuaris LDIF [Joan]               :p4, after p3, 2d
    MariaDB 10.11, esquema i triggers [Mariam]              :p5, 2027-01-18, 5d
    Rèplica GTID, rols i sessio_tenant [Mariam]             :p6, after p5, 5d
    Mosquitto, mqtt_a_mariadb i notificador [Mariam]        :p7, after p6, 5d
    granja1-srv ChirpStack, buffer i sim [Joan+Mariam]      :p8, after p7, 5d
    Scripts alta/baixa granja i backups PRD [Joan+Mariam]   :p9, after p8, 10d
    Entrega E4a i E5a (1 de març)                           :milestone, m2, 2027-03-01, 0d

    section Fase 5b-7: Proves, E6 i Defensa (Previst)
    Proves càrrega i aïllament multitenant [Mariam]         :p10, 2027-03-02, 5d
    Simulacre desastre PRD i restauració [Joan]             :p11, after p10, 4d
    Variació del requeriment presencial [Joan+Mariam]       :p12, after p11, 5d
    Vacances Setmana Santa                                  :crit, ss, 2027-03-22, 8d
    Memòria final E6, IA i bibliografia [Joan+Mariam]       :p13, 2027-03-30, 12d
    Preparació demo en directe i assaig [Joan+Mariam]       :p14, after p13, 10d
    Entrega TOT EL PROJECTE i Defensa (30 abril)            :milestone, m3, 2027-04-30, 0d
```
