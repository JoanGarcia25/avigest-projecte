# FD09 — Gateway de Granja (Edge Computing)

| Camp | Contingut |
| :--- | :--- |
| **Decisió** | Maquinari del gateway local de cada granja (`granjaX-srv`). |
| **Context i criteris** | Ha d'operar en entorn rural amb pols, humitat i talls elèctrics, executar Mosquitto, ChirpStack, buffer *store-and-forward* i client WireGuard. |
| **Alternativa A** | Raspberry Pi 4 en caixa plàstica. **Pros:** baix cost (~80 €). **Contres:** targeta SD poc fiable, rang tèrmic limitat, sense protecció industrial IP66 ni alimentació DIN. |
| **Alternativa B** | PC industrial fanless (**Advantech UNO-2271G V2 `UNO-2271G-N221BE`**: Intel Celeron N6210 1,2 GHz doble nucli, 4 GB RAM, 32 GB eMMC, grau **IP30** muntat dins d'armari estanc IP66) amb mini-SAI carril DIN. **Pros:** robustesa, refrigeració passiva, muntatge DIN. **Contres:** cost superior (~450–600 €). |
| **Decisió presa** | **Alternativa B** (PC industrial fanless dins armari IP66). |
| **Verificació** | Fitxa tècnica oficial Advantech UNO-2271G V2 (consultada 03/12/2026). |
| **Fonts** | Fitxa tècnica Advantech UNO-2271G V2 (`UNO-2271G-V2_DS`). |
