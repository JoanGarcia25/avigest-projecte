# Arquitectura del Flux de Dades IoT: Del Sensor a la Base de Dades Central

**Mòdul:** ASIX - Projecte (Requeriment 4.8)  
**Responsable:** Mariam (Base de Dades, IoT i Automatització)  
**Entorn:** Topologia de 7 Màquines Virtuals interconnectades  

---

## 1. Visió General del Flux d'Ingesta de Dades

El sistema d'AviGest garanteix la recollida contínua de les lectures ambientals de les naus i dipòsits de gra des de les explotacions remotes fins a la seu central, seguint el recorregut estricte definit en la nova arquitectura de màquines virtuals:

```mermaid
flowchart TD
    subgraph Granja["Granja 1 (10.1.1.0/24)"]
        direction LR
        Sim["granja1-sim<br/>• ESP32 simulats (RS485 Modbus)<br/>• Silos LoRaWAN (ChirpStack)"]
        -->|Trames Modbus / LoRa|
        Srv["granja1-srv (Edge)<br/>• MQTT local<br/>• Regles locals (Ventilador >31ºC)<br/>• Buffer Store-and-Forward<br/>• Client VPN (10.0.100.10)"]
    end

    subgraph Perimetre["fw-seu (OPNsense)"]
        VPN_In["Punt d'Entrada VPN (10.0.100.1)<br/>Regles 4.4: Només permet pas<br/>al port MQTT 1883 de la LAN"]
    end

    subgraph Nucli["LAN seu (10.0.20.0/24)"]
        MQTT_Central["srv-serveis (10.0.20.10)<br/>Broker MQTT Mosquitto"]
        -->|avigest_mqtt_ingest|
        MDB["MariaDB 10.11 LTS (avigest_db)<br/>+ Standby GTID :3307"]
        MDB -->|Trigger MariaDB| Triggers["trg_control_llindars_sensor<br/>• Actualitza actuador a ON<br/>• Insereix registre_actuacions<br/>• Insereix alarmes_incidencies"]
    end

    Srv ==>|Túnel xifrat VPN| VPN_In
    VPN_In ==>|NOMÉS MQTT:1883| MQTT_Central
```

---

## 2. Recorregut Detallat Pas a Pas d'una Lectura

### Pas 1: `granja1-sim` (Simulació de camp)
* Simula els microcontroladors ESP32 llegint sensors ambientals per bus sèrie **RS485 (Modbus RTU)** i les cèl·lules de pesatge dels silos exteriors per xarxa **LoRaWAN (ChirpStack)**.
* Publica les lectures en format JSON cap al servei local de `granja1-srv`.

### Pas 2: `granja1-srv` (Edge Computing i Buffer Local)
* Rep la lectura al broker MQTT local de la granja.
* **Execució de regles locals (Seguretat de suport a la vida / Life-Safety):**
  - Si la temperatura mesurada supera el llindar crític (> 31 ºC), activa immediatament el ventilador localment sense dependre d'Internet ni de la seu central.
* **Store-and-Forward:** Desa la lectura al búfer d'històrics local per si hi ha talls de xarxa rurals.
* Transmet el missatge telemètric pel túnel xifrat VPN cap a la seu central.

### Pas 3: `fw-seu` (Tallafocs OPNsense)
* És l'únic punt d'entrada des de la VPN (`10.0.100.0/24`).
* Aplica les regles de tallafocs documentades (4.4):
  - **Filtre estricte:** Només deixa passar el tràfic de granja cap a `srv-serveis:1883` (MQTT). El xifratge és el de WireGuard.
  - Qualsevol intent d'accedir directament a MariaDB (3306) o LDAP (389) és descartat immediatament (`DROP`).

