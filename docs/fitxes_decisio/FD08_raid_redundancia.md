# FD08 — RAID i Redundància de Dades

| Camp | Contingut |
| :--- | :--- |
| **Decisió** | Nivell de RAID al servidor físic del CPD (Dell PowerEdge R450) i redundància de serveis. |
| **Context i criteris** | El CPD central emmagatzema la BD de producció i les còpies locals. Cal tolerar fallades de disc sense aturar el servei ni perdre lectures. Criteris: tolerància a fallades, rendiment d'escriptura (telemetria) i cost. |
| **Alternativa A** | RAID 5 (3+1 discos). **Pros:** bon aprofitament de capacitat. **Contres:** penalització d'escriptura (paritat) i temps de reconstrucció alt en discos grans. |
| **Alternativa B** | RAID 10 (4 discos en mirall + stripping). **Pros:** alt rendiment en escriptura aleatòria (MariaDB) i reconstrucció ràpida. **Contres:** 50% de capacitat útil. |
| **Decisió presa** | **Alternativa B (RAID 10)** al servidor Dell R450, combinat amb replicació binlog/GTID a MariaDB i còpies 3-2-1 a `srv-backup`. |
| **Verificació** | `[VERIFICAR-HUMÀ: verificar controladora PERC del Dell R450 al pressupost]` |
| **Fonts** | Dell PowerEdge R450 Technical Guide. |
