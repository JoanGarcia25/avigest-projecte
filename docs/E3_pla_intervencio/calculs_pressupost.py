#!/usr/bin/env python3
"""
AviGest S.L. — Càlculs del Pressupost, ROI i Pla de Negoci (E3)
Tots els preus marcats com a estimats requereixen verificació humana [VERIFICAR-HUMÀ].
"""

capex_seu = {
    "Dell PowerEdge R450 (16c/32t, 32GB, RAID10)": 4200.00,
    "SAI APC Smart-UPS 1500VA (SMT1500IC, ref. ~£742)": 850.00,
    "Switch gestionable + Firewall": 650.00,
    "Rack i cablejat CPD": 420.00,
    "Posada en marxa CPD (40h x 30€/h)": 1200.00,
}

capex_granja_pilot = {
    "Gateway industrial Advantech UNO-2271G": 580.00,
    "Router 4G/LTE Teltonika RUT240 + antena": 180.00,
    "Mini-SAI carril DIN + caixa estanca IP66": 240.00,
    "Gateway LoRaWAN interior/exterior": 220.00,
    "ESP32 + mòduls RS485/relés (2 naus)": 120.00,
    "Sensors T/HR/CO2/NH3/aigua/pinso/silos/tall": 1460.00,
    "Estació meteo exterior + alarma sonora/llum": 210.00,
    "Mà d'obra camp + desplaçament (32h + dietes)": 1200.00,
}

rd_intern = 198 * 2 * 25.00  # 396 hores equip * 25 €/h (cost intern R+D no facturat)
opex_anual_seu = 1229.00
iva = 0.21
contingencia = 0.10

tot_seu = sum(capex_seu.values())
tot_granja = sum(capex_granja_pilot.values())
subtotal = tot_seu + tot_granja
total_amb_contingencia = subtotal * (1 + contingencia)
total_amb_iva = total_amb_contingencia * (1 + iva)

# ROI per a 1 granja (inversió granja ~ 4.210 €)
estalvi_anual_net = 4500.00 + 1200.00 - 600.00  # 5.100 €/any -> 425 €/mes
roi_mesos = tot_granja / (estalvi_anual_net / 12)

print(f"CapEx Seu: {tot_seu:.2f} €")
print(f"CapEx Granja Pilot (amb nous sensors): {tot_granja:.2f} €")
print(f"Cost intern R+D AviGest (no facturat al client): {rd_intern:.2f} €")
print(f"Subtotal Projecte Pilot: {subtotal:.2f} €")
print(f"Total + 10% contingència: {total_amb_contingencia:.2f} €")
print(f"Total + 21% IVA: {total_amb_iva:.2f} €")
print(f"OpEx Anual Seu: {opex_anual_seu:.2f} €")
print(f"ROI Granja Pilot: {roi_mesos:.1f} mesos (estalvi net {estalvi_anual_net:.2f} €/any)")
