# GridSense — Digital Transformer Twin
### Hackathon Project Document

---

## 1. Problem Statement

Electric utilities and industries operate thousands of distribution transformers, many of which are aging assets. Most sites either have:

- **No monitoring at all** — failures are found only after they happen (unplanned outages, fires, costly replacements), or
- **Legacy SCADA systems** — which collect raw data but don't turn it into predictions, health scores, or maintenance actions.

Advanced Digital Twin platforms exist, but they are built for large utilities with big budgets. Smaller power companies, industrial plants, campuses, and renewable energy sites are underserved.

**Goal:** Build an affordable digital twin system that takes live transformer data (current, voltage, temperature, vibration), computes a real-time health score, predicts problems before they happen, and shows everything on a simple web dashboard.

---

## 2. Market Need — Is This a Real Problem?

Yes, and it's growing:

- The global transformer monitoring market was valued at roughly **USD 2.4 billion in 2023**, projected to reach **USD 3.7 billion by 2028** (~9.1% CAGR), driven by demand for proactive maintenance and downtime reduction.
- The broader electrical digital twin market is projected to reach **USD 3.57 billion by 2032**, with North America holding the largest share.
- Growth drivers: aging grid infrastructure, rising renewable energy integration, government push for grid modernization, and increasing IoT/AI adoption in industrial monitoring.

### Who's already doing this (competitive landscape)

| Company | What they offer | Why it doesn't reach smaller players |
|---|---|---|
| **Siemens** | Electrical Digital Twin solution on the Xcelerator platform — vendor-neutral T&D analysis, GIS/ADMS integration, real-time simulation | Enterprise pricing, built for large utilities |
| **GE Vernova** | GridBeats: EnergyAPM — physics-based digital models for asset performance management | Same — enterprise-scale deployments |
| **Schneider Electric** | EcoStruxure Machine Expert Twin — machine lifecycle twin with VR/AR interfaces | Broader industrial focus, high cost of entry |
| **ABB, Hitachi Energy** | Digital instrument transformers, grid modernization products | Hardware-centric, not accessible SaaS |
| **AVEVA** | Industrial software + digital twin alliances (e.g., with Schneider Electric, DORIS Group) | Targets large industrial/oil & gas players |

**The gap:** none of these are affordable or simple enough for small utilities, campuses, factories, or solar/wind farms that just want to know "is my transformer healthy right now, and when should I service it." That's the space this project targets.

---

## 3. Why This Project (Not Just Another IoT Demo)

- It's not just sensors + a dashboard — it models transformer health using real engineering standards (**IEC 60076-7** loading guide, **IEEE C57.91** hotspot/aging model), so the predictions have a legitimate technical basis, not guesswork.
- It's structured as a platform (multi-transformer, multi-tenant) rather than a single-device demo — this is what makes it a believable SaaS pitch, not just a science-fair project.
- The team already has working experience with this exact stack (ESP32 + Node.js + MongoDB), so execution risk during the hackathon is low.

---

## 4. Technical Architecture

### 4.1 High-level flow

```
 [Data Source Layer]
   ESP32 + Sensors  (real hardware)
        OR
   Python Simulator (synthetic data)
          │
          ▼
   HTTP / WebSocket / MQTT
          │
          ▼
   Node.js Backend (Express)
   ├── Ingests sensor data
   ├── Runs health score engine
   ├── Stores time-series data
   └── Triggers alerts
          │
          ▼
   MongoDB (data store)
          │
          ▼
   React Dashboard
   ├── Live sensor graphs
   ├── Health score gauge
   ├── Alert panel
   └── Asset list (multi-transformer view)
```

### 4.2 Components

| Layer | Tool | Notes |
|---|---|---|
| Data source | ESP32 + ACS712 (current), ZMPT101B (voltage), DS18B20 (temp), MPU6050 (vibration) | Real hardware option |
| Data source (alt) | Python script | Generates realistic normal + fault-scenario data — recommended primary path for the hackathon |
| Transport | HTTP POST or WebSocket | Simple and reliable; MQTT optional if team is comfortable |
| Backend | Node.js + Express | Reuse GridSense backend logic |
| Database | MongoDB | Already familiar to the team; sufficient for hackathon data volume |
| Health engine | Custom scoring logic based on IEC 60076-7 / IEEE C57.91 | Rule-based/physics-based — honest and explainable, no fake ML claims |
| Frontend | React + Chart.js/Recharts | Live graphs, health gauge, alerts — skip 3D visualization, it eats time for little demo value |
| Alerts | Threshold-based | Overheat, overload, abnormal vibration, voltage imbalance |

### 4.3 Three build tiers (choose based on time remaining)

1. **Tier 1 — Fully simulated (safest, recommended core):** Python simulator generates all sensor data, including an on-demand "fault mode" you can trigger live during the demo to show the health score dropping in real time.
2. **Tier 2 — Simulated + one real sensor:** Add a single real sensor (e.g., DS18B20 for temperature) feeding live data alongside simulated values, for a "this isn't just fake data" wow-moment without full hardware risk.
3. **Tier 3 — Full ESP32 hardware setup:** All four sensors wired and live. Highest impact if it works flawlessly, but highest risk of live-demo failure. Only attempt if Tier 1 is solid with time to spare.

**Recommendation:** Build Tier 1 first and get it fully working end-to-end. Add Tier 2 only if time allows. Treat Tier 3 as a stretch goal, not the plan.

---

## 5. Hackathon MVP Scope

**In scope:**
- Live/simulated sensor data → backend → database → dashboard
- Real-time health score (rule-based, using established transformer aging models)
- Threshold-based alerts (overheat, overload, vibration anomaly, voltage imbalance)
- Multi-transformer asset list (even if only 1-2 are "active" in the demo — shows SaaS/fleet thinking)
- Clean, simple dashboard — graphs + health score + alerts

**Out of scope (mention only in the pitch, don't build):**
- Real SCADA/OPC UA/Modbus integration
- Trained ML models for Remaining Useful Life (RUL) — use the physics-based score instead, describe ML as a roadmap item
- 3D visualization (Three.js)
- Multi-cloud deployment, OAuth/enterprise auth, role-based access

---

## 6. Business Angle (Pitch Only)

### Target customers
Electricity distribution companies, industrial plants, smart campuses, renewable energy farms, manufacturing facilities, commercial buildings, data centers.

### Suggested SaaS tiers
- **Basic** — monitor up to 10 transformers, live dashboard, threshold alerts
- **Professional** — adds analytics, trend reports, predictive maintenance recommendations
- **Enterprise** — SCADA integration, fleet management, role-based access, custom reporting

### Positioning
"Enterprise-grade transformer intelligence, at a price and simplicity level small utilities and industries can actually afford."

---

## 7. Suggested Team Split (3-4 people)

| Role | Responsibility |
|---|---|
| Backend/Data | Node.js API, MongoDB schema, health score logic |
| Frontend | React dashboard, graphs, alert UI |
| Simulation/Hardware | Python simulator + optional ESP32/sensor wiring |
| Pitch/Design (or shared) | Slide deck, business case, demo script, UI polish |

---

## 8. Demo Script (for pitch day)

1. Show the dashboard in normal operating state — all green, health score high.
2. Trigger a fault scenario live (via simulator) — temperature/current spikes.
3. Dashboard updates in real time — health score drops, alert fires.
4. Explain: "This is the same API our real ESP32 firmware would call — the architecture doesn't change when we plug in real hardware."
5. Close with the market/business case — why this matters beyond the hackathon.

---

*Prepared for team review — GridSense Digital Transformer Twin project.*