### Pas 4: `srv-serveis` (Broker MQTT, MariaDB 10.11 LTS i Rèplica GTID)
* El broker **Eclipse Mosquitto** rep la lectura.
* El contenidor **`avigest_mqtt_ingest`** (`iot/ingestio/mqtt_a_mariadb.py`) s'hi subscriu i desa el valor a `lectures_sensors` amb el rol `avigest_iot`.
* Es dispara el trigger MariaDB **`trg_control_llindars_sensor`**, auditant actuacions i generant alarmes si és procedent.
* La instància secundària de rèplica manté el registre duplicat per a alta disponibilitat d'aplicació.

### Pas 5: `srv-backup` (Còpies de seguretat)
* Cada nit a les 02:00 AM, `srv-backup` extreu els buidatges transaccionals i els desa al segon disc virtual extern.

### Pas 6: `dmz-web` (Accés client)
* El client (`pc-client`) consulta el portal web passant pel tallafocs i el proxy invers Nginx de la DMZ (`10.0.10.10`).

---

## Especificació Unificada IoT (Bloc 3)

### 1. Rol de l'ESP32 i Bus RS485 intra-nau
- **Rol de l'ESP32:** Actua com a **gateway de nau** (1 per nau): llegeix els sensors i comanda els actuadors de la nau mitjançant **bus RS485 (Modbus RTU, 9600 bps, màx. 1.200 m, resistències de terminació de 120 Ω als extrems)** i publica les lectures al broker Mosquitto del gateway de granja (`granjaX-srv`) via **Ethernet/WiFi (MQTT)**.
- **Adreçament Modbus:** Mestre (ESP32), Esclaus 1..N (sondes T/HR, CO₂, NH₃, comptadors aigua/pinso, mòdul de relés per a ventiladors/calefactors/alarma).

### 2. Justificació numèrica de LoRaWAN per als silos
- **Distància:** Els silos exteriors se situen entre 30 m i 300 m de les naus; tirar cable RS485 soterrat implica obra civil (> 300–600 € per rasa).
- **Consum i autonomia:** Un node LoRaWAN (classe A) enviant cada 15 minuts consumeix ~10–15 µA en repòs, permetent > 2 anys d'autonomia amb bateria.
- **Duty cycle (EU868):** Límit legal de l'1% (36 s/hora). Amb 4 missatges/hora de ~20 bytes (SF7, ~50 ms/paquet), l'ocupació és del 0,005%.

### 3. Sensors i actuadors addicionals (RD 692/2010)
- **Amoníac (NH₃):** Límit legal màxim **20 ppm** (RD 692/2010).
- **CO₂:** Límit legal màxim **3.000 ppm** (RD 692/2010).
- **Estació exterior** (temperatura/humitat ambient) i **detector de tall elèctric** (contacte sec al quadre principal).
- **Actuadors físics:** Ventiladors, calefactors, dosificadors i alarma sonora/llum.

### 4. Dimensionament del Gateway de Granja (`granjaX-srv`, 4 GB RAM)
- Mosquitto (~30 MB) + ChirpStack (~250 MB) + Buffer *store-and-forward* SQLite/Python (~80 MB) + WireGuard (~20 MB) + SO Ubuntu Server (~400 MB) = **~780 MB en ús**, deixant > 3 GB lliures.
- `[VERIFICAR-HUMÀ: confirmar CPU i grau IP exactes a la fitxa tècnica oficial d'Advantech UNO-2271G]`

### 5. Sincronització de llindars i temps de reacció (`< 2 s`)
- Quan s'actualitzen `regles_llindar` a la seu, el servei central publica un missatge **MQTT retingut (QoS 1)** al tòpic `avigest/<id_granja>/config/llindars`. Si la granja està desconnectada, opera de manera autònoma amb la darrera còpia local desada al gateway.
- El temps de reacció **`< 2 s`** correspon al temps des que el gateway rep la lectura MQTT fins que envia l'ordre d'actuació (el mostreig de temperatura és cada **30 s**, adequat donada la inèrcia tèrmica d'una nau avícola).
