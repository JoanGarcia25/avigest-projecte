# FD07 — Topologia de Xarxa i Segmentació (Seu i Granges)

| Camp | Contingut |
| :--- | :--- |
| **Decisió** | Topologia de xarxa de la seu central i connexió amb les granges remotes. |
| **Context i criteris** | Cal aïllar els serveis exposats (DMZ) dels serveis interns (LAN) i garantir que les granges enviïn telemetria de forma xifrada sense exposar la BD central. Criteris: seguretat (mínim privilegi), simplicitat operativa i compatibilitat amb laboratori VirtualBox. |
| **Alternativa A** | Xarxa plana única a la seu amb redirecció de ports directe cap als contenidors. **Pros:** configuració mínima. **Contres:** si es compromet el portal web, l'atacant té accés directe a MariaDB i OpenLDAP. |
| **Alternativa B** | Tallafocs perimetral de 3 zones (WAN, DMZ `10.0.10.0/24`, LAN `10.0.20.0/24`) + túnel VPN WireGuard (`10.0.100.0/24`) per a les granges. **Pros:** aïllament estricte DMZ→LAN, xifrat extrem a extrem amb WireGuard, regles granulars. **Contres:** requereix gestionar interfícies i regles a OPNsense. |
| **Decisió presa** | **Alternativa B** (3 zones + WireGuard). Garanteix que la DMZ només accedeix als ports 3306 i 389/636 de `srv-serveis` i les granges només al port MQTT 1883. |
| **Verificació** | Regles implementades a [firewall_regles.sh](file:///c:/avigest-projecte/infra/dmz-tallafocs/firewall_regles.sh) i diagrama a [esquema_xarxa_vms.png](file:///c:/avigest-projecte/docs/diagrames/esquema_xarxa_vms.png). |
| **Fonts** | Documentació oficial OPNsense (https://docs.opnsense.org/) i WireGuard (https://www.wireguard.com/). |
