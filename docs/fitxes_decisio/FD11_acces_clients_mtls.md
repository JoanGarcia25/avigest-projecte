# FD11 — Control d'Accés dels Clients al Portal Web (IPs, CGNAT i mTLS)

| Camp | Contingut |
| :--- | :--- |
| **Decisió** | Mètode de restricció d'accés dels ordinadors dels clients al portal web a la DMZ (Requeriment 4.4). |
| **Context i criteris** | L'enunciat exigeix que només els ordinadors de les empreses contractants puguin connectar-se al portal. Molts ramaders utilitzen connexions 4G/5G amb IP dinàmica o CGNAT. |
| **Alternativa A** | Llista blanca d'IPs públiques al tallafocs OPNsense. **Pros:** bloqueig a nivell de xarxa abans d'arribar a Nginx. **Contres:** inoperant si el client té IP dinàmica o CGNAT. |
| **Alternativa B** | Llista blanca d'IPs per a seus amb IP fixa + **mTLS (certificat de client X.509)** al reverse proxy Nginx (o VPN de client) per a connexions mòbils/CGNAT. **Pros:** compleix el requisit amb IP fixa i resol el cas CGNAT sense obrir el portal a tothom. **Contres:** gestió de certificats de client. |
| **Decisió presa** | **Alternativa B** (llista blanca d'IPs + mTLS al reverse proxy Nginx). |
| **Verificació** | Regles base a [firewall_regles.sh](file:///c:/avigest-projecte/infra/dmz-tallafocs/firewall_regles.sh). |
| **Fonts** | Nginx SSL Client Certificate Authentication (`ssl_verify_client`). |
