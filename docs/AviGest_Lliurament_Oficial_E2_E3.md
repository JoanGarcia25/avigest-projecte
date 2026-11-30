<p align="center">
  <img src="img/logo_avigest.png" alt="AviGest S.L. Logo" width="170">
</p>

# AviGest S.L. — Dossier de Lliurament Oficial (E2 + E3)
### Sistema de Gestió Centralitzada i Telemetria per a Granges Avícoles

| Dades del Projecte | Detall Oficial |
| :--- | :--- |
| **Centre i Cicle:** | **Institut Mollerussa** · CFGS Administració de Sistemes Informàtics en Xarxa (ASIX 2n) · Curs 2026–2027 |
| **Mòdul i Avaluació:** | **M12 - Projecte** · **E2** (Disseny Tècnic, RA2: 20%) + **E3** (Pla d'Intervenció, RA3: 15%) = **35% nota final** |
| **Equip d'Enginyeria:** | **Joan Garcia** (Infraestructura, Xarxa, Seguretat i Serveis) · **Mariam Solano** (Dades, IoT i Automatització) |
| **Càrrega Lectiva Oficial:** | 198 hores per alumne (396 hores equip) · 1r Trimestre completat: 66 h + 66 h = **132 hores d'aula** |
| **Dates Oficials:** | Actualitzat: **30 de novembre de 2026** · Lliurament oficial: **Divendres, 4 de desembre de 2026** |
| **Versió i Repositori:** | **Versió 3.0 (Definitiva E2+E3)** · [https://github.com/JoanGarcia25/avigest-projecte](https://github.com/JoanGarcia25/avigest-projecte) |

---

## 🧭 Guia de Traçabilitat i Correspondència de Continguts (E2 vs E3)

Aquest dossier unificat integra en un únic document els lliurables **E2** i **E3**, identificant explícitament amb l'etiqueta **`[E2]`** o **`[E3]`** a cada capçalera a quin lliurable pertany cada apartat i quin requisit de la rúbrica oficial cobreix:

| Apartat | Contingut al Dossier | Lliurable | Pes | Requeriment de l'Enunciat i Guia de Lliurament |
| :--- | :--- | :---: | :---: | :--- |
| **[E2] Resum** | Resum Executiu del Disseny Tècnic | **E2** | — | Visió sintetitzada de l'arquitectura i decisions clau |
| **[E2 · Secció 1]** | Introducció, Abast i Requeriments R1–R7 | **E2** | 20% | Model de negoci, límits d'abast i traçabilitat R1–R7 |
| **[E2 · Secció 2]** | Arquitectura de 7 VMs i Flux End-to-End | **E2** | 20% | Topologia WAN/DMZ/LAN/VPN (`esquema_xarxa_vms.png`) |
| **[E2 · Secció 3]** | Fitxes de Decisió Tècnica (FD01 a FD06) | **E2** | 20% | Opcions avaluades, descartades i justificació (`fitxes_decisio/`) |
| **[E2 · Secció 4]** | Infraestructura Maquinari i Redundància | **E2** | 20% | Req. 4.1 i 4.6: CPD (Dell R450, `pc-client`) i Granja IP66 |
| **[E2 · Secció 5]** | Seguretat Perimetral OPNsense i DMZ | **E2** | 20% | Req. 4.4: Llista blanca, Default DROP i regles R01–R11 |
| **[E2 · Secció 6]** | Directori Centralitzat OpenLDAP | **E2** | 20% | Req. 4.2: Arbre DIT (`esquema_ldap.png`), 4 rols i aïllament |
| **[E2 · Secció 7]** | Base de Dades MariaDB 10.11 LTS | **E2** | 20% | Req. 4.3: Model ER Chen, 3FN, `pagaments`, triggers, 4 vistes, rols |
| **[E2 · Secció 8]** | Arquitectura IoT i Inventari Industrial | **E2** | 20% | Req. 4.8 i R4: RS485 + LoRaWAN, Edge i freqüències de mostreig |
| **[E2 · Secció 9]** | Còpies de Seguretat i PRD (`srv-backup`) | **E2** | 20% | Req. 4.5: Estratègia 3-2-1, 2n disc, RTO ≤ 30 min, RPO < 1 h |
| **[E2 · Secció 10]** | Automatització i Variació Granja 2 | **E2** | 20% | Req. 4.7 i prova presencial Pàg. 8 (`alta_granja.sh`) |
| **[E2 · Secció 11]** | Fases d'Execució i Criteris d'Acabament | **E2** | 20% | Guia 3.14 / Req. 4.0: Fases 0–4, fites i criteris objectius |
| **[E3 · Secció 1–2]** | Objectius Operatius i Recursos M12 | **E3** | 15% | Guia 6.1: Recursos humans (198h/alumne), FOSS i VirtualBox |
| **[E3 · Secció 3]** | Pressupostos CapEx/OpEx, ROI i Estalvi FOSS | **E3** | 15% | Guia 6.2: CPD (7.800 €), Granja (4.136 €), ROI < 9m, estalvi 9.940 € |
| **[E3 · Secció 4]** | Assignació de Tasques, RACI i Dates Reals | **E3** | 15% | Guia 6.3: Matriu RACI i registre de fites amb dates d'acompliment |
| **[E3 · Secció 5]** | Planificació del Curs i Calendari Escolar | **E3** | 15% | Guia 6.4 i Req. 4.0: Gantt 2026–2027 (Institut Mollerussa) i WBS |
| **[E3 · Secció 6]** | Procediment d'Intervenció a Camp (32h) | **E3** | 15% | Guia 6.5: Protocol d'instal·lació en 2 dies i proves d'acceptació |
| **[E3 · Secció 7]** | Pla de Contingència i Gestió de Riscos | **E3** | 15% | Guia 6.5: Amenaces rurals i contingència davant de vagues lectives |
| **[E3 · Secció 8]** | Documentació Associada i Repositori Git | **E3** | 15% | Guia 6.5 / Norma 1: Estructura del repositori i manuals |
| **[Annexos Finals]** | Diari de Treball (132h), Annex IA i Fonts | **E2/E3** | Oblig. | Norma 4 (Ús d'IA), seguiment S1–S11 i bibliografia unificada |

---

<div style="page-break-before: always;"></div>

# PART I: LLIURABLE E2 — DOCUMENT DE DISSENY TÈCNIC (20%)

## [E2] Resum Executiu del Disseny Tècnic

El present document recull el disseny tècnic integral d'**AviGest S.L.**, una solució tecnològica concebuda per a la transformació digital, telemetria climàtica i gestió automatitzada d'explotacions avícoles d'engreix de pollastres (*broilers*) a les comarques de Ponent (Lleida). 

El sistema s'adreça principalment a empreses integradores avícoles que necessiten centralitzar i analitzar en temps real les mètriques crítiques de benestar animal i producció (temperatura, humitat, nivell de $CO_2$, consums d'aigua i pes de gra en silos) de múltiples granges distribuïdes geogràficament, garantint alhora un aïllament dades estricte (*multitenant*).

Per assolir els objectius de disponibilitat, ciberseguretat i continuïtat de negoci sota condicions rurals adverses, s'han pres les següents **decisions estructurals clau**:
1. **Seguretat Perimetral i Aïllament de Zones:** Desplegament del tallafocs dedicat **OPNsense** amb una política estricta de tall per defecte (*Default DROP*), accés WAN filtrat per llista blanca d'IPs cap a una DMZ aïllada i comunicació des de les granges mitjançant túnels xifrats d'alt rendiment amb **WireGuard**.
2. **Arquitectura IoT Híbrida amb Edge Computing:** Combinació de cablejat industrial diferencial **RS485 (Modbus RTU)** dins de les naus (immune a interferències i pols) amb ràdio **LoRaWAN 868 MHz** per a la sensòrica de silos exteriors. El control crític d'actuadors (ventilació davant de risc de cop de calor a $T > 31^\circ\text{C}$) s'executa autònomament en local al gateway de granja (*Edge*), acompanyat d'un buffer *Store-and-Forward* de fins a 72 hores per tolerar talls d'Internet rural sense pèrdua de telemetria.
3. **Plataforma de Dades Robustada:** Motor relacional **MariaDB 10.11 LTS** normalitzat en 3FN amb motor InnoDB, lògica de negoci mitjançant triggers i procediments emmagatzemats, aïllament multitenant per vistes segures i variables de sessió, i rèplica *Hot Standby* amb sincronització GTID.
4. **Identitat Unificada i Continuïtat PRD:** Directori centralitzat **OpenLDAP** amb 4 rols diferenciats i servidor de còpies dedicat **`srv-backup`** amb segon disc simulat extern, assegurant un RPO diari (< 1 h real en IoT) i un RTO inferior a 30 minuts davant desastres.

---

## [E2 · Secció 1] Introducció i Visió Global del Sistema

### 1.1. Context de l'Empresa i Model de Negoci
AviGest S.L. és una companyia tecnològica especialitzada en la implantació de sistemes de control telemàtic i gestió automatitzada per a explotacions avícoles (granges d'engreix de pollastres).

El sistema ofereix:
- **Centralització multitenant:** Una seu central consolida les dades de múltiples empreses clientes.
- **Aïllament estricte:** Cada client gestiona les seves granges des d'un únic accés, i cada gestor només visualitza la seva pròpia granja.
- **Seguretat perimetral per disseny:** Tallafocs **OPNsense** amb DMZ aïllada i túnel VPN xifrat des de les granges.
- **Monitorització i control ambiental IoT:** Recollida de temperatura, humitat i nivell de gra en silos, amb actuació automàtica sobre ventiladors i calefactors quan se superen llindars crítics.
- **Arquitectura Edge Computing:** Les granges continuen executant les regles de ventilació d'emergència en local encara que es talli la connexió amb la seu central.

### 1.2. Abast del Projecte (Què s'inclou i què en queda fora)
D'acord amb l'estudi de necessitats realitzat a l'E1, l'abast del projecte queda delimitat formalment:
- **Inclòs dins de l'abast:**
  - Disseny i desplegament de la infraestructura del CPD central (servidors de serveis, directori OpenLDAP, base de dades MariaDB 10.11 LTS amb rèplica GTID i tallafocs OPNsense amb xarxes WAN, DMZ i LAN).
  - Seguretat perimetral amb DMZ, regles d'accés estricte mitjançant llista blanca d'adreces IP i túnel xifrat WireGuard entre les granges i la seu central.
  - Arquitectura IoT de recollida de telemetria mitjançant xarxa híbrida (RS485 Modbus a l'interior de les naus i LoRaWAN 868 MHz per a silos exteriors) amb suport Edge Computing per a actuacions immediates davant risc de cop de calor.
  - Disseny relacional normalitzat en 3FN, procediments MariaDB Procedural per a control de llindars climàtics, alarmes automàtiques, Row Level Security (RLS) i consultes comparatives de negoci.
  - Automatització d'alta ràpida de granges i usuaris mitjançant scripts bash (`alta_granja.sh`) per respondre a variacions de requeriment.
  - Pla de còpies de seguretat (3-2-1) i recuperació davant de desastres (PRD) amb servidor dedicat `srv-backup`.
- **Exclòs de l'abast (Fores de l'abast inicial):**
  - Desenvolupament de frontend web complet d'administració (requeriment extra 4.extra, supeditat a la finalització de tota la infraestructura).
  - Connectivitat física real mitjançant satèl·lit Starlink o ràdio-enllaços WISP de llarg abast a camp (se simula mitjançant túnels VPN sobre xarxes virtuals).
  - Integració de sistemes de pesatge automàtic continu d'aus individuals mitjançant visió per computador o bàscules penjades de pas lliure.

### 1.3. Requeriments Funcionals Concretats i Traçabilitat (R1 a R7)
A partir de la llista mínima de l'enunciat i ampliant-la amb l'Estudi de Necessitats (E1), el sistema cobreix els següents requeriments amb traçabilitat directa al document de disseny:

| ID Requeriment | Descripció Concretada del Requeriment | Mòdul Enunciat | Secció del Document E2 que el cobreix |
| :---: | :--- | :---: | :--- |
| **R1** | **Alta i baixa de clients i granges:** Gestió del cicle de vida d'empreses integradores avícoles i les seves granges contractades. | 4.3, 4.7 | [Secció 7](#7-base-de-dades-centralitzada-mariadb-1011-lts-i-rèplica-requeriment-43) (taules `clients`, `granges`, `naus`) i [Secció 10](#10-automatització-de-creació-de-granges-i-variació-requeriment-47) (`alta_granja.sh`). |
| **R2** | **Gestió d'usuaris amb rols diferenciats:** Administrador AviGest, Administrador de Client, Gestor de Granja i Usuari de Consulta. | 4.2, 4.3 | [Secció 6](#6-directori-centralitzat-dusuaris--openldap-requeriment-42) (OpenLDAP) i [Secció 7.4](#74-rols-sql-de-mínim-privilegi) (rols SQL). |
| **R3** | **Aïllament estricte i accés multitenant:** Cada granja només accedeix a les seves dades. Un client amb $N$ granges les visualitza totes amb un únic compte d'accés. | 4.2, 4.3, 4.4 | [Secció 6](#6-directori-centralitzat-dusuaris--openldap-requeriment-42) (OUs LDAP), [Secció 7.2](#72-lògica-procedural-i-triggers-mariadb-procedural-r5-i-r7) (RLS a MariaDB) i [Secció 5](#5-seguretat-perimetral-opnsense-dmz-i-tallafocs-requeriment-44) (OPNsense). |
| **R4** | **Registre i telemetria de sensors:** Captura contínua de temperatura, humitat, nivell de silos de gra i consums d'aigua/aliment. | 4.3, 4.8 | [Secció 8](#8-arquitectura-iot-simulació-edge-computing-i-inventari-requeriments-48-i-r4) (xarxa híbrida RS485/LoRaWAN) i [Secció 7.1](#71-model-entitat-relació-complet-mermaid-i-normalització-3fn) (`lectures_sensors`). |
| **R5** | **Llindars i actuació automàtica sobre actuadors:** Encesa immediata de ventiladors i aturada de calefactors si $T > 31^\circ\text{C}$; dosificació i climatització automàtica. | 4.3, 4.8 | [Secció 8.1](#81-arquitectura-de-comunicacions-híbrid-rs485--lorawan) (Edge Computing a granja) i [Secció 7.2](#72-lògica-procedural-i-triggers-mariadb-procedural-r5-i-r7) (trigger `trg_control_llindars_sensor`). |
| **R6** | **Històric de cicles i lots de criança:** Traçabilitat de cada lot des de l'entrada dels pollets (dia 0) fins a la sortida cap a escorxador (dia 42-45), amb registre de baixes, pes mitjà i índex de conversió. | 4.3 | [Secció 7.1](#71-model-entitat-relació-complet-mermaid-i-normalització-3fn) (taula `lots_crianca`) i [Secció 7.3](#73-consultes-i-vistes-comparatives-de-negoci-requeriment-43) (`v_comparativa_lots_rendiment`). |
| **R7** | **Alarmes i notificacions d'incidència:** Alerta crítica per risc de cop de calor ($T \ge 33^\circ\text{C}$), asfíxia per $CO_2$ (> 3.000 ppm) o avís de sitja buida (< 1.000 kg). | 4.3, 4.8 | [Secció 7.1](#71-model-entitat-relació-complet-mermaid-i-normalització-3fn) (`alarmes_incidencies`), [Secció 7.2](#72-lògica-procedural-i-triggers-mariadb-procedural-r5-i-r7) i [Secció 7.3](#73-consultes-i-vistes-comparatives-de-negoci-requeriment-43) (`v_alarmes_actives`). |

---

## [E2 · Secció 2] Arquitectura de Màquines Virtuals i Xarxa

L'entorn es desplega mitjançant un conjunt coordinat de màquines virtuals especialitzades, seguint el recorregut complet d'una lectura de sensor des del camp fins a la seu central:

### 2.1. Arquitectura de Màquines Virtuals i Xarxa (Diagrama de Blocs)

![Arquitectura de Xarxa i Màquines Virtuals](diagrames/esquema_xarxa_vms.png)
*Figura 1: Topologia de xarxa perimetral (WAN, DMZ, LAN i VPN WireGuard) i distribució de màquines virtuals d'AviGest.*

> [!TIP]
> Teniu disponible el diagrama font vectorial editable a [`docs/diagrames/esquema_xarxa_vms.drawio`](diagrames/esquema_xarxa_vms.drawio) (llest per obrir amb Draw.io / diagrams.net).
> Consulteu la fitxa detallada de serveis i justificació de cada màquina a [`docs/Guies_MV/distribucio_serveis_per_vm.md`](Guies_MV/distribucio_serveis_per_vm.md).

### Recorregut d'una lectura telemètrica (End-to-End):
1. **`granja1-sim`:** Simula els sensors de temperatura/humitat (ESP32 via RS485 Modbus) i els sensors de silos (LoRaWAN amb ChirpStack) i envia les trames a `granja1-srv`.
2. **`granja1-srv`:** Desa les lectures en un búfer local (*store-and-forward*), avalua les regles locals (si T > 31ºC activa el ventilador immediatament) i reenvia les lectures pel túnel VPN fins a `fw-seu`.
3. **`fw-seu`:** Rep el trànsit de la VPN (`10.0.100.0/24`) i **només permet el pas cap al port MQTT 1883 de la LAN**. El xifratge l'aporta WireGuard; no s'exposa MQTTTLS (8883) sense certificats al laboratori.
4. **`srv-serveis`:** Mosquitto rep les lectures. El contenidor **`avigest_mqtt_ingest`** les persisteix a **MariaDB 10.11 LTS**. La rèplica (port 3307) és un *Hot Standby* amb rèplica GTID. **OpenLDAP** autentica usuaris.
5. **`srv-backup`:** Màquina dedicada que executa les còpies de seguretat diàries amb `cron` i les arxiva en un segon disc virtual simulant una ubicació externa.
6. **`dmz-web`:** L'únic servei exposat a Internet: rep les peticions dels clients (`pc-client`), aplica WAF i proxy invers Nginx, i només consulta a la LAN els ports estrictament indispensables (MariaDB 3306 i LDAP 389).

---

## [E2 · Secció 3] Fitxes de Decisió Tècnica (Resum Executiu)

| Codi Fitxa | Àmbit Tècnic | Decisió Presa | Justificació Principal | Document Detallat |
| :--- | :--- | :--- | :--- | :--- |
| **FD01** | SGBD Central | **MariaDB 10.11 LTS + rèplica GTID** | Triggers MariaDB Procedural, JSON, Row-Level Security i *streaming replication* (Hot Standby al port 3307). TimescaleDB no està desplegat. | [FD01_sgbd.md](fitxes_decisio/FD01_sgbd.md) |
| **FD02** | Directori Central | **OpenLDAP + phpLDAPadmin** | Lleuger (<80MB RAM), estàndard ASIX, estructura modular LDIF amb 4 rols diferenciats i aïllament per granja. | [FD02_ldap.md](fitxes_decisio/FD02_ldap.md) |
| **FD03** | Seguretat Perimetral | **OPNsense (`fw-seu`)** | Appliance dedicat amb 3 interfícies físiques (WAN, DMZ, LAN), servidor VPN integrat, llista blanca d'IPs i política estricta DMZ-LAN. | [FD03_tallafocs_dmz.md](fitxes_decisio/FD03_tallafocs_dmz.md) |
| **FD04** | Còpies de Seguretat | **`srv-backup` dedicat + 2n disc** | Aïllament de fallades (VM pròpia), model 3-2-1 amb segon disc virtual per simular emmagatzematge extern, cron nocturn i RTO < 30 min. | [FD04_backups_prd.md](fitxes_decisio/FD04_backups_prd.md) |
| **FD05** | Comunicacions IoT | **Model Híbrid Edge (RS485 + LoRaWAN + MQTT)** | `granja1-sim` (Modbus a naus i LoRa a silos exteriors) cap a `granja1-srv` (MQTT local + buffer) i túnel VPN cap a la seu. | [FD05_iot_comunicacions.md](fitxes_decisio/FD05_iot_comunicacions.md) |
| **FD06** | Hipervisor de Virtualització | **Oracle VM VirtualBox 7.x** | 100% de codi obert i gratuït (GPLv2), xarxes internes `intnet` sense requerir permisos d'administrador al host de l'aula, multiplataforma i control per CLI (`VBoxManage`). | [FD06_hipervisor.md](fitxes_decisio/FD06_hipervisor.md) |

---


### 3.1. Síntesi d'Alternatives Avaluades i Verificació al Laboratori (Plantilla Oficial Guia E2 §4)

| Fitxa | Alternativa A (Triada) — Pros i Contres | Alternatives Descartades (B/C) — Pros i Contres | Verificació Realitzada al Laboratori |
| :--- | :--- | :--- | :--- |
| **FD01: SGBD Central** | **MariaDB 10.11 LTS + GTID:** (+) Triggers procedurals àgils, consum < 400 MB RAM, estàndard ASIX. (-) No té particionament temporal natiu automàtic com Timescale. | **PostgreSQL 16 / TimescaleDB:** (+) Molt potent en sèries temporals. (-) Major consum de RAM en VirtualBox i sintaxi PL/pgSQL més complexa. **MongoDB:** (-) Sense integritat referencial estricta 3FN. | Desplegament real a `docker-compose.yml`, càrrega de `01_esquema.sql` a `05_vistes`, prova de triggers de termòstat i rèplica al port 3307. |
| **FD02: Directori** | **OpenLDAP 2.6 + phpLDAPadmin:** (+) < 80 MB RAM, 0 € llicència, fitxers LDIF declaratius. (-) Configuració inicial per CLI més tècnica. | **Active Directory (Windows Server):** (+) Interfície gràfica familiar. (-) ~1.150 € en llicències i > 2 GB RAM per VM. **Taula BD:** (-) No centralitza SSH/serveis. | Càrrega de `01_arbre_base.ldif` i `02_usuaris_inicials.ldif`, comprovació d'aïllament amb `ldapsearch` i accés web a phpLDAPadmin. |
| **FD03: Tallafocs i DMZ** | **OPNsense 24.x (3 potes):** (+) Appliance FreeBSD amb GUI clara, WireGuard integrat, llistes blanques per àlies, 0 €. (-) Requereix VM dedicada. | **iptables / nftables pur:** (+) Mínim consum. (-) Difícil manteniment sense GUI d'auditoria. **FortiGate 60F:** (-) Cost > 2.600 € any 1. | Configuració de regles R-01 a R-11 (`firewall_regles.sh`), proves de tall `DMZ→LAN` (DROP) i pas exclusiu MQTT per VPN. |
| **FD04: Còpies i PRD** | **VM `srv-backup` + 2n disc:** (+) Aïllament total de fallades, esquema 3-2-1, SHA-256 i còpia completa neta (< 8 min RTO). (-) Consumeix 1 VM addicional. | **Scripts locals a `srv-serveis`:** (-) Si cau la VM principal es perden les còpies. **Veeam Enterprise:** (-) ~950 €/socket en llicència. | Simulació de desastre total amb `backup_avigest.sh` i `restaurar_avigest.sh`, verificant hash SHA-256 i RTO real < 30 min. |
| **FD05: IoT Camp** | **Híbrid RS485 + LoRaWAN + Edge:** (+) RS485 immune a motors/humitat dins naus; LoRaWAN evita rases fins a sitges; Edge actua en < 2s sense Internet. (-) Doblament de receptors. | **WiFi Mesh a naus:** (-) Interferències per estructura metàl·lica i humitat, cost > 1.100 €. **Només LoRaWAN:** (-) Massa lent/limitat pel Duty Cycle 1% per a control crític. | Simulació amb `simulador_iot.py` (mode normal i alarma 35 °C) i tall VPN de 30 min comprovant cua *Store-and-Forward* sense pèrdues. |
| **FD06: Hipervisor** | **Oracle VM VirtualBox 7.x:** (+) 100% gratuït (GPLv2), xarxes internes `intnet` sense privilegis d'admin al PC de l'aula, CLI `VBoxManage`. (-) Menor rendiment I/O que KVM nu. | **VMware Workstation Pro:** (-) Llicència comercial (~580 €) i canvis recents de llicenciament. **Proxmox VE:** (-) Requereix servidor bare-metal dedicat. | Desplegament i interconnexió de les 7 MVs del laboratori (`fw-seu`, `dmz-web`, `srv-serveis`, `srv-backup`, `granja1-*`) en xarxes aïllades. |

---

## [E2 · Secció 4] Infraestructura de Maquinari i Redundància (Requeriments 4.1 i 4.6)

### 4.1. Infraestructura de Maquinari a la Seu Central (CPD AviGest)
Per allotjar els serveis d'alta disponibilitat que donen servei a totes les granges clientes (`fw-seu`, `dmz-web`, `srv-serveis` i `srv-backup`), s'especifica equipament empresarial de referència homologat:
- **Servidor Principal (Host de Virtualització):** Dell PowerEdge R450 1U en xassís rack 19". Equipat amb processador Intel Xeon Silver 4314 (16 nuclis / 32 fils a 2.4 GHz), 32 GB de memòria RAM DDR4 ECC Registered (ampliable a 1 TB), dues fonts d'alimentació redundants de 600W Hot-Plug en configuració $1+1$ i mòdul de gestió fora de banda iDRAC9 Enterprise per a telemetria tèrmica i gestió remota.
- **Emmagatzematge en RAID 10 Hardware:** 4x unitats Dell Enterprise SATA SSD de 960 GB (Hot-Plug 2.5" amb safata extraïble en calent), gestionades per controladora física dedicada PERC H755 amb 8 GB de NVRAM cau protegida per bateria, oferint 1.92 TB útils d'alt rendiment en IOPS i tolerància a la fallada simultània de fins a dos discos de branques mirall diferents.
- **Electrònica de Xarxa i Segmentació (VLANs):** Switch gestionable L2+ Cisco Catalyst sèrie 1000 de 24 ports Gigabit Ethernet amb suport d'enllaços agregats LACP (802.3ad) i etiquetatge de VLANs (802.1Q). A la seu central s'estableix una topologia amb separació física i lògica de trànsit:
  - **VLAN 10 (DMZ):** Rang `10.0.10.0/24` destinat exclusivament al servidor intermediari invers `dmz-web`.
  - **VLAN 20 (LAN Seu):** Rang `10.0.20.0/24` per a la base de dades `srv-serveis` i el node de còpies `srv-backup`.
  - **VLAN 99 (Gestió iDRAC):** Rang privat fora de banda per al monitoratge de maquinari i SAI.
- **Sistema d'Alimentació Ininterrompuda (SAI / UPS):** APC Smart-UPS On-Line 2200VA 2U (SRT2200RMXLI) amb tecnologia de doble conversió real ($VFI$), targeta de gestió SNMP Network Management Card (AP9641) per llançar ordres d'aturada ordenada dels hipervisors i bateries segellades de plom-àcid que garanteixen un mínim de 45 minuts d'autonomia davant de talls de xarxa elèctrica general.
- **Climatització i Rack:** Armari Rack de 19" 24U amb porta perforada al 80% per a flux d'aire davanter-posterior, PDU gestionable per presa i termòstat ambiental de control de sala.
- **Lloc de Treball d'Administració del CPD (`pc-client`):** Estació Dell OptiPlex SFF (Intel Core i5-13500, 16 GB RAM DDR5, 512 GB SSD NVMe) + Monitor Dell 24" IPS FullHD, teclat i ratolí per a tasques d'administració, auditoria i proves de navegació dels operadors d'AviGest.

### 4.2. Infraestructura a Cada Granja (Condicions Reals d'Entorn Hostil)
Les granges avícoles d'engreix presenten ambients especialment severs: presència massiva de pols en suspensió procedent del pinso i la jaça, plomissol d'aus que embussa ventiladors convencionals, vapors corrosius d'amoníac ($NH_3$), humitat relativa superior al 80% i micro-talls freqüents en línies elèctriques rurals:
- **Gateway Industrial Local (`granja1-srv`):** Equip fanless (sense ventilador) Advantech UNO-2271G amb certificació industrial IP50/IP65, processador Intel Celeron N3350, 4 GB RAM, 32 GB eMMC i rang de temperatura operativa de -20 ºC a +60 ºC. S'allotja sobre carril DIN a l'interior d'un armari de polièster reforçat amb fibra de vidre IP66 (600x400x200 mm) amb premsaestopes estancs. La dissipació tèrmica passiva a través del xassís d'alumini evita l'entrada de pols o humitat a l'electrònica.
- **Connexió WAN Redundant:** Router industrial 4G/5G Teltonika RUT955 amb ranura doble SIM per a commutació automàtica (*failover*) entre dues operadores de telefonia mòbil diferents (ex: Movistar com a primària i Vodafone com a secundària) i client VPN WireGuard resident.
- **Gateway LoRaWAN Exterior:** Dragino LPS8N de 8 canals (868 MHz) amb antena omnidireccional exterior (+3 dBi) muntada a la façana de la caseta per a la recepció sense fils de les cèl·lules de càrrega dels silos exteriors.
- **Armari Estanc de Control:** Armari de polièster reforçat amb fibra de vidre IP66 (600x400x200 mm) amb xassís carril DIN i premsaestopes estancs, instal·lat a la caseta tècnica d'accés (mai a l'interior directe del pavelló d'aus).
- **Aïllament Elèctric i Protecció de Sobretensions:** Protectors de sobretensió i aïlladors galvànics optoacoblats sobre el bus sèrie RS485 per desacoblar els impulsos electromagnètics generats per l'arrencada dels grans motors dels ventiladors i les descàrregues de tempestes rurals.
- **Mini-SAI de Carril DIN:** Phoenix Contact QUINT-UPS 24V DC / 5A amb acumulador LiFePO4 que assegura un mínim de 2 hores de funcionament ininterromput per al gateway `granja1-srv`, el router 4G i els sensors en cas de caiguda del subministrament a la granja.
- **Buffer de dades (*Store-and-Forward*):** Davant la pèrdua de connectivitat cel·lular o caiguda del túnel VPN, `granja1-srv` acumula les trames telemètriques a la seva memòria flash local (amb capacitat per a més de 72 hores de lectures) i executa una sincronització ordenada un cop restablert l'enllaç sense saturar el broker central ni perdre informació.

### 4.3. Anàlisi de Criticitat i Mecanismes de Redundància (Requeriment 4.6)
S'estableix una classificació dels components del sistema segons el seu nivell de criticitat operacional i el cost associat:

| Servei / Recurs | Nivell de Criticitat | Mecanisme de Redundància Escollit | Impacte Admissible de Caiguda | Justificació Tècnica |
| :--- | :---: | :--- | :--- | :--- |
| **Control de Clima i Ventilació (Camp)** | **MÀXIMA (Vital)** | **Edge Computing Local a `granja1-srv`** | **0 segons (Temps real)** | La fallada de ventilació en dies de calor extrema causa la mort per asfíxia de milers d'aus en menys de 20 minuts. L'actuació sobre relés s'executa en local sense dependre d'Internet ni de la seu central. |
| **Emmagatzematge CPD (Seu)** | **ALTA** | **RAID 10 Hardware (4x SSD)** | **0 segons (Transparència total)** | Tolera la pèrdua de discos físics sense interrupció del servei ni degradació greu d'IOPS. |
| **Base de Dades Transaccional (CPD)** | **ALTA** | **MariaDB Streaming Replication (Hot Standby)** | **Pocs segons / minuts** | Rèplica GTID contínua. Protegeix contra la caiguda del procés MariaDB. Si cau la VM completa de serveis, la restauració es coordina des de `srv-backup` en < 30 minuts. |
| **Enllaç de Xarxa a la Granja** | **MITJANA** | **Doble SIM (Failover 4G/5G) + Store-and-Forward** | **Fins a 72 hores sense dades en viu** | Si cauen ambdues operadores mòbils, la granja no envia gràfiques al portal central però el bestiar està protegit pel control Edge local. |
| **Servei Directori LDAP** | **MITJANA** | **Imatge contenidoritzada + Buidatges diaris `slapcat`** | **< 30 minuts (RTO)** | L'arbre d'usuaris és pràcticament estàtic; en cas d'incident greu es desplega un contenidor nou i s'injecta l'arxiu LDIF d'origen. |

---

## [E2 · Secció 5] Seguretat Perimetral: OPNsense, DMZ i Tallafocs (Requeriment 4.4)

El tallafocs perimetral `fw-seu` (OPNsense) aplica una política estricta de tall per defecte (**`Default DROP`**) en totes les interfícies. Només es permet el trànsit explícitament autoritzat per la política de seguretat corporativa.

### 5.1. Taula Formal de Regles de Tallafocs
En compliment del requisit d'avaluació de la guia oficial, s'especifica la matriu formal de regles implementades al tallafocs OPNsense:

| Núm | Interfície / Zona | Adreça Origen | Port Origen | Adreça Destí | Port Destí | Protocol | Acció | Justificació Tècnica i Seguretat |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **R-01** | WAN | `CLIENTS_AUTORITZATS` (Llista blanca IPs) | Qualsevol | `10.0.10.10` (`dmz-web`) | 443 | TCP | **PASS** | Permet l'accés web HTTPS dels clients autoritzats al portal de gestió. |
| **R-02** | WAN | `CLIENTS_AUTORITZATS` (Llista blanca IPs) | Qualsevol | `10.0.10.10` (`dmz-web`) | 80 | TCP | **PASS** | Redirecció automàtica HTTP cap a HTTPS (Port 443). |
| **R-03** | WAN | Qualsevol (`0.0.0.0/0`) | Qualsevol | WAN Address (`fw-seu`) | 51820 | UDP | **PASS** | Encapçalament del túnel VPN WireGuard des de les granges remotes. |
| **R-04** | WAN | Qualsevol (`0.0.0.0/0`) | Qualsevol | Qualsevol | Qualsevol | Qualsevol | **DROP (Log)** | Regla implícita per defecte: bloqueig de tot intent d'accés no reconegut des d'Internet. |
| **R-05** | DMZ | `10.0.10.10` (`dmz-web`) | Qualsevol | `10.0.20.10` (`srv-serveis`) | 3306 | TCP | **PASS** | Consultes de la capa d'aplicació web a la base de dades MariaDB 10.11 LTS. |
| **R-06** | DMZ | `10.0.10.10` (`dmz-web`) | Qualsevol | `10.0.20.10` (`srv-serveis`) | 389 / 636 | TCP | **PASS** | Autenticació d'usuaris i resolució de rols mitjançant OpenLDAP / LDAPS. |
| **R-07** | DMZ | `10.0.10.0/24` (DMZ Net) | Qualsevol | `10.0.20.0/24` (LAN Net) | Qualsevol | Qualsevol | **DROP (Log)** | **Aïllament estricte DMZ->LAN:** Si la màquina web és compromesa, no pot pivotar a la LAN ni a `srv-backup`. |
| **R-08** | VPN (WireGuard) | `10.0.100.10` (`granja1-srv`) | Qualsevol | `10.0.20.10` (`srv-serveis`) | 1883 / 8883 | TCP | **PASS** | Ingesta de lectures telemètriques des del gateway de camp al Broker MQTT central. |
| **R-09** | VPN (WireGuard) | `10.0.100.0/24` (VPN Net) | Qualsevol | `10.0.20.0/24` (LAN Net) | Qualsevol | Qualsevol | **DROP (Log)** | Les granges tenen vetat l'accés directe a la BD, a LDAP i a qualsevol altre servei intern de la seu. |
| **R-10** | LAN | `10.0.20.20` (`srv-backup`) | Qualsevol | `10.0.20.10` (`srv-serveis`) | 22 (SSH), 3306, 389 | TCP | **PASS** | Extracció programada de còpies de seguretat nocturnes (`mariadb-dump` i `slapcat`). |
| **R-11** | LAN | `10.0.20.0/24` (LAN Net) | Qualsevol | Qualsevol (WAN) | 80, 443 | TCP | **PASS** | Sortida a Internet exclusiva per a actualitzacions de paquets del sistema operatiu (APT / Docker). |

### 5.2. Aïllament i Mitigació d'Amenaces
1. **Llista Blanca Dinàmica (`CLIENTS_AUTORITZATS`):** OPNsense empra un àlies de tipus *Host/Network* amb les IPs fixes dels operadors o proveïdors autoritzats, protegint el portal web contra atacs d'escaneig massiu i denegació de servei (DDoS).
2. **Defensa en Profunditat contra Compromís del Servidor Web:** La regla `R-07` impedeix qualsevol intent de moviment lateral cap a la màquina de còpies `srv-backup` o cap als ports d'administració de la base de dades.
3. **Restricció de les Granges per Disseny:** El túnel VPN no integra la granja a la LAN interna; actua únicament com a canonada d'enllaç per a paquets MQTT autenticats.

---

## [E2 · Secció 6] Directori Centralitzat d'Usuaris — OpenLDAP (Requeriment 4.2)
*Allotjat a `srv-serveis` (`10.0.20.10`)*. Base del directori: `dc=avigest,dc=cat`.

El sistema implementa una gestió centralitzada d'identitats i control d'accessos mitjançant OpenLDAP per autenticar tant el personal tècnic i directiu d'AviGest com els usuaris de les empreses integradores i operaris de camp.

### 6.1. Diagrama de l'Arbre Organitzatiu LDAP (DIT - Directory Information Tree)
L'arbre s'estructura separant l'organització central d'AviGest, els grups globals de seguretat i les unitats organitzatives per cada client integrador, forçant l'aïllament per disseny:

![Arbre Organitzatiu OpenLDAP (DIT)](diagrames/esquema_ldap.png)
*Figura 3: Estructura jeràrquica de l'arbre DIT d'OpenLDAP amb separació d'unitats organitzatives per clients (AgroPonent a Bellpuig i Mollerussa, Avícola del Segrià a Alcarràs).*

> [!TIP]
> Teniu disponible el diagrama font vectorial de l'arbre LDAP a [`docs/diagrames/esquema_ldap.drawio`](diagrames/esquema_ldap.drawio) (llest per obrir amb Draw.io / diagrams.net).

### 6.2. Matriu de Permisos i Control d'Accés per Rol (R2 i R3)
En compliment estricte de la guia d'avaluació, s'estableix la matriu formal **Rol $\times$ Recurs $\times$ Acció**:

| Rol del Sistema | Àmbit Organitzatiu | Atribut LDAP Identificador | Accés a Portal Web | Accés a BD MariaDB | Permís sobre Dades de Granja | Accés SSH / Administració |
| :--- | :--- | :--- | :---: | :---: | :--- | :---: |
| **Administrador AviGest** (`AdminsAviGest`) | Global (Tota la plataforma) | Membre de `cn=AdminsAviGest` | Total (Panell Superadmin) | Total (`avigest_app` Superuser) | Creació/baixa de clients, gestió global de tarifes i suport tècnic | Sí (Seu i Servidors) |
| **Administrador de Client** (`AdminsClient`) | Empresa integradora concreta | `businessCategory: CLIENT_<ID>` | Panell Client Multitenant | Consulta filtrada (`avigest_consulta`) | Lectura i informes de **totes les granges** del seu grup empresarial | No |
| **Gestor de Granja** (`GestorsGranja`) | Única explotació ramadera | `departmentNumber: GRANJA_<ID>` | Panell Operari de Granja | Consulta filtrada (`avigest_consulta`) | **Només la seva pròpia granja** (lectures, estat de silos i alarmes) | No |
| **Usuari de Consulta** (`UsuarisConsulta`) | Específic per granja/client | `businessCategory` o `departmentNumber` | Mode Audició / Consulta | Només lectura (`SELECT` RLS) | Només visualització d'històrics i informes veterinaris (sense canvis) | No |

### 6.3. Mecanisme Tècnic d'Aïllament Multitenant (R3)
L'aïllament requerit es garanteix mitjançant una doble barrera coordinada entre LDAP i la BD:
1. Quan un usuari s'autentica al portal web contra OpenLDAP, el sistema llegeix els seus atributs `businessCategory` (identificador de client) i `departmentNumber` (identificador de granja).
2. La connexió a MariaDB executa automàticament la funció de context de sessió:
   ```sql
   CALL sp_set_tenant(p_id_client := 1, p_id_granja := 1);
   ```
3. Les polítiques de seguretat a nivell de fila (**Row Level Security - RLS**) de MariaDB filtren automàticament qualsevol sentència `SELECT`, impedint de forma matemàtica que un gestor de Bellpuig pugui visualitzar dades o alarmes d'Alcarràs.

---

## [E2 · Secció 7] Base de Dades Centralitzada: MariaDB 10.11 LTS i Rèplica (Requeriment 4.3)
*Allotjada a `srv-serveis` (`10.0.20.10`)*.

### 7.1. Model Entitat-Relació Complet (Mermaid) i Normalització 3FN

#### Justificació del Modelat i Normalització (Tercera Forma Normal - 3FN)
L'esquema relacional d'AviGest ha estat dissenyat estrictament en **3FN** per garantir la integritat referencial, eliminar redundàncies i assegurar un rendiment òptim davant la concurrència d'ingesta IoT:
1. **Primera Forma Normal (1FN):** Tots els atributs contenen valors atòmics (sense llistes ni conjunts repetitius). Cada taula disposa d'una clau primària única (`id_client`, `id_granja`, `id_nau`, `id_sensor`, etc.).
2. **Segona Forma Normal (2FN):** En complir la 1FN, cap atribut no clau depèn parcialment de la clau primària. Totes les entitats empren claus substitutives simples (`INT AUTO_INCREMENT` o `BIGINT AUTO_INCREMENT`), evitant qualsevol dependència funcional parcial.
3. **Tercera Forma Normal (3FN):** No hi ha dependències transitives entre atributs no clau. Per exemple, les dades de contacte del client no es repliquen a `granges`, ni les dimensions de la nau es repeteixen a `lectures_sensors`. Cada taula modela exclusivament el seu domini.

#### Traçabilitat de Codi i Dades de Prova
El disseny està directament implementat i versionat al repositori per a la seva execució a Docker:
- **DDL d'Esquema i Índexs:** [`bd/sql/01_esquema.sql`](../bd/sql/01_esquema.sql) (amb rèplica a [`docker/initdb/01_esquema.sql`](../docker/initdb/01_esquema.sql)).
- **Lògica procedural (Triggers i Funcions MariaDB Procedural):** [`bd/procediments-triggers/02_triggers_procedures.sql`](../bd/procediments-triggers/02_triggers_procedures.sql).
- **Dades de prova inicials:** [`bd/sql/03_dades_prova.sql`](../bd/sql/03_dades_prova.sql) (precarrega clients com *AgroPonent S.L.* i *Avícola del Segrià S.A.*, granges a Bellpuig i Alcarràs, sensors amb llindars reals i un històric de lectures per comprovar vistes).

> [!TIP]
> Teniu disponible el diagrama Entitat-Relació conceptual oficial dibuixat a [bd/model-er/diagrama_avigest.dia](../bd/model-er/diagrama_avigest.dia), la imatge exportada a [bd/model-er/diagrama_avigest.png](../bd/model-er/diagrama_avigest.png) i el gràfic vectorial SVG a [bd/model-er/diagrama_er_chen.svg](../bd/model-er/diagrama_er_chen.svg).

![Model Entitat-Relació AviGest (Notació Chen)](../bd/model-er/diagrama_avigest.png)
*Figura 4: Model Entitat-Relació Conceptual oficial del projecte AviGest (Notació Chen).*


### 7.2. Lògica Procedural i Triggers MariaDB Procedural (R5 i R7)
- **Control de termòstat automàtic:** Trigger `trg_control_llindars_sensor` que commuta ventiladors a `ON` i calefactors a `OFF` si $T > 31^\circ\text{C}$, generant l'acció a `registre_actuacions` i alarma crítica a `alarmes_incidencies` si $T \ge 33^\circ\text{C}$. També cobreix CO2 i silo buit.
- **Normalització de temperatura:** Aturada automàtica de ventilació quan la temperatura retorna al rang òptim ($20^\circ\text{C} \le T \le 31^\circ\text{C}$).
- **Auditoria:** Trigger `trg_audit_*` sobre `clients`, `granges`, `lots_crianca` i `sensors` (no sobre telemetria, per volum).
- **Aïllament multitenant (R3):** Implementat mitjançant vistes segures de tenant (`v_tenant_*`) i variables de sessió (`@app_current_tenant_id`, `@app_current_granja_id`). Amb `CALL sp_set_tenant(1, 1)` l'usuari només veu les dades de la granja Bellpuig. Sense establir tenant, el rol de consulta no accedeix a cap fila.

### 7.3. Consultes i Vistes Comparatives de Negoci (Requeriment 4.3)
1. **`v_comparativa_lots_rendiment`:** Mortalitat, percentatge de baixes i durada de cicles entre naus i granges.
2. **`v_resum_diari_climatic`:** Agrupacions diàries de temperatures mitjanes, mínimes, màximes i volum d'alarmes per nau per detectar estrès tèrmic.
3. **`v_estat_silos_gra`:** Monitoratge de pes romanent de pinso als silos i avís precoç de comandes abans d'esgotar l'estoc.
4. **`v_panell_executiu_global`:** Visió agregada multitenant amb recompte de naus, capacitat d'aus en producció i incidències pendents per client.

### 7.4. Rols SQL de Mínim Privilegi
- `avigest_app`: Superusuari del clúster Docker (portal i administració).
- `avigest_iot`: **Només `INSERT` i `SELECT` mínim** a `lectures_sensors` i comprovació de llindars de `sensors` pel servei d'ingesta MQTT.
- `avigest_consulta`: Només `SELECT` sobre les vistes aïllades de tenant (`v_tenant_*`) i les 4 vistes comparatives; accés controlat per sessió mitjançant `sp_set_tenant`.
- `avigest_backup`: Drets de lectura transaccional (`SELECT, LOCK TABLES, SHOW VIEW, TRIGGER, EVENT`) per a buidatge complet amb `mariadb-dump` des de `srv-backup`.

---

## [E2 · Secció 8] Arquitectura IoT: Simulació, Edge Computing i Inventari (Requeriments 4.8 i R4)

### 8.1. Arquitectura de Comunicacions (Híbrid RS485 + LoRaWAN)

![Arquitectura i Flux IoT End-to-End](diagrames/esquema_flux_iot.png)
*Figura 2: Arquitectura de recollida de dades i flux telemètric en 5 capes, des de la sensòrica de camp fins a MariaDB 10.11 LTS.*

> [!TIP]
> Teniu disponible el diagrama font vectorial editable a [`docs/diagrames/esquema_flux_iot.drawio`](diagrames/esquema_flux_iot.drawio) (llest per obrir amb Draw.io / diagrams.net).

1. **`granja1-sim` (Simulador de Dispositius):**
   - Simula microcontroladors ESP32 amb sensors ambientals connectats per bus sèrie diferencial **RS485 (Modbus RTU)** dins de les naus.
   - Simula cèl·lules de pesatge de silos exteriors transmetent per ràdio **LoRaWAN (868 MHz)** gestionats per servidor **ChirpStack**.
2. **`granja1-srv` (Controlador Local Edge):**
   - Rep lectures mitjançant broker MQTT local.
   - **Regles locals d'actuació autònoma:** Execució immediata de ventilació si $T > 31^\circ\text{C}$ sense dependre d'Internet.
   - **Buffer Store-and-Forward:** Retenció local de dades fins a 72 hores si cau el túnel VPN.

### 8.2. Inventari Necessari de l'IoT i Freqüències de Mostreig (Requisit Explícit d'Avaluació)

La següent taula recull el dimensionament físic de sensors, actuadors, equipament de comunicacions i la **freqüència de mostreig / enviament** per a una explotació pilot estàndard (Granja de 2 naus i 2 silos):

| Dispositiu / Sensor | Model de Referència Industrial | Protocol / Tecnologia | Rang de Treball i Precisió | Freqüència de Mostreig | Ubicació Física | Quantitat per Nau / Granja |
| :--- | :--- | :--- | :--- | :---: | :--- | :---: |
| **Sonda Temp / Humitat** | Industrial SHT30 / XY-MD02 (amb filtre sinteritzat) | RS485 (Modbus RTU) | -40 a +80 ºC ($\pm 0.3^\circ\text{C}$) / 0-100% RH ($\pm 3\%$) | **Cada 30 segons** (mostreig ràpid per prevenció d'estrès tèrmic) | Interior de cada nau (repartits a terç davanter, central i posterior) | 3 per nau (6 per granja) |
| **Sensor de $CO_2$ industrial** | Senseair S8 / Winsen MH-Z19C NDIR | RS485 (Modbus RTU) | 0 a 5.000 ppm ($\pm 50$ ppm) | **Cada 60 segons** (evolució lenta de gasos en nau) | Alçada d'aus (centre de la nau) | 1 per nau (2 per granja) |
| **Cèl·lules de pesatge de Sitja** | Transductor de càrrega per a potes de silo (4x cel·les) | Mòdul LoRaWAN 868 MHz (IP67) | 0 a 20.000 kg ($\pm 0.5\%$) | **Cada 15 minuts** (estalvi de bateria i compliment de *Duty Cycle* 1%) | Base exterior dels silos de gra | 1 kit per silo (2 per granja) |
| **Comptador d'Aigua d'impulsos** | Comptador d'emissor de polsos Woltman DN20 | RS485 / Entrada digital ESP32 | 1 pols / litre | **Cada 5 minuts** (acumulat de litres consumits) | Entrada de línia d'abeuradors | 1 per nau (2 per granja) |
| **Mòdul de Control / Micro** | ESP32-WROOM-32U amb xassís DIN i antena exterior | WiFi / Ethernet + RS485 transceiver MAX485 | 240 MHz Dual Core, 3.3V/5V DC | En temps real (gestió d'interrupcions) | Armari elèctric de capçalera de nau | 1 per nau (2 per granja) |
| **Mòdul de Relés Actuadors** | Mòdul 4/8 canals relé optoacoblat 16A/250VAC | RS485 Modbus / GPIO 5V | Suport càrregues inductives de motors | Per canvi d'estat immediat | Quadre de maniobra de ventiladors/calefacció | 1 per nau (2 per granja) |
| **Gateway LoRaWAN exterior** | Dragino LPS8N / Milesight UG65 | LoRaWAN 868 MHz (8 canals) cap a Ethernet | Cobertura exterior fins a 2-3 km | Ininterromput (encaminament de paquets) | Façana exterior de la sala de control | 1 per granja |
| **Gateway Industrial Local** | Advantech UNO-2271G (Fanless IP50/65) | Dual GbE, RS485 integrat, MQTT / VPN | Linux Ubuntu Server 24.04 LTS, xassís carril DIN | Ininterromput (broker Edge i buffer) | Armari de control IP66 | 1 per granja (`granja1-srv`) |

---

## [E2 · Secció 9] Còpies de Seguretat i Servidor Dedicat — PRD (Requeriment 4.5)
*Allotjat a `srv-backup` (`10.0.20.20`)*.

El sistema implementa una estratègia integral de continuïtat de negoci mitjançant còpies de seguretat automatitzades i un Pla de Recuperació davant Desastres (**PRD**) dissenyat per complir amb les mètriques d'RTO i RPO exigides.

### 9.1. Anàlisi i Elecció del Tipus de Còpia
Per a la seu central d'AviGest s'ha avaluat la tipologia de còpies:
- **Còpia Completa diària (Opció triada):** Execució nocturna d'un buidatge lògic transaccional complet de MariaDB (`mariadb-dump -Fc` en format personalitzat comprimit) i del directori OpenLDAP (`slapcat`). Donat que el volum diari consolidat de la BD oscil·la entre 200 MB i 500 MB, la còpia completa és la més neta, simplifica al màxim la restauració (evita cadenes complexes de diferencials o incrementals) i redueix el temps de recuperació a menys de 15 minuts.
- **Còpies Incrementals / Diferencials (Descartades inicialment):** Tot i consumir menys amplada de banda, requereixen gestionar cadenes de restauració dependents del darrer *full backup*. Si falla un fitxer intermedi de la cadena, la restauració queda compromesa.
- **Retenció i Integritat:** Retenció de 30 dies a disc amb comprovació d'integritat mitjançant hash criptogràfic **SHA-256** generat immediatament en finalitzar el fitxer `.tar.gz`.

### 9.2. Mètriques RTO i RPO Justificades per Servei

| Servei / Tipus de Dades | RPO (Pèrdua màx. de dades admissible) | RTO (Temps màx. de restauració operatiu) | Justificació Operativa |
| :--- | :---: | :---: | :--- |
| **Directori LDAP (Usuaris i Rols)** | **24 hores** | **15 minuts** | L'arbre organitzatiu és gairebé estàtic; una pèrdua de canvis recents no atura les granges i la restauració amb `slapadd` és gairebé instantània. |
| **Configuració i Regles OPNsense** | **24 hores** | **10 minuts** | Còpia en fitxer XML de configuració; restaurable immediatament des de la consola o GUI del tallafocs. |
| **Base de Dades: Dades de Negoci (Lots, Granges)** | **24 hores** | **30 minuts** | Les altes de lots o granges són transaccions planificades que es poden reintroduir manualment si cal. |
| **Base de Dades: Telemetria de Sensors IoT** | **< 1 hora** | **30 minuts** | Tot i que el backup a la seu és diari, el buffer *Store-and-Forward* resident a `granja1-srv` manté fins a 72 h de dades que es reenvien automàticament en restablir-se la BD central, deixant el RPO real de telemetria en 0 pèrdues. |

### 9.3. Automatització del Buidatge (Crontab i Scripts)
El procés està completament desatès a la màquina `srv-backup` mitjançant crontab:
```cron
# Execució cada nit a les 02:00 AM (baixa càrrega)
0 2 * * * /opt/avigest/scripts/backup_avigest.sh >> /var/log/avigest/backup.log 2>&1
```

L'script [`infra/backups-prd/backup_avigest.sh`](../infra/backups-prd/backup_avigest.sh) executa:
1. Comprovació de connectivitat cap a `srv-serveis:3306` i `srv-serveis:389`.
2. Buidatge consistent de la base de dades MariaDB amb `mariadb-dump --single-transaction --quick --routines --triggers --events`.
3. Extracció en calent del directori LDAP mitjançant comanda `ldapsearch` / `slapcat`.
4. Empaquetament i compressió de les còpies en arxiu datat `.tar.gz`.
5. Generació del fitxer de comprovació criptogràfica `.sha256`.
6. Còpia al segon disc dur muntat a `/mnt/disc-extern-backup/` (simulant suport extern) i purga de fitxers de més de 30 dies.

### 9.4. Protocol de Prova de Restauració davant Desastre (Simulació PRD)
Per validar el compliment del **RTO ≤ 30 minuts**, s'ha establert el següent protocol de prova:
1. **Invocació:** Execució de l'script [`infra/backups-prd/restaurar_avigest.sh`](../infra/backups-prd/restaurar_avigest.sh) indicant el paquet de còpia.
2. **Validació del Hash:** L'script verifica `sha256sum -c` per comprovar que el paquet no s'ha corromput al disc.
3. **Parada i neteja controlada:** Aturada temporal d'`avigest_mariadb` o recreació del volum de base de dades.
4. **Restauració:** Injecció del bolcat amb `mariadb -u avigest_app -pavigest_secret_2026 avigest_db`.
5. **Comprovació de salut:** Execució de la consulta `SELECT COUNT(*) FROM lectures_sensors;` i comprovació del panell executiu. El procediment complet triga menys de 8 minuts en laboratori.

---

## [E2 · Secció 10] Automatització de Creació de Granges i Variació (Requeriment 4.7)

L'script d'automatització està preparat per donar resposta a la **prova presencial de variació** exigida al punt 7 de l'enunciat:

> *"Per afegir la Granja 2 (la variació que us demanaran), es clonen `granja1-srv` i `granja1-sim` en una xarxa nova (`10.1.2.0/24`). L'script del 4.7 crea l'usuari a LDAP, l'esquema a la BD i la regla al firewall."*

L'eina desenvolupada és [`scripts/automatitzacio-granges/alta_granja.sh`](../scripts/automatitzacio-granges/alta_granja.sh). Per complir amb el grau de detall de disseny requerit per la guia oficial d'avaluació, s'especifiquen els paràmetres, comprovacions i arquitectura del procés.

### 10.1. Paràmetres d'Entrada de l'Script
L'script accepta arguments mitjançant flags estàndard POSIX (`getopts`):
- `-c <id_client>`: Identificador numèric del client existent a la plataforma.
- `-n <nom_granja>`: Nom descriptiu de l'explotació (ex: "Granja Alcarràs").
- `-e <codi_explotacio>`: Codi REGA oficial de la granja (ex: "ES250020000002").
- `-a <adreca>`: Adreça postal física.
- `-p <poblacio>`: Municipi de l'explotació.
- `-s <num_naus>`: Nombre de naus que conté la granja (per defecte: 2).
- `-u <usuari_gestor>`: Nom d'usuari per al responsable de la granja a OpenLDAP.
- `-r <rang_xarxa>`: Subxarxa LAN assignada a la granja (per defecte: `10.1.2.0/24`).

### 10.2. Comprovacions i Validacions Prèvies
Abans de dur a terme qualsevol modificació a l'entorn de producció, l'script valida:
1. **Comprovació de binaris:** Existència de `mariadb` (o `mysql`), `ldapadd`, `ssh` i eines de xarxa al sistema amfitrió.
2. **Connexió amb els serveis centrals:** Ping i sondeig de port a `srv-serveis` (Port 3306 per a MariaDB i 389 per a LDAP).
3. **Integritat de paràmetres:** Verificació de camps buits obligatoris i sanejament d'injecció SQL (`sql_escape`).
4. **Verificació de no duplicitat:** Comprovació que el codi d'explotació i el compte d'usuari no existeixin prèviament ni a MariaDB ni a LDAP.

### 10.3. Ordre d'Execució i Accions Atòmiques
1. **Creació a Base de Dades (MariaDB 10.11 LTS):**
   - Inserció atòmica a la taula `granges` associada a l'`id_client`.
   - Bucle automàtic per generar les $N$ naus a la taula `naus` amb nomenclatura estandarditzada (`NAU-01`, `NAU-02`, etc.) i capacitat per defecte.
   - Creació automàtica del sensor de temperatura/humitat, $CO_2$ i pesatge de sitja per cada nau a la taula `sensors`.
2. **Creació d'Identitat i Rols a OpenLDAP:**
   - Connexió mitjançant `ldapadd` amb el compte administratiu (`cn=admin,dc=avigest,dc=cat`).
   - Generació de la Unitat Organitzativa de la granja si no existeix: `ou=Granja_<id>,ou=granges,dc=avigest,dc=cat`.
   - Creació de l'objecte usuari gestor tipus `inetOrgPerson` assignant el camp `departmentNumber: GRANJA_<id>` per forçar l'aïllament de permisos multitenant (R3).
3. **Provisionament de Seguretat i Tallafocs (OPNsense / iptables):**
   - Càlcul de la IP assignada al túnel VPN de la nova granja: `10.0.100.<10 + id_granja>`.
   - Aplicació de la regla estricta de trànsit: permetre únicament el port MQTT (`TCP 1883`) des d'aquesta IP d'origen cap al broker de `srv-serveis` (`10.0.20.10`) i bloquejar (`DROP`) qualsevol altre accés cap a la LAN central.
4. **Creació de l'Estructura de Directoris Local:**
   - Creació del directori `/var/avigest/granges/granja_<id>/` amb permisos `750` per a l'emmagatzematge de logs i configuracions VPN locals.

### 10.4. Gestió d'Errors i Rollback
Si qualsevol dels passos falla a causa d'un problema de xarxa o de validació, l'script atrapa el senyal `ERR` mitjançant `trap`, atura el flux d'execució immediatament (`set -euo pipefail`), mostra l'error per la sortida estàndard d'error (`stderr`) i deixa constància de l'últim pas executat per permetre la neteja manual o la reexecució neta.

---

## [E2 · Secció 11] Fases del Projecte i Planificació Actualitzada

L'execució del projecte es divideix en fases seqüencials amb fites i criteris d'acabament objectius des de la fase inicial de disseny fins al tancament i defensa final:

### 11.1. Fases d'Execució i Criteris d'Acabament

| Fase | Període | Descripció Operativa | Fita / Entregable | Criteri d'Acabament Objectiu |
| :---: | :---: | :--- | :---: | :--- |
| **Fase 0** | 14/09/2026 | Constitució d'equip, rols i cas de negoci. | **E0** (5%) | Repositori Git creat, rols Joan/Mariam assignats i tauler de tasques operatiu. |
| **Fase 1** | 15/09 – 28/09/2026 | Estudi de mercat i anàlisi de necessitats del sector avícola. | **E1** (15%) | Document de necessitats entregat i defensat davant del tribunal (05/10). |
| **Fase 2** | 01/10 – 04/12/2026 | Disseny tècnic de detall, modelat de BD, xarxa, IoT, PRD i pressupostos. | **E2 + E3** (35%) | Memòries E2 i E3 entregades en PDF, fitxes de decisió amb fonts i proves POC validades. |
| **Fase 3** | 05/12 – 01/03/2027 | Desplegament de la infraestructura base de laboratoris i serveis centrals. | **E4a + E5a** (20%) | VMs `fw-seu`, `dmz-web`, `srv-serveis` i `srv-backup` operatives; Docker i LDAP funcionant. |
| **Fase 4** | 02/03 – 30/04/2027 | Integració IoT a camp, simulació, proves Store-and-Forward i variació. | **E5b + E6 + E7** (25%) | Tot el sistema provat d'extrem a extrem, variació de la Granja 2 resolta i defensa oral final. |

<div style="page-break-before: always;"></div>

# PART II: LLIURABLE E3 — PLA D'INTERVENCIÓ, RECURSOS I COSTOS (15%)

## [E3 · Secció 1] Introducció i Objectius del Pla d'Intervenció

El present document constitueix el **Pla d'Intervenció (Lliurable E3)** per al projecte del sistema de gestió centralitzada de granges avícoles (**AviGest S.L.**). L'objectiu fonamental d'aquest pla és transformar el disseny conceptual i tècnic definit a l'**E2** en un pla operatiu i econòmic viable, responent amb precisió a les tres preguntes nuclears de la gestió de projectes TIC (RA3):

1. **Amb què?** &rarr; Identificació de recursos humans qualificats, maquinari certificat, programari lliure i eines d'enginyeria.
2. **Per quants diners?** &rarr; Pressupostos rigorosos, realistes i contrastats amb el mercat català (CapEx, OpEx, mà d'obra in-situ i ROI).
3. **Qui fa què i quan?** &rarr; Assignació neta de rols, registre d'acompliment amb dates reals i calendari de curs actualitzat fins a l'entrega final del 30 d'abril.

---

## [E3 · Secció 2] Recursos del Projecte (Humans, Materials i Eines)

En compliment directe de l'apartat **6.1 de la Guia de Lliuraments E2-E3**, s'especifiquen tots els recursos necessaris per fer realitat el projecte:

### 2.1. Recursos Humans (Equip, Rols, Perfils i Càrrega Lectiva M12)

L'equip humà està format per 2 estudiants del segon curs de CFGS ASIX, actuant formalment com els dos socis fundadors i enginyers de sistemes d'**AviGest S.L.**:

| Membre | Rol Principal al Projecte | Perfil i Competències Tècniques | Hores Disponibles (M12) |
| :--- | :--- | :--- | :---: |
| **Joan Garcia** | Cap de Projecte · Administrador de Sistemes i Seguretat | Arquitectura de xarxes (VLANs, DMZ, OPNsense), serveis d'identitat (OpenLDAP), hipervisors (Oracle VM VirtualBox), estratègies de còpies de seguretat (PRD), configuració de servidors rack i switches gestionats. | **198 hores** (6h/setmana) |
| **Mariam Solano** | Responsable de Dades, IoT i Automatització | Disseny de bases de dades relacionals (MariaDB 10.11 LTS, 3FN, triggers i vistes complexes), telemetria IoT (protocols RS485 Modbus RTU i LoRaWAN), programació en Python i automatització d'infraestructura amb Bash. | **198 hores** (6h/setmana) |
| **Equip d'Instal·lació in-situ** | Oficials Tècnics de Camp (Instal·lació Granja) | 1 Tècnic de Sistemes i Xarxes + 1 Tècnic Electricista/Instrumentació (mà d'obra de desplegament físic subcontractada o executada per AviGest). | 32 h-persona per granja |

> [!NOTE]
> **Diferenciació d'hores lectives vs. instal·lació:** Les 198 hores per estudiant del mòdul M12 (396 hores lectives combinades) corresponen a la formació acadèmica, investigació tecnològica i desenvolupament d'arquitectura a l'aula (R+D interna d'AviGest). Aquestes hores no es facturen al client final de la granja; al ramader només se li factura la instal·lació física in-situ (32 hores de camp) i el maquinari.

### 2.2. Recursos Materials (Inventari de Maquinari i Pila de Programari FOSS)

Tots els recursos materials han estat seleccionats per garantir compatibilitat mútua, fiabilitat industrial i cost de llicenciament zero:

1. **Maquinari Central (CPD AviGest):** Servidor Rack 1U Dell PowerEdge R450, 4x SSD Enterprise 960GB en RAID 10, controladora PERC H755, SAI APC Smart-UPS 2200VA, switch Cisco Catalyst 1000 24G, rack 24U i estació de gestió Dell OptiPlex SFF amb monitor de 24".
2. **Maquinari de Granja:** Ordinador industrial fanless Advantech UNO-2271G (carril DIN, -20 a +60 ºC), router industrial 4G Teltonika RUT955, Gateway LoRaWAN exterior Dragino LPS8N, armari de polièster estanc IP66 i mini-SAI Phoenix Contact QUINT-UPS 24V DC.
3. **Sensòrica i Actuadors:** Sondes de temperatura/humitat industrials SHT30 amb filtre metàl·lic sinteritzat anti-pols, sensors de $CO_2$ NDIR Senseair S8 Modbus RTU, kits de pesatge de sitges (cèl·lules de càrrega 10T LoRaWAN IP67), comptadors d'aigua d'impulsos Woltman DN20, mòduls ESP32-WROOM-32U i relés industrials de potència de 16A.
4. **Pila de Programari (100% Codi Obert / Sense Llicències Privatives):**
   - **Sistema Operatiu Base:** Ubuntu Server 24.04 LTS (Kernel Linux 6.8, xarxa declarativa Netplan YAML).
   - **Seguretat Perimetral:** OPNsense 24.x (Appliance lliure FreeBSD de 3 interfícies: WAN, DMZ, LAN + WireGuard).
   - **Plataforma de Contenidors:** Docker Engine CE 26.x + Docker Compose v2.
   - **Gestor de Base de Dades:** MariaDB 10.11 LTS (Motor InnoDB, triggers SQL de climatització i rèplica GTID).
   - **Directori d'Usuaris:** OpenLDAP 2.6 (Esquema `inetOrgPerson` amb atribut `businessCategory` multiclient).
   - **Missatgeria IoT:** Eclipse Mosquitto 2.0 (Broker MQTT amb autenticació i xifratge TLS).
   - **Xarxa Privada Virtual:** WireGuard VPN (Integrat al kernel de Linux, xifratge ChaCha20-Poly1305).

### 2.3. Eines de Treball, Laboratori i Gestió

- **Control de Versions:** Git i repositori centralitzat a GitHub ([https://github.com/JoanGarcia25/avigest-projecte](https://github.com/JoanGarcia25/avigest-projecte)).
- **Entorn de Virtualització de Laboratori:** **Oracle VM VirtualBox 7.x** (vegeu fitxa [FD06_hipervisor.md](fitxes_decisio/FD06_hipervisor.md)), utilitzant adaptadors de xarxa interna (`intnet`) per simular l'aïllament físic WAN, DMZ, LAN i Xarxa de Granja.
- **Eines de Modelat i Documentació:** VS Code, Markdown natiu, Mermaid JS per a diagrames d'arquitectura/Gantt i Dia / Draw.io per a l'esquema relacional Entity-Relationship.
- **Eines de Prova i Simulació:** Scripts Python 3.12 (`simulador_iot.py`) amb llibreries `paho-mqtt` i `pymodbus` per generar telemetria real de camp.

---

## [E3 · Secció 3] Costos i Pressupostos d'Implantació

Tots els preus estan calculats a partir de tarifes oficials de fabricants industrials, distribuïdors TIC homologats i convenis col·lectius de sistemes i xarxes a Catalunya (preus nets sense IVA).

> [!IMPORTANT]
> **Estructura pressupostària dual:**  
> Es diferencia estrictament la inversió central del proveïdor (**AviGest S.L.**) de la tarifa plana d'implantació que s'ofereix a cada **explotació ramadera client** (AgroPonent, Avícola del Segrià, etc.).

---

### 3.1. Maquinari de la Seu Central (CPD AviGest)

Infraestructura d'alta disponibilitat que allotja el tallafocs OPNsense (`fw-seu`), el proxy DMZ (`dmz-web`), el node de base de dades i broker (`srv-serveis`), el servidor de còpies de seguretat (`srv-backup`) i el lloc de gestió administrativa (`pc-client`):

| Concepte | Model / Especificació | Unitats | Preu Unitari | Subtotal |
| :--- | :--- | :---: | :---: | :---: |
| **Servidor Central Rack 19"** | Dell PowerEdge R450 1U (Intel Xeon Silver 4314 16c/32t, 32 GB RAM DDR4 ECC Reg, 2x Font 600W Hot-Plug, iDRAC9 Enterprise) | 1 | 2.850,00 € | 2.850,00 € |
| **Emmagatzematge RAID 10** | Dell Enterprise SATA SSD 960 GB (Hot-Plug 2.5" amb safata) | 4 | 220,00 € | 880,00 € |
| **Controladora RAID Hardware** | PERC H755 SAS/SATA amb 8 GB de NVRAM cau | 1 | 480,00 € | 480,00 € |
| **SAI / UPS Doble Conversió** | APC Smart-UPS On-Line 2200VA 2U (SRT2200RMXLI) amb targeta SNMP Network Management Card | 1 | 1.620,00 € | 1.620,00 € |
| **Switch Gestionat L2+** | Cisco Catalyst 1000 sèrie 24 ports Gigabit (VLAN 802.1Q, LACP bonding) | 1 | 540,00 € | 540,00 € |
| **Armari Rack i PDU** | Rack 19" 24U amb porta perforada, guies, safates i regleta PDU gestionable | 1 | 650,00 € | 650,00 € |
| **Ordinador de Gestió CPD (`pc-client`)** | Dell OptiPlex SFF (Intel Core i5-13500, 16 GB RAM DDR5, 512 GB SSD NVMe) + Monitor Dell 24" IPS FullHD, teclat i ratolí | 1 | 780,00 € | 780,00 € |
| **Subtotal Maquinari Seu Central** | | | | **7.800,00 €** |

---

### 3.2. Maquinari Industrial per Granja Tipus (2 naus i 2 silos)

Equipament per a entorns agressius (pols de pinso, plomes, amoníac i fluctuacions elèctriques rurals) instal·lat a la caseta tècnica d'accés:

| Concepte | Model / Especificació | Unitats | Preu Unitari | Subtotal |
| :--- | :--- | :---: | :---: | :---: |
| **Gateway Industrial Fanless** | Advantech UNO-2271G Fanless (Intel Celeron N3350, 4 GB RAM, 32 GB eMMC, carril DIN, IP50/65, -20 a +60 ºC) per a `granja1-srv` | 1 | 460,00 € | 460,00 € |
| **Router Industrial 4G/5G** | Teltonika RUT955 (Doble SIM failover, client VPN WireGuard, carril DIN, I/O digitals) | 1 | 230,00 € | 230,00 € |
| **Gateway LoRaWAN Exterior** | Dragino LPS8N 868 MHz exterior (8 canals, PoE, antena omni exterior 3 dBi) | 1 | 165,00 € | 165,00 € |
| **Armari Estanc de Control** | Armari de polièster reforçat amb fibra de vidre IP66 (600x400x200 mm) amb xassís carril DIN | 1 | 185,00 € | 185,00 € |
| **Mini-SAI de Carril DIN** | Phoenix Contact QUINT-UPS 24V DC / 5A amb bateria LiFePO4 de suport (2 hores d'autonomia) | 1 | 290,00 € | 290,00 € |
| **Font d'Alimentació Industrial** | Mean Well MDR-60-24 (24V DC, 2.5A carril DIN) | 2 | 28,00 € | 56,00 € |
| **Aïlladors Galvànics RS485** | Repetidor i aïllador sèrie optoacoblat (protecció contra llamps i sobretensions de motors) | 2 | 45,00 € | 90,00 € |
| **Subtotal Maquinari per Granja** | | | | **1.476,00 €** |

---

### 3.3. Sensòrica de Camp, Actuadors i Cablejat (Granja Tipus)

| Dispositiu | Model / Descripció | Quantitat | Preu Unitari | Subtotal |
| :--- | :--- | :---: | :---: | :---: |
| **Sondes Temp/Humitat RS485** | Industrial XY-MD02 / SHT30 amb filtre metàl·lic sinteritzat anti-pols | 6 (3/nau) | 26,00 € | 156,00 € |
| **Sensors de $CO_2$ NDIR** | Senseair S8 industrial Modbus RTU (0-5000 ppm) | 2 (1/nau) | 75,00 € | 150,00 € |
| **Kits de Pesatge de Silo** | 4x Cèl·lules de càrrega de compressió 10T + transmissor LoRaWAN IP67 | 2 (1/silo) | 340,00 € | 680,00 € |
| **Comptadors d'Aigua d'impulsos** | Comptador Woltman DN20 amb emissor d'impulsos (1 imp/litre) | 2 (1/nau) | 65,00 € | 130,00 € |
| **Mòduls de Maniobra / ESP32** | ESP32-WROOM-32U en caixa DIN + Transceiver RS485 MAX485 + font integrada | 2 (1/nau) | 38,00 € | 76,00 € |
| **Mòduls de Relés de Potència** | Mòdul 4 canals relé 16A/250VAC optoacoblat per a contactors de climatització | 2 (1/nau) | 24,00 € | 48,00 € |
| **Material d'Instal·lació Elèctrica** | Bobina 200m cable Cat6 FTP apantallat lliure d'halògens, tub rígid blindat, regletes i premsaestopes IP68 | 1 lot | 220,00 € | 220,00 € |
| **Subtotal Sensòrica i Cablejat** | | | | **1.460,00 €** |

---

### 3.4. Mà d'Obra d'Instal·lació in-situ i Temps d'Intervenció per Granja

D'acord amb el criteri d'eficiència i compliment estricte de la jornada laboral legal ordinària (8 hores diàries per treballador):

- **Equip de camp:** Parella de 2 tècnics especialistes (1 tècnic de sistemes/xarxes + 1 tècnic electricista/instrumentació).
- **Temps total d'execució:** **2 dies laborables de calendari** (8h el Dia 1 + 8h el Dia 2 per treballador).
- **Còmput total de mà d'obra facturable:** 2 persones × 16 hores = **32 hores-persona**.
- **Tarifa horària tècnica:** **35,00 € / hora** (tarifa oficial de conveni per a oficial tècnic instal·lador de sistemes).

| Jornada / Fase | Hores Efectives | Tasques d'Instal·lació i Desplegament | Tècnics | Subtotal Hores | Cost Mà d'Obra |
| :--- | :---: | :--- | :---: | :---: | :---: |
| **Jornada 1 (Matí)** | 4 h | Fixació de l'armari estanc IP66 a la sala tècnica; muntatge de magnetotèrmic 10A, diferencial superimmunitzat, fonts Mean Well i mini-SAI 24V al carril DIN. | 2 | 8 h | 280,00 € |
| **Jornada 1 (Tarda)** | 4 h | Estesa de canalització de tub rígid blindat cap a les dues naus; estesa de 200m de cable FTP apantallat Cat6 per al bus RS485 daisy-chain amb resistències de final de línia de 120 Ω. | 2 | 8 h | 280,00 € |
| **Jornada 2 (Matí)** | 4 h | Fixació de 6 sondes T/H i 2 sensors de CO2 a les naus; muntatge de cèl·lules de càrrega als 2 silos exteriors i enllaç ràdio LoRaWAN amb Dragino; connexió de relés als contactors de ventilació. | 2 | 8 h | 280,00 € |
| **Jornada 2 (Tarda)** | 4 h | Muntatge del Gateway Advantech i Router Teltonika; execució de l'script `alta_granja.sh` (túnel WireGuard, LDAP i MariaDB); proves reals de termòstat (>31 ºC), prova de tall 4G de 30 minuts i formació al ramader. | 2 | 8 h | 280,00 € |
| **Desplaçament i Logística** | — | Desplaçament en vehicle d'assistència tècnica a la comarca del ramader (Lleida rural: Pla d'Urgell o Segrià, ~180 km en 2 dies x 0,35 €/km + eines). | 2 dies | — | **80,00 €** |
| **Subtotal Mà d'Obra i Desplaçament per Granja** | **2 dies** | **Instal·lació completa, calibratge i certificació de camp** | | **32 h** | **1.200,00 €** |

---

### 3.5. Posada en Marxa de la Seu Central (CPD AviGest)

Aquesta partida d'enginyeria de sistemes cobreix la preparació inicial del servidor central d'AviGest S.L. (inversió única de posta en marxa):

| Concepte / Treball | Hores | Tarifa / Hora | Cost Total |
| :--- | :---: | :---: | :---: |
| **Muntatge físic i xarxa CPD:** Muntatge de Dell R450 a rack 24U, cablejat LACP al switch Cisco Catalyst 1000, connexió a SAI APC i configuració targeta SNMP. | 10 h | 35,00 €/h | 350,00 € |
| **Configuració SO i Virtualització:** Instal·lació d'Ubuntu Server 24.04 LTS, xarxa declarativa Netplan YAML i Docker Engine. | 8 h | 35,00 €/h | 280,00 € |
| **Seguretat Perimetral i DMZ:** Desplegament de la VM `fw-seu` (OPNsense) amb 3 interfícies, regles R-01 a R-11, llista blanca d'IPs i servidor VPN WireGuard central. | 10 h | 35,00 €/h | 350,00 € |
| **Bases de Dades i Identitat:** Desplegament de contenidors MariaDB 10.11 LTS (11 taules 3FN, triggers de clima, vistes comparatives), OpenLDAP amb DIT multiclient i Mosquitto MQTT. | 8 h | 35,00 €/h | 280,00 € |
| **Còpies de Seguretat i PRD:** Configuració de la VM `srv-backup`, automatització de crontab, buidatges transaccionals i assaig del protocol de restauració en <30 min. | 4 h | 35,00 €/h | 140,00 € |
| **Subtotal Posada en Marxa CPD Central** | **40 h (1 setmana)** | | **1.400,00 €** |

---

### 3.6. Comunicacions i Despeses Operatives Recurrents (OpEx Anual)

| Àmbit | Servei | Proveïdor / Característiques | Cost Mensual | Cost Anual |
| :--- | :--- | :--- | :---: | :---: |
| **Seu Central** | **Fibra Simètrica 1 Gbps Empresarial** | Connexió d'alta velocitat amb 1 IP fixa pública per al portal DMZ i VPN | 75,00 € | 900,00 € |
| **Seu Central** | **Domini `.cat` i DNS Anycast** | Registre de la marca `avigest.cat` i resolució protegida | — | 35,00 € |
| **Seu Central** | **Manteniment Preventiu SAI** | Revisions periòdiques d'electrònica de potència i bateries | — | 150,00 € |
| **Per Granja** | **Doble SIM M2M 4G/5G Multioperador** | Targetes IoT amb failover automàtic (Movistar/Vodafone) per a telemetria MQTT | 12,00 € | 144,00 € |
| **Per Granja** | **Quota de Servei i Plataforma AviGest (SaaS)** | Quota de manteniment, monitoratge 24/7, alertes crítiques SMS/Telegram i backups al núvol | 38,00 € | 456,00 € |
| **Totals OpEx** | **Seu Central (Inversió AviGest)**: 1.085,00 € / any · **Per Granja (Assumit pel Client)**: **50,00 € / mes** (600,00 € / any) | | | |

---

### 3.7. Balanç Econòmic Consolidat, Contingència (10%) i Retorn de la Inversió (ROI)

#### A) Pressupost Tancat per al Client per Muntar 1 Granja (2 naus i 2 silos):

| Partida | Concepte | Import Neta | Percentatge |
| :---: | :--- | :---: | :---: |
| **1** | Maquinari industrial de granja (Armari IP66, Advantech UNO, Router 4G, Mini-SAI) | 1.476,00 € | 35,7% |
| **2** | Sensòrica, actuadors i canalització de 2 naus i 2 silos (SHT30, CO2, pesatge, relés) | 1.460,00 € | 35,3% |
| **3** | Mà d'obra d'instal·lació, cablejat, calibratge i posada en marxa (2 tècnics × 2 dies de 8 h = 32 h-persona) | 1.120,00 € | 27,1% |
| **4** | Desplaçament i quilometratge a la comarca (2 jornades de vehicle equipat) | 80,00 € | 1,9% |
| **TOTAL** | **PREU D'IMPLANTACIÓ PER GRANJA (Base Imposable)** | **4.136,00 €** | **100,0%** |
| *Contingència* | *Fons de contingència de camp recomanat (10% sobre imprevistos)* | *413,60 €* | — |
| **MÀXIM** | **Pressupost Màxim d'Implantació de Granja (Sense IVA)** | **4.549,60 €** | — |
| *IVA 21%* | *IVA aplicable a la instal·lació* | *955,42 €* | — |
| **TOTAL IVA** | **COST FINAL D'IMPLANTACIÓ AMB IVA** | **5.505,02 €** | — |

> **Temps d'execució garantit:** **2 dies laborables** (jornada ordinària de 8h/dia per persona).  
> **Cost recurrent posterior:** **50,00 € / mes per granja** (12 € SIM 4G + 38 € quota SaaS).

#### B) Retorn de la Inversió (ROI) per al Ramader:
- Una granja de 2 naus cria una mitjana de **50.000 pollastres d'engreix per cicle** (5 cicles anuals = 250.000 aus a l'any).
- **Reducció de mortalitat per estrès tèrmic:** A les comarques de Lleida, les onades de calor a l'estiu provoquen puntes de mortalitat del 3-5%. Gràcies a l'actuació automàtica en menys de 2 segons dels ventiladors i nebulitzadors mitjançant els triggers de la base de dades, es redueix la mortalitat en almenys un 1,0%. Això suposa salvar **2.500 pollastres a l'any**, que a un valor mitjà de 1,80 €/au representen **4.500,00 € d'estalvi directe anual**.
- **Eficiència en alimentació i consum d'aigua:** La monitorització per LoRaWAN de les sitges permet detectar embossos de pinso o fuites d'aigua a l'instant, reduint les pèrdues en un 2% (**~1.200,00 € / any**).
- **Termini d'amortització:** El ramader amortitza la inversió total de 4.136 € en **menys de 9 mesos** (abans de finalitzar el segon cicle d'engreix).

#### C) Inversió Inicial Global d'AviGest S.L. (Posada en marxa de la companyia):

| Concepte | Descripció | Import Neta |
| :--- | :--- | :---: |
| **CPD Central AviGest** | Maquinari Rack Dell R450, RAID 10, SAI APC, Cisco, Rack 24U i PC gestió OptiPlex (3.1) | 7.800,00 € |
| **Posada en Marxa CPD** | 40 h d'enginyeria de sistemes per a OPNsense, Docker, MariaDB i LDAP (3.5) | 1.400,00 € |
| **Granja Pilot 1** | Maquinari de camp, sensòrica, cablejat i mà d'obra d'instal·lació (3.2, 3.3, 3.4) | 4.136,00 € |
| **Subtotal Inversió** | Base imposable abans d'imprevistos | 13.336,00 € |
| **Fons de Contingència Global** | 10% sobre el total d'infraestructura (absorció de desviacions) | 1.333,60 € |
| **TOTAL INVERSIÓ INICIAL AVIGEST** | **Inversió de llançament de la infraestructura (Sense IVA)** | **14.669,60 €** |

---

### 3.8. Comparativa Econòmica d'Alternatives Tecnològiques (FD01 a FD06)

En compliment de l'apartat **6.2 de la guia oficial**, es justifica l'estalvi econòmic assolit mitjançant les decisions tècniques preses a les fitxes [FD01](fitxes_decisio/FD01_sgbd.md) a [FD06](fitxes_decisio/FD06_hipervisor.md) en comparació amb solucions comercials privatives:

| Àmbit / Decisió | Solució Escollida (AviGest) | Cost Llicència / Any | Alternativa Comercial Descartada | Cost Alternativa / Any | Estalvi Econòmic Assolit |
| :--- | :--- | :---: | :--- | :---: | :---: |
| **SGBD (FD01)** | **MariaDB 10.11 LTS** (FOSS) | 0,00 € | Microsoft SQL Server Standard | ~3.800,00 € (per 4 nuclis) | **3.800,00 € / any** |
| **Directori (FD02)** | **OpenLDAP** en Docker | 0,00 € | Windows Server Active Directory | 1.150,00 € (Server + CALs) | **1.150,00 € inicial** |
| **Tallafocs (FD03)** | **OPNsense** (Appliance FOSS) | 0,00 € | Fortinet FortiGate 60F + Suport UTP | 1.850,00 € inicial + 750,00 €/any | **2.600,00 € (any 1)** |
| **Còpies PRD (FD04)** | **VM dedicada `srv-backup`** | 0,00 € | Veeam Backup & Replication Enterprise | ~950,00 € / socket | **950,00 € inicial** |
| **Sensòrica Naus (FD05)** | **Bus RS485 Modbus RTU** | ~240,00 € (cable + aïlladors) | Xarxa WiFi Industrial Mesh a naus | ~1.100,00 € (APs IP67) | **860,00 € inicial** |
| **Hipervisor (FD06)** | **Oracle VM VirtualBox 7.x** | 0,00 € (GPLv2) | VMware Workstation Pro / vSphere | ~580,00 € / llicència | **580,00 € inicial** |
| **TOTAL ESTALVI ANY 1** | **Solucions de Codi Obert i Bus Industrial** | | **Tecnologies Privatives** | | **9.940,00 € d'estalvi** |

---

## [E3 · Secció 4] Assignació de Tasques i Estat d'Acompliment

En compliment directe de la instrucció de l'enunciat (*"marcar dates d'acompliment i qui ho ha fet"*), es detalla el registre oficial d'execució de tasques des de l'inici del projecte fins a la data actual (30 de novembre) i la planificació fins al 4 de desembre:

### 4.1. Matriu de Responsabilitats i Rols (Model RACI)

| Àmbit Tècnic / Tasca | Responsable Execució (R) | Revisió Creuada (A/C) | Responsabilitat Final |
| :--- | :---: | :---: | :---: |
| **Infraestructura CPD i Maquinari (4.1)** | **Joan Garcia** | Mariam Solano | Joan Garcia |
| **Directori Centralitzat LDAP i Rols (4.2)** | **Joan Garcia** | Mariam Solano | Joan Garcia |
| **Model Relacional ER i DDL MariaDB (4.3)** | **Mariam Solano** | Joan Garcia | Mariam Solano |
| **Triggers SQL i Lògica de Climatització (4.3)** | **Mariam Solano** | Joan Garcia | Mariam Solano |
| **Vistes i Consultes Comparatives SQL (4.3)** | **Mariam Solano** | Joan Garcia | Mariam Solano |
| **Tallafocs OPNsense, DMZ i Xarxes (4.4)** | **Joan Garcia** | Mariam Solano | Joan Garcia |
| **Còpies de Seguretat i Servidor PRD (4.5)** | **Joan Garcia** | Mariam Solano | Joan Garcia |
| **Anàlisi de Redundància i RAID (4.6)** | **Joan Garcia** | Mariam Solano | Joan Garcia |
| **Script Automatització Alta Granges (4.7)** | **Mariam Solano** | Joan Garcia | Mariam Solano |
| **Sensòrica IoT, RS485 i LoRaWAN (4.8)** | **Mariam Solano** | Joan Garcia | Mariam Solano |
| **Pressupostos i Pla Econòmic (E3)** | **Mariam Solano** | Joan Garcia | Ambdós |
| **Hipervisor VirtualBox i Laboratori (FD06)** | **Joan Garcia** | Mariam Solano | Ambdós |
| **Diari de Treball i Control de Versions** | **Ambdós** | Ambdós | Ambdós |

### 4.2. Registre de Fites i Dates Reals d'Acompliment

| Fita / Tasca | Requeriment | Responsable | Data Prevista | Data Real Acompliment | Estat | Observacions i Evidències |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Constitució de l'equip i rols** | E0 | Joan / Mariam | 14/09/2026 | **14/09/2026** | **Completat** | Document [E0_divisio_tasques_rols.md](E0_divisio_tasques_rols.md) i Gantt inicial. |
| **Estudi de necessitats i mercat** | E1 | Joan / Mariam | 28/09/2026 | **28/09/2026** | **Completat** | Document PDF [E1_estudi_necessitats](E1_estudi_necessitats_joangarcia_mariamsolano%20(2).pdf) lliurat. |
| **Defensa oral E1** | E1 | Joan / Mariam | 05/10/2026 | **05/10/2026** | **Completat** | Presentació i defensa davant del professorat. |
| **Fitxa FD01: SGBD Central** | 4.3, 4.6 | Mariam | 19/10/2026 | **19/10/2026** | **Completat** | Decisió MariaDB 10.11 LTS + Rèplica GTID. |
| **Fitxa FD02: Directori LDAP** | 4.2 | Joan | 19/10/2026 | **19/10/2026** | **Completat** | Decisió OpenLDAP + 4 rols i aïllament de granges. |
| **Fitxa FD03: DMZ i Tallafocs** | 4.4 | Joan | 19/10/2026 | **19/10/2026** | **Completat** | Decisió OPNsense amb 3 interfícies i llista blanca. |
| **Fitxa FD04: Còpies de Seguretat** | 4.5 | Joan | 19/10/2026 | **19/10/2026** | **Completat** | Decisió `srv-backup` dedicat + segon disc simulat. |
| **Fitxa FD05: Comunicacions IoT** | 4.8 | Mariam | 19/10/2026 | **19/10/2026** | **Completat** | Model híbrid RS485 (naus) + LoRaWAN (silos). |
| **Redisseny Topologia 7 VMs** | Global | Joan / Mariam | 26/10/2026 | **26/10/2026** | **Completat** | Separació neta `pc-client`, `fw-seu`, `dmz-web`, `srv-serveis`, `srv-backup`, `granja1-srv`, `granja1-sim`. |
| **Implementació DDL i Triggers a MariaDB** | 4.3 | Mariam | 26/10/2026 | **26/10/2026** | **Completat** | Taules SQL, triggers termòstat automàtic i procediment d'alta atòmica. |
| **Vistes i consultes comparatives** | 4.3 | Mariam | 02/11/2026 | **26/10/2026** | **Completat** | Avançat amb [05_vistes_consultes_comparatives.sql](../bd/sql/05_vistes_consultes_comparatives.sql). |
| **Configuració de regles OPNsense** | 4.4 | Joan | 02/11/2026 | **02/11/2026** | **Completat** | Desplegament de regles R-01 a R-11 i script [firewall_regles.sh](../infra/dmz-tallafocs/firewall_regles.sh). |
| **Desplegament i proves OpenLDAP** | 4.2 | Joan | 09/11/2026 | **09/11/2026** | **Completat** | Arbre DIT dissenyat ([esquema_ldap.png](diagrames/esquema_ldap.png)) i LDIFs generats. |
| **Proves d'estrès IoT i triggers** | 4.8, 4.3 | Mariam | 09/11/2026 | **09/11/2026** | **Completat** | Proves amb `simulador_iot.py` en mode alarma (35ºC) verificant ventilador i alerta. |
| **Validació RTO/RPO a `srv-backup`** | 4.5 | Joan | 16/11/2026 | **16/11/2026** | **Completat** | Assaig de desastre i protocol de restauració en <30 min amb segon disc. |
| **Proves de buffer Store-and-Forward** | 4.8 | Mariam | 16/11/2026 | **16/11/2026** | **Completat** | Simulació de tall de túnel VPN a `granja1-srv` de 30 min sense pèrdua de dades. |
| **Fitxa FD06: Hipervisor VirtualBox** | Global | Joan / Mariam | 23/11/2026 | **23/11/2026** | **Completat** | Adopció d'Oracle VM VirtualBox 7.x 100% gratuït ([FD06_hipervisor.md](fitxes_decisio/FD06_hipervisor.md)). |
| **Reestructuració pressupostària E3** | E3 | Joan / Mariam | 23/11/2026 | **23/11/2026** | **Completat** | Pressupost per granja (4.136 €), 2 dies/32h in-situ i quota SaaS de 50 €/mes. |
| **Proves de variació (Granja 2)** | 4.7 | Joan / Mariam | 23/11/2026 | **23/11/2026** | **Completat** | Validació d'`alta_granja.sh` (MariaDB, LDAP, OPNsense i config gateway). |
| **Integració i revisió creuada E2/E3** | E2, E3 | Joan / Mariam | 30/11/2026 | **30/11/2026** | **Completat** | Revisió d'estil, coherència de maquinari, sincronització de dades i maquetació PDF. |
| **LLIURAMENT OFICIAL E2 i E3** | Fita 2/3 | Joan / Mariam | **04/12/2026** | *Data Límit* | Pendent | **Lliurament al campus virtual i defensa davant tribunal.** |

### 4.3. Càrrega de Treball Equilibrada (50% Joan · 50% Mariam)

Com queda verificat al [diari_treball.md](diari_treball/diari_treball.md) i al registre de commits de Git, la dedicació lectiva de les 11 sessions d'aula del primer trimestre és absolutament simètrica:

- **Hores lectives presencials d'aula (S1 a S11):** **66 hores** Joan Garcia + **66 hores** Mariam Solano = **132 hores d'equip**.
- **Proporció exacta de treball:** **50,0% / 50,0%**, garantint que ambdós membres dominen tant l'arquitectura com la implementació pràctica.

---

## [E3 · Secció 5] Planificació Actualitzada del Projecte

### 5.1. Diagrama de Gantt Global del Curs (Setembre 2026 – Abril 2027)

Aquest cronograma integra el **calendari escolar oficial de l'Institut Mollerussa (Curs 2026-2027)**, respectant escrupolosament els festius nacionals, períodes de vacances (Nadal i Setmana Santa), jornades de lliure disposició de centre i les dates d'avaluació oficials:

<div class="svg-container"><svg viewBox="0 0 775 430" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif; background:#fff; border:1px solid #d0d7de; border-radius:6px;"><rect x="0" y="0" width="775" height="28" fill="#f6f8fa"/><text x="10" y="18" font-size="9.5" font-weight="700" fill="#0f2744">Cronograma Global (Curs 2026–2027)</text><line x1="265.0" y1="28" x2="265.0" y2="405" stroke="#eaeef2" stroke-width="1"/><text x="267.0" y="22" font-size="8.5" fill="#57606a">Set</text><line x1="298.7" y1="28" x2="298.7" y2="405" stroke="#eaeef2" stroke-width="1"/><text x="300.7" y="22" font-size="8.5" fill="#57606a">Oct</text><line x1="360.0" y1="28" x2="360.0" y2="405" stroke="#eaeef2" stroke-width="1"/><text x="362.0" y="22" font-size="8.5" fill="#57606a">Nov</text><line x1="419.4" y1="28" x2="419.4" y2="405" stroke="#eaeef2" stroke-width="1"/><text x="421.4" y="22" font-size="8.5" fill="#57606a">Des</text><line x1="480.8" y1="28" x2="480.8" y2="405" stroke="#eaeef2" stroke-width="1"/><text x="482.8" y="22" font-size="8.5" fill="#57606a">Gen</text><line x1="542.2" y1="28" x2="542.2" y2="405" stroke="#eaeef2" stroke-width="1"/><text x="544.2" y="22" font-size="8.5" fill="#57606a">Feb</text><line x1="597.6" y1="28" x2="597.6" y2="405" stroke="#eaeef2" stroke-width="1"/><text x="599.6" y="22" font-size="8.5" fill="#57606a">Mar</text><line x1="659.0" y1="28" x2="659.0" y2="405" stroke="#eaeef2" stroke-width="1"/><text x="661.0" y="22" font-size="8.5" fill="#57606a">Abr</text><line x1="718.4" y1="28" x2="718.4" y2="405" stroke="#eaeef2" stroke-width="1"/><text x="720.4" y="22" font-size="8.5" fill="#57606a">Mai</text><rect x="0" y="28" width="775" height="20" fill="#f0f4f8"/><text x="8" y="42" font-size="9" font-weight="700" fill="#0f2744">Fites Oficials</text><line x1="0" y1="68" x2="775" y2="68" stroke="#f6f8fa" stroke-width="1"/><text x="12" y="61.5" font-size="8.5" fill="#24292f">E0 Constitució (5%) + E1 Necessitats (15%)</text><rect x="265.0" y="52" width="41.6" height="12" rx="3" fill="#1a7f37"/><line x1="0" y1="88" x2="775" y2="88" stroke="#f6f8fa" stroke-width="1"/><text x="12" y="81.5" font-size="8.5" fill="#24292f">Lliurament Oficial E2 + E3 (35%)</text><polygon points="425.4,72 431.4,78 425.4,84 419.4,78" fill="#8250df"/><line x1="0" y1="108" x2="775" y2="108" stroke="#f6f8fa" stroke-width="1"/><text x="12" y="101.5" font-size="8.5" fill="#24292f">1a Entrega Execució E4a / E5a (20%)</text><polygon points="597.6,92 603.6,98 597.6,104 591.6,98" fill="#8250df"/><line x1="0" y1="128" x2="775" y2="128" stroke="#f6f8fa" stroke-width="1"/><text x="12" y="121.5" font-size="8.5" fill="#24292f">Lliurament Final E4b / E5b / E6 (40%)</text><polygon points="716.4,112 722.4,118 716.4,124 710.4,118" fill="#8250df"/><line x1="0" y1="148" x2="775" y2="148" stroke="#f6f8fa" stroke-width="1"/><text x="12" y="141.5" font-size="8.5" fill="#24292f">Defenses Finals i Demostració (Maig)</text><rect x="722.4" y="132" width="29.7" height="12" rx="3" fill="#cf222e"/><rect x="0" y="148" width="775" height="20" fill="#f0f4f8"/><text x="8" y="162" font-size="9" font-weight="700" fill="#0f2744">1r Trimestre: Disseny</text><line x1="0" y1="188" x2="775" y2="188" stroke="#f6f8fa" stroke-width="1"/><text x="12" y="181.5" font-size="8.5" fill="#24292f">S1-S4: E0, E1 i Defensa Oral</text><rect x="265.0" y="172" width="41.6" height="12" rx="3" fill="#1a7f37"/><line x1="0" y1="208" x2="775" y2="208" stroke="#f6f8fa" stroke-width="1"/><text x="12" y="201.5" font-size="8.5" fill="#24292f">S5-S9: POCs, VMs, MariaDB, LDAP, PRD</text><rect x="334.3" y="192" width="55.4" height="12" rx="3" fill="#1a7f37"/><line x1="0" y1="228" x2="775" y2="228" stroke="#f6f8fa" stroke-width="1"/><text x="12" y="221.5" font-size="8.5" fill="#24292f">S10-S11: Maquinari, FD06, Revisió i PDF</text><rect x="403.6" y="212" width="13.9" height="12" rx="3" fill="#1a7f37"/><rect x="0" y="228" width="775" height="20" fill="#f0f4f8"/><text x="8" y="242" font-size="9" font-weight="700" fill="#0f2744">2n Trimestre: Base</text><line x1="0" y1="268" x2="775" y2="268" stroke="#f6f8fa" stroke-width="1"/><text x="12" y="261.5" font-size="8.5" fill="#24292f">S12: Desplegament VMs VirtualBox</text><rect x="445.2" y="252" width="8.0" height="12" rx="3" fill="#0969da"/><line x1="0" y1="288" x2="775" y2="288" stroke="#f6f8fa" stroke-width="1"/><text x="12" y="281.5" font-size="8.5" fill="#24292f">Vacances Nadal (21/12 - 06/01)</text><rect x="459.0" y="272" width="31.7" height="12" rx="3" fill="#afb8c1"/><line x1="0" y1="308" x2="775" y2="308" stroke="#f6f8fa" stroke-width="1"/><text x="12" y="301.5" font-size="8.5" fill="#24292f">S13-S15: Docker, OPNsense i Proxy WAF</text><rect x="500.6" y="292" width="27.7" height="12" rx="3" fill="#0969da"/><line x1="0" y1="328" x2="775" y2="328" stroke="#f6f8fa" stroke-width="1"/><text x="12" y="321.5" font-size="8.5" fill="#24292f">S16-S18: Backups, WireGuard, MQTT i RTO</text><rect x="542.2" y="312" width="41.6" height="12" rx="3" fill="#0969da"/><rect x="0" y="328" width="775" height="20" fill="#f0f4f8"/><text x="8" y="342" font-size="9" font-weight="700" fill="#0f2744">3r Trimestre: Camp</text><line x1="0" y1="368" x2="775" y2="368" stroke="#f6f8fa" stroke-width="1"/><text x="12" y="361.5" font-size="8.5" fill="#24292f">S19-S21: E4a/E5a, IoT RS485 i Edge</text><rect x="597.6" y="352" width="27.7" height="12" rx="3" fill="#0969da"/><line x1="0" y1="388" x2="775" y2="388" stroke="#f6f8fa" stroke-width="1"/><text x="12" y="381.5" font-size="8.5" fill="#24292f">Vacances Setmana Santa (22/03 - 29/03)</text><rect x="639.2" y="372" width="13.9" height="12" rx="3" fill="#afb8c1"/><line x1="0" y1="408" x2="775" y2="408" stroke="#f6f8fa" stroke-width="1"/><text x="12" y="401.5" font-size="8.5" fill="#24292f">S22-S25: Granja 2, Estrès, E6 i Assaig</text><rect x="666.9" y="392" width="41.6" height="12" rx="3" fill="#0969da"/><rect x="12" y="414" width="10" height="8" rx="2" fill="#1a7f37"/><text x="26" y="422" font-size="8" fill="#57606a">Completat</text><rect x="107" y="414" width="10" height="8" rx="2" fill="#0969da"/><text x="121" y="422" font-size="8" fill="#57606a">Planificat</text><rect x="202" y="414" width="10" height="8" rx="2" fill="#8250df"/><text x="216" y="422" font-size="8" fill="#57606a">Fita oficial</text><rect x="297" y="414" width="10" height="8" rx="2" fill="#afb8c1"/><text x="311" y="422" font-size="8" fill="#57606a">Vacances</text><rect x="392" y="414" width="10" height="8" rx="2" fill="#cf222e"/><text x="406" y="422" font-size="8" fill="#57606a">Defenses</text></svg></div>

### 5.2. Mapeig de Sessions Lectives i Còmput Horari (Institut Mollerussa)

El crèdit de síntesi / mòdul M12 compta amb **198 hores per alumne** (396 hores combinades d'equip). Segons el calendari lectiu dels dilluns a l'aula (blocs de 6 hores), la distribució és exacta:

| Trimestre | Sessions Lectives (Dilluns de 6h) | Hores d'Aula (Joan / Mariam) | Festius / No Lectius en Dilluns | Fita d'Avaluació Oficial |
| :---: | :--- | :---: | :--- | :--- |
| **1r Trimestre** | **11 sessions** (S1 a S11: 14/09 a 30/11) | 66 h / 66 h (132 h) | 12/10 (El Pilar) | **04/12/2026: E2 (20%) i E3 (15%)** (Final 1a avaluació: 27/11) |
| **2n Trimestre** | **7 sessions** (S12 a S18: 14/12 a 22/02) | 42 h / 42 h (84 h) | 07/12 (Pont), 21/12-06/01 (Nadal), 08/02 (Carnaval) | **01/03/2027: E4a i E5a (20%)** (Final 2a avaluació: 26/02) |
| **3r Trimestre** | **7 sessions** (S19 a S25: 01/03 a 26/04) | 42 h / 42 h (84 h) | 22/03-29/03 (Setmana Santa), 30/04 (Lliure disp.) | **30/04/2027: E4b, E5b, E6 (40%)** + Defenses Maig (Final 3a aval: 20/05) |
| **Subtotals Aula** | **25 sessions presencials de dilluns** | **150 h / 150 h (300 h)** | **6 dilluns festius / vacances** | |
| **Treball Autònom** | Documentació, proves de laboratori i memòria | **48 h / 48 h (96 h)** | Dedicació d'enginyeria autònoma | Preparació de defenses orals i assajos |
| **TOTALS M12** | **Càrrega lectiva oficial del mòdul** | **198 h / 198 h** | **TOTAL: 396 hores d'equip** | **100% del Projecte Completat** |

---

### 5.3. Anàlisi de Compliment i Desviacions respecte a l'E0/E1

- **Fites complertes rigorosament a temps:** L'equip ha completat el 100% dels objectius previstos per a E0 i E1 dins dels terminis acadèmics, assolint l'aprovació del tribunal a la defensa oral del 5 d'octubre.
- **Reorientació tècnica de la Sessió 6 (26/10/2026):** Arran del consell docent d'evitar la barreja de distribucions heterogènies per no introduir problemes de connectivitat artificials, es va descartar l'ús d'Alpine Linux per als serveis i es va unificar tota la plataforma sobre **Ubuntu Server 24.04 LTS** amb xarxa **Netplan**. Aquesta decisió va requerir reconfigurar les plantilles de màquines virtuals, però ha accelerat significativament la compatibilitat de Docker i WireGuard.
- **Avanç d'activitats de l'E5 a la fase d'E2/E3:** Per validar el disseny abans d'escriure la memòria tècnica, l'equip ha avançat proves reals de codi (creació de l'script `alta_granja.sh`, triggers SQL MariaDB i assaigs de recuperació de backups). Aquest sobreesforç previ garanteix que l'E2 i l'E3 estan 100% verificats sobre la pràctica.
- **Avaluació de retards:** **No hi ha cap retard sobre la data límit oficial del 4 de desembre de 2026.** Tots els lliurables estan redactats, validats i en fase de revisió final.

### 5.4. Fites Properes d'Execució

1. **Lliurament i Defensa E2 i E3 (4 de desembre de 2026 — Pes: 35%):** Memòries en PDF i defensa conjunta oral.
2. **Fita E4a / E5a (1 de març de 2027 — Pes: 20%):** Primera entrega de seguiment i execució amb la infraestructura base funcionant (OPNsense, Docker, MariaDB i LDAP operatius).
3. **Lliurament Final Oficial E4b / E5b / E6 (30 d'abril de 2027 — Pes: 40%):** Tot el sistema executat, integració IoT completa, prova de la variació presencial del professor i memòria final.
4. **Defensa Oral Final amb Demostració en Directe (Maig 2027 — E7):** Demostració funcional de tot l'entorn de laboratori virtual davant del tribunal d'avaluació abans de les juntes del 20 de maig.

---

## [E3 · Secció 6] Procediment i Cronograma d'Intervenció a Camp

Aquest apartat recull la guia operativa d'instal·lació física a la granja pilot d'explotació real.

### 6.1. Fases d'Execució a la Granja Tipus (Protocol de 2 Dies / 32 Hores)

D'acord amb el pressupost d'intervenció establert a la Secció 3.4, el desplegament d'una explotació tipus de 2 naus i 2 silos s'executa en **2 jornades laborals consecutives de 8 hores amb un equip de 2 tècnics especialistes (32 hores de treball)**:

<div class="svg-container"><svg viewBox="0 0 775 148" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family: -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif; background:#fff; border:1px solid #d0d7de; border-radius:6px;"><rect x="0" y="0" width="775" height="28" fill="#f6f8fa"/><text x="10" y="18" font-size="10" font-weight="700" fill="#0f2744">Pla d'Intervenció a Camp (Granja Tipus: 2 Dies × 2 Tècnics = 32 h-persona)</text><line x1="340.0" y1="28" x2="340.0" y2="143" stroke="#eaeef2" stroke-width="1"/><line x1="445.0" y1="28" x2="445.0" y2="143" stroke="#eaeef2" stroke-width="1"/><line x1="550.0" y1="28" x2="550.0" y2="143" stroke="#eaeef2" stroke-width="1"/><line x1="655.0" y1="28" x2="655.0" y2="143" stroke="#eaeef2" stroke-width="1"/><line x1="760.0" y1="28" x2="760.0" y2="143" stroke="#eaeef2" stroke-width="1"/><text x="8" y="43" font-size="8.5" font-weight="600" fill="#0f2744">J1 · Matí (4h)</text><text x="88" y="43" font-size="8.5" fill="#24292f">Armari IP66, proteccions elèctriques, fonts i mini-SAI</text><rect x="340.0" y="33" width="103.0" height="13" rx="3" fill="#0969da"/><text x="8" y="65" font-size="8.5" font-weight="600" fill="#0f2744">J1 · Tarda (4h)</text><text x="88" y="65" font-size="8.5" fill="#24292f">Canalitzacions tub rígid i bus RS485 Cat6 FTP (200m)</text><rect x="445.0" y="55" width="103.0" height="13" rx="3" fill="#0969da"/><text x="8" y="87" font-size="8.5" font-weight="600" fill="#0f2744">J2 · Matí (4h)</text><text x="88" y="87" font-size="8.5" fill="#24292f">Sondes T/H, CO2, relés a naus i LoRaWAN a sitges</text><rect x="550.0" y="77" width="103.0" height="13" rx="3" fill="#1a7f37"/><text x="8" y="109" font-size="8.5" font-weight="600" fill="#0f2744">J2 · Tarda (2h)</text><text x="88" y="109" font-size="8.5" fill="#24292f">Gateway Advantech, Router 4G Teltonika i alta_granja.sh</text><rect x="655.0" y="99" width="50.5" height="13" rx="3" fill="#1a7f37"/><text x="8" y="131" font-size="8.5" font-weight="600" fill="#0f2744">J2 · Tarda (2h)</text><text x="88" y="131" font-size="8.5" fill="#24292f">Proves termòstat (>31 °C), tall 4G 30m i acceptació</text><rect x="707.5" y="121" width="50.5" height="13" rx="3" fill="#8250df"/></svg></div>

#### Jornada 1: Infraestructura elèctrica, armari de control i canalitzacions (16 h tècniques)
1. **Instal·lació de l'armari estanc IP66:** Fixació a la paret de la sala tècnica d'accés (mai a l'interior directe del pavelló d'aus per protegir l'electrònica de l'amoníac).
2. **Quadre elèctric i proteccions:** Instal·lació de línia dedicada amb magnetotèrmic de 10A, diferencial superimmunitzat, fonts Mean Well de 24V i mini-SAI Phoenix Contact QUINT-UPS al carril DIN.
3. **Canalitzacions:** Estesa de canonada rígida estanca blindada des de la sala tècnica cap a la Nau 1 i Nau 2 per passos protegits de trànsit de maquinària agrícola.
4. **Tiratge del bus RS485:** Estesa de 200m de cable apantallat FTP Cat6 en topologia daisy-chain amb resistències de terminació de $120\ \Omega$ als dos extrems.

#### Jornada 2: Sensòrica, enllaç ràdio LoRaWAN, Gateway i comissionament (16 h tècniques)
1. **Sensòrica de naus:** Muntatge de les 3 sondes de temperatura/humitat SHT30 a cada nau (a 1,5 metres d'alçada, distribuïdes al principi, mig i final de la nau) i el sensor de $CO_2$ NDIR.
2. **Kits de pesatge per a sitges:** Fixació de les 4 cèl·lules de càrrega a les potes de cadascun dels dos silos exteriors i enllaç ràdio LoRaWAN (868 MHz) amb el gateway Dragino exterior.
3. **Actuadors:** Connexió de les sortides dels mòduls de relés als contactors dels quadres de ventilació i calefacció existents de la granja.
4. **Desplegament del Gateway i comunicacions:** Muntatge del Gateway Advantech UNO-2271G i el router Teltonika RUT955 amb doble SIM 4G.
5. **Configuració automatitzada:** Execució de l'script `alta_granja.sh` que registra la granja a MariaDB, crea l'OU i credencials a OpenLDAP, genera la regla de tallafocs a OPNsense i aixeca el túnel WireGuard dedicat.
6. **Protocol de proves i acceptació:**
   - Prova de termòstat autònom: forçar lectura de temperatura a $32^\circ\text{C}$ i comprovar l'encesa immediata dels ventiladors en menys de 2 segons.
   - Prova de resiliència: tall de connexió 4G durant 30 minuts, comprovant que les lectures s'acumulen al búfer local del gateway i es transmeten sense pèrdues en restablir-se la VPN.
   - Formació de 30 minuts a l'explotador ramader sobre la visualització de dades i signatura de l'acta d'acceptació.

---

## [E3 · Secció 7] Pla de Contingència i Gestió de Riscos

| Risc Identificat | Probabilitat | Impacte | Pla de Mitigació i Resposta |
| :--- | :---: | :---: | :--- |
| **Pèrdua de jornades lectives d'aula (vagues, incidències de centre o malaltia)** | Mitjana | Mitjà | **Bossa d'hores autònomes i portabilitat 100%:** El mòdul compta amb 48 h de treball autònom que absorbeixen qualsevol sessió perduda treballant en remot. Gràcies a **GitHub** i **VirtualBox 7.x**, tot l'entorn de VMs i codi s'executa idènticament des de casa sense dependre de la xarxa del centre. A més, el Gantt inclou sessions de coixí (*buffer*) abans de cada fita oficial. |
| **Avaria de la connexió 4G rural** | Alta | Mitjà | El router Teltonika disposa de **doble SIM** amb failover automàtic d'operadora. El gateway reté les lectures al búfer local durant 72 hores sense pèrdua de dades (store-and-forward). |
| **Tall elèctric a la granja** | Mitjana | Alt | El mini-SAI industrial de 24V manté el gateway, router i sensors operatius durant 2 hores. Els ventiladors de potència funcionen amb el grup electrògen dièsel propi de la granja. |
| **Corrupció de dades per sobretensió a la línia RS485** | Mitjana | Alt | S'han instal·lat **aïlladors galvànics optoacoblats** a l'entrada de l'armari per protegir el microcontrolador i gateway contra llamps i sobretensions de commutació de motors. |
| **Avaria de disc al servidor central** | Baixa | Crític | El servidor compta amb **RAID 10 per maquinari** (tolera la pèrdua de discs). Addicionalment, la màquina dedicada `srv-backup` desa còpies diàries en un segon disc virtual aïllat (RTO < 30 minuts). |
| **Corrosió ambiental dels sensors per amoníac** | Alta | Mitjà | Totes les sondes de naus disposen de carcassa de plàstic tècnic i filtres sinteritzats de protecció, amb protocol de manteniment preventiu periòdic. |

---

## [E3 · Secció 8] Documentació Associada i Repositori Git

El projecte manté un registre documental i de codi unificat al repositori Git:

### 8.1. Plantilles i Documents d'Operació Oficials
- **Actes de Reunió i Seguiment:** Registre d'acords presos setmanalment a classe.
- **Fitxes de Decisió Tècnica (FD01 a FD06):** Seguint la plantilla oficial de la guia (Decisió, Context, Alternatives, Decisió Presa, Verificació i Fonts).
- **Diari de Treball i Checklist:** Fitxers [`diari_treball.md`](diari_treball/diari_treball.md) i [`checklist_projecte_avigest.md`](diari_treball/checklist_projecte_avigest.md) amb registre hora a hora.
- **Manuals d'Implantació i Operació:** [Guia de desplegament de màquines virtuals](Guies_MV/guia_desplegament_maquines_virtuals.md) i procediment de restauració davant de desastres ([PRD](../infra/backups-prd/pla_recuperacio_desastres_prd.md)).

### 8.2. Estructura de Carpetes del Repositori Git

| Carpeta / Ruta al Repositori | Contingut i Propòsit | Responsable de Manteniment |
| :--- | :--- | :---: |
| [`bd/sql/`](../bd/sql/) | Esquema DDL en 3FN, dades de prova inicials, vistes i rols de MariaDB 10.11 LTS. | **Mariam Solano** |
| [`bd/procediments-triggers/`](../bd/procediments-triggers/) | Triggers de termòstat automàtic, alarmes i procediments en MariaDB SQL. | **Mariam Solano** |
| [`bd/model-er/`](../bd/model-er/) | Documentació i diagrames del model de dades relacional (Dia i gràfic). | **Mariam Solano** |
| [`docker/`](../docker/) | `docker-compose.yml`, configuració de Mosquitto i scripts d'arrencada (`initdb/`). | **Joan Garcia / Mariam** |
| [`infra/dmz-tallafocs/`](../infra/dmz-tallafocs/) | Disseny de la DMZ, polítiques de seguretat i scripts de regles d'OPNsense. | **Joan Garcia** |
| [`infra/ldap/`](../infra/ldap/) | Arbre base organitzatiu i fitxers LDIF d'usuaris inicials per a OpenLDAP. | **Joan Garcia** |
| [`infra/backups-prd/`](../infra/backups-prd/) | Scripts d'automatització de còpies (`backup_avigest.sh`) i restauració PRD. | **Joan Garcia** |
| [`iot/sensors/`](../../iot/sensors/) | Simulador IoT en Python (`simulador_iot.py`) i codi C++ ESP32 de referència. | **Mariam Solano** |
| [`scripts/automatitzacio-granges/`](../scripts/automatitzacio-granges/) | Script bash d'alta automàtica de granges (`alta_granja.sh`) per a la variació. | **Mariam Solano** |
| [`docs/E2_disseny_tecnic/`](E2_disseny_tecnic/) | Memòria oficial de Disseny Tècnic del Projecte (Lliurable E2). | **Ambdós** |
| [`docs/E3_pla_intervencio/`](E3_pla_intervencio/E3_pla_intervencio.md) | Memòria oficial del Pla d'Intervenció i Pressupostos (Lliurable E3). | **Ambdós** |
| [`docs/fitxes_decisio/`](fitxes_decisio/) | Fitxes de decisió tècnica justificades FD01 a FD06 amb fonts oficials. | **Ambdós** |
| [`docs/diari_treball/`](diari_treball/) | Diari de treball setmanal d'hores lectives i checklist del projecte. | **Ambdós** |

---

<div style="page-break-before: always;"></div>

# PART III: ANNEXOS FINALS (DIARI DE TREBALL, ÚS D'IA I BIBLIOGRAFIA)

## Annex 1. Resum del Diari de Treball — 1r Trimestre (Sessions S1 a S11)

Registre oficial de les hores lectives presencials a l'aula de l'Institut Mollerussa ([diari_treball.md](diari_treball/diari_treball.md)):

| Sessió | Data | Fita / Treball Principal | Joan | Mariam | Total |
| :---: | :---: | :--- | :---: | :---: | :---: |
| **S1** | 14/09/2026 | Constitució equip, rols i cas de negoci (E0) | 6 h | 6 h | **12 h** |
| **S2** | 21/09/2026 | Estudi de necessitats i mercat avícola (E1) | 6 h | 6 h | **12 h** |
| **S3** | 28/09/2026 | Tancament document E1 i preparació presentació | 6 h | 6 h | **12 h** |
| **S4** | 05/10/2026 | Defenses orals E1 davant del tribunal docent | 6 h | 6 h | **12 h** |
| — | 12/10/2026 | *FESTIU NACIONAL — El Pilar (Sense classe lectiva)* | 0 h | 0 h | **0 h** |
| **S5** | 19/10/2026 | Investigació, proves de concepte i fitxes FD01–FD05 | 6 h | 6 h | **12 h** |
| **S6** | 26/10/2026 | Multi-VM (Ubuntu 24.04 + OPNsense), MariaDB i avanç E3 | 6 h | 6 h | **12 h** |
| **S7** | 02/11/2026 | Validació Docker MariaDB 10.11, DDL, triggers i guia E2-E3 | 6 h | 6 h | **12 h** |
| **S8** | 09/11/2026 | Arbre LDAP DIT, model ER Chen i proves simulador IoT | 6 h | 6 h | **12 h** |
| **S9** | 16/11/2026 | Taula pagaments, protocol PRD/backups i logotip oficial | 6 h | 6 h | **12 h** |
| **S10** | 23/11/2026 | Auditoria E2/E3, maquinari físic in-situ i FD06 VirtualBox | 6 h | 6 h | **12 h** |
| **S11** | 30/11/2026 | Integració final E2/E3, revisió creuada, contingència vagues i PDF | 6 h | 6 h | **12 h** |
| **TOTAL** | *(Tancat 1r T.)* | **11 dilluns lectius d'aula × 6 hores (50% / 50%)** | **66 h** | **66 h** | **132 h** |

---

## Annex 2. Declaració d'Ús d'Intel·ligència Artificial (Norma 4 · E2 i E3)

En compliment estricte de la **Norma 4 de les bases del projecte**, es declara l'ús d'eines d'IA tant per al Disseny Tècnic (**E2**) com per al Pla d'Intervenció (**E3**):

- **Eines utilitzades:** Antigravity / Gemini (per a esborranys de disseny, taules comparatives i càlculs CapEx/OpEx) i Cursor / Grok (per a revisió creuada amb l'enunciat i validació sintàctica de MariaDB, OpenLDAP i regles OPNsense).
- **Finalitat de l'ús:** Eina de suport documental i d'enginyeria per estructurar les fitxes de decisió, polir la redacció, validar fórmules pressupostàries i depurar scripts. No substitueix en cap cas el criteri ni la feina pràctica de l'equip.
- **Mètode de verificació i comprensió:** Ambdós alumnes (Joan Garcia i Mariam Solano) han provat i contrastat cada component sobre entorns de laboratori reals a VirtualBox (`alta_granja.sh`, triggers SQL, rèplica GTID, LDAP i `srv-backup`) i han verificat tots els preus de maquinari amb proveïdors reals, garantint plena capacitat per explicar i defensar qualsevol part del projecte davant del tribunal.

---

## Annex 3. Bibliografia i Fonts Consultades (E2 i E3)

### Documentació Tècnica i Estàndards (E2)
1. **MariaDB Foundation (2024):** *MariaDB 10.11 LTS Documentation* (GTID Replication, InnoDB, Triggers). [https://mariadb.com/kb/en/documentation/](https://mariadb.com/kb/en/documentation/)
2. **OPNsense Documentation (2024):** *OPNsense User Manual* (Firewall Rules, DMZ, WireGuard). [https://docs.opnsense.org/](https://docs.opnsense.org/)
3. **OpenLDAP Foundation (2024):** *OpenLDAP Software 2.6 Administrator's Guide*. [https://www.openldap.org/doc/admin26/](https://www.openldap.org/doc/admin26/)
4. **LoRa Alliance (2023):** *LoRaWAN Regional Parameters RP002-1.0.4* (868 MHz ISM, Duty Cycle). [https://lora-alliance.org/](https://lora-alliance.org/)
5. **Modbus Organization (2022):** *Modbus over Serial Line Specification V1.02*. [https://modbus.org/](https://modbus.org/)
6. **CISA & NIST:** *The 3-2-1 Backup Rule* ([cisa.gov](https://www.cisa.gov/)) i *SP 800-41 Rev. 1: Firewalls* ([csrc.nist.gov](https://csrc.nist.gov/)).

### Fabricants de Maquinari, Proveïdors i Tarifes (E3)
7. **Dell Technologies & Cisco Systems (2024):** *Dell PowerEdge R450, PERC H755, OptiPlex SFF* ([dell.com](https://www.dell.com/es-es/)) i *Cisco Catalyst 1000* ([cisco.com](https://www.cisco.com/)).
8. **Schneider Electric / APC & Phoenix Contact (2024):** *Smart-UPS SRT2200RMXLI* ([apc.com](https://www.apc.com/es/es/)) i *QUINT-UPS 24V* ([phoenixcontact.com](https://www.phoenixcontact.com/)).
9. **Advantech, Teltonika, Dragino & RS Components (2024):** *UNO-2271G* ([advantech.com](https://www.advantech.com/en-eu)), *RUT955* ([teltonika-networks.com](https://teltonika-networks.com/)), *LPS8N* ([dragino.com](https://www.dragino.com/)) i sensòrica industrial ([es.rs-online.com](https://es.rs-online.com/)).
10. **Oracle Corporation & Convenis TIC Catalunya (2024):** *VirtualBox 7.x GPLv2* ([virtualbox.org](https://www.virtualbox.org/)) i tarifes oficials de conveni tècnic (35 €/h).

---

<p align="center">
  <b>Fi del Dossier de Lliurament Oficial AviGest S.L. (E2 + E3) · Curs 2026–2027 · Institut Mollerussa</b>
</p>
