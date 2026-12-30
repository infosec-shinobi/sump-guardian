# Sump Guardian — System Architecture
**Version 0.1 | Proposed | 2026-12-29**

## 1. Purpose and design constraints

Provide local, supplementary observability for sump systems, without becoming part of their control or safety path. Reference topology: multiple independent pits, each with an OEM primary AC pump and optional battery-backed pump. Actual model numbers, float settings and battery/controller configuration are installation-specific discovery items. The system distinguishes an observed motor run from an observed successful water-removal cycle and from current readiness. It cannot guarantee future performance.

**Hard prohibitions:** no water injection, automatic wet test, forced motor exercise, dry run, float override, pump power switching, battery disconnect or deliberate loss of protection. Do not induce a real flooding condition to validate alarms. Use synthetic data or isolated bench fixtures for failure scenarios. Existing equipment maintenance follows manufacturer instructions outside the project.

## 2. Context and trust boundaries

```mermaid
flowchart LR
  subgraph P1["Pit 1 — existing equipment"]
    A1["Primary AC pump + OEM float"]
    B1["Backup DC pump + OEM controller"]
    H1["Independent high-water alarm"]
  end
  subgraph P2["Pit 2 — existing equipment"]
    A2["Primary AC pump + OEM float"]
    B2["Backup DC pump + OEM controller"]
    H2["Independent high-water alarm"]
  end
  P1 -. "read-only observations" .-> N1["SG Node 01"]
  P2 -. "read-only observations" .-> N2["SG Node 02"]
  N1 --> M["Local metrics / events"]
  N2 --> M
  M --> S["Prometheus + cycle records"]
  S --> G["Grafana"]
  S --> R["Alerting"]
  H1 --> L["Local audible warning"]
  H2 --> L
```

Existing pump power, floats, charger, backup battery and discharge system are untouched. An independent high-water alarm remains electrically and logically separate. Sensors must not obstruct a float, impeller intake, service access, cover seal, or drainage. If the pit has a sealed/radon-rated cover, preserve the engineered seal; obtain professional advice before modifying it.

Nodes run on isolated, approved low-voltage power supplies, ideally UPS-backed. Pump supply and GFCI protection remain as prescribed by manufacturer and code. An optional Ethernet connection can reduce Wi-Fi dependence where practical; Wi-Fi is the initial option if reliable. Home LAN/uplink and alerting can still fail independently.

## 3. Hardware architecture

| Signal | Candidate implementation | Constraint / decision gate |
|---|---|---|
| Primary motor activity | Listed non-switching power monitor or electrician-installed split-core current sensor, suitable for motor inrush | CT senses a single conductor, not a complete multi-conductor cord; never cut/strip the pump cord. If no safe approved method, use a non-contact vibration experiment or mark unavailable. |
| DC backup motor activity | OEM dry-contact/status output, if documented; otherwise suitable isolated Hall-effect current sensing | Sense motor-specific activity, not combined charging current. No opening of controller or cutting cables. |
| Continuous water depth | Condensation-tolerant non-contact distance sensor vs suitably rated shallow-range pressure transducer | Choose after geometry and range discovery; verify blind zone, turbulence, obstructions, condensation, sensor drift and failure behavior. Mount securely without impeding controls. |
| High-water alarm | Independent listed battery/backup-rated local alarm | Place per OEM/installer guidance; optional isolated status output, not shared with alarm circuit unless manufacturer supports it. |
| Battery/charger | OEM status output preferred; isolated, protected battery monitor if compatible | Voltage is not capacity or proof of backup runtime. Confirm chemistry, charging stages and isolation. |
| AC availability | Listed AC presence sensor or OEM power-loss status | Never attach mains voltage to the ESP32. UPS supply present does not establish normal pump circuit power. |
| Ambient condition | Low-voltage temperature/humidity sensor | Supplemental, not a direct water removal indicator. |
| Floor leak | Independent leak detector near vulnerable area | Supplemental coverage for leaks not entering the pit. |

One node per pit is favored for simplicity and fault isolation. Each collects signals. A listed alarm may be retained if already present and verified. Avoid DIY mains interfaces, exposed conductors and modifications that void approvals or warranties. Exact hardware and wiring are explicitly not approved at v0.1.

## 4. Software architecture

**Node firmware:** ESP32 + ESPHome for the pilot, configured as read-only sensor entities. ESPHome exposes a local Prometheus endpoint through its web server; custom logic may be required for counters and cycle evidence. No switch/relay entities, start/stop/override endpoints or public ingress. Disable unnecessary services. Pin supported versions after prototype; store configuration in Git without secrets.

**Edge acquisition:** Detect motor state using debounced, calibrated sensor input, independent of Prometheus scraping. Start with state updates and water-depth readings around 1 Hz, then characterize actual pump runtimes and choose sampling so a short cycle cannot disappear between samples. A current sensing device may compute RMS at higher frequency internally. Use monotonic elapsed time and UTC timestamps, boot IDs, quality flags and sequence numbers. Track current state and cycle counters at the edge; prefer native event capture with reconciliation for completed cycles.

**Evidence engine:** Prototype deterministic rules either in node firmware or a small central service. Preferred split: edge detects and records transitions plus peak/low level, running current summaries and validity; central service interprets records, stores/presents evidence and computes baseline comparisons. Start with small durable local journal (SQLite on the host); add a bounded edge queue only if needed to bridge network loss. Reduce flash wear; document persistence limits and gaps. No missing data becomes a successful event.

**Monitoring:** Existing Prometheus scrapes node and optional service metrics; candidate scrape interval 5–15 s after load testing. Cycle counters and timestamps must preserve short events even when gauges miss them. Grafana overview plus per-pit trends; choose one alert router (existing Alertmanager or Grafana alerting) to avoid duplicate notifications. A home Internet outage can prevent remote notifications: keep independent local alarms and consider an external dead-man heartbeat later, opt in only.

**Deployment:** Local container hosting, versioned Docker Compose for optional collector, no new dependency on Home Assistant. Backup config, dashboard JSON, rules and event journal. Test restore. No application needs administrative control over the pump, its electrical circuit or OEM controller.

## 5. Natural-cycle evidence

A candidate cycle begins when its pump transitions from inactive to active and ends after confirmed inactive state. Record level at activation, minimum/settled level and timing, current summary, duration and completeness. When both pumps operate, attribute water removal to the **combined pit**, not independently to either pump; record motor activity separately. Strong inflow can offset pumping, so lack of falling level is an anomaly, not conclusive evidence of motor failure. A fall in water level alone is not proof of pumping.

| Result | Criteria |
|---|---|
| VERIFIED | One pump active, valid start/end and sufficient water-depth observations, observed fall above calibrated noise, normal shutdown, no overlapping pump or data gaps, and observed response consistent with calibrated operation. |
| MOTOR_OBSERVED | Reliable motor-state evidence but inadequate hydraulic evidence; e.g. dry/low level, missing level data, overlap with other pump, or insufficient observed fall with uncertain inflow. |
| ANOMALOUS | Valid evidence contradicts expected behavior (e.g. running at sustained high/rising water, excessive runtime, abnormal current or rapid cycling). Preserve reason and confidence. |
| INCONCLUSIVE | Missing/invalid signal, reboot, lost capture or uncalibrated rule prevents evaluation. |
| NOT_OBSERVED | No qualifying event has ever been recorded. Absence of a cycle during dry weather is not a failure. |

Maintain separate timestamps for last observed motor run and last verified hydraulic cycle. Display state separately from evidence age; a healthy historical run never overrides a current high-water alarm. A backup pump that has not run naturally remains unverified. No timer automatically starts a pump. Evidence ages according to operator-configured review periods (e.g. initial 30/90 days for primary/backup review, not health thresholds); never present these as failures or manufacturer recommendations. Suppress repeated stale notices with explicit acknowledgment, not critical warnings.

## 6. Data contract (proposed)

All level values in meters above a calibrated pit datum; convert to inches in UI. Current in amps, voltage in volts, duration in seconds; use bounded labels (pit, pump, result); no event IDs or free-form reason text as metric labels. Exact metric export can be mapped out of ESPHome metadata.

| Metric | Type / semantic |
|---|---|
| sg_pump_running{pit,pump} | Gauge 0/1 only for valid fresh signal |
| sg_pump_current_amperes{pit,pump} | Gauge, omit/flag if unknown |
| sg_water_level_meters{pit} | Gauge, calibrated and fresh |
| sg_sensor_valid{pit,sensor} | Gauge, 0 invalid / 1 valid; freshness separate |
| sg_sensor_last_sample_timestamp_seconds{pit,sensor} | Gauge, last valid observation |
| sg_high_water_active{pit} | Gauge, optional independent alarm status interface |
| sg_battery_voltage_volts{pit} | Gauge, context requires chemistry/charger state |
| sg_ac_available{pit} | Gauge, only if independently measured |
| sg_pump_cycles_total{pit,pump,result} | Counter, account for resets and missed events |
| sg_pump_last_run_timestamp_seconds{pit,pump} | Gauge, omit if never observed |
| sg_pump_last_verified_timestamp_seconds{pit,pump} | Gauge, omit if none |
| sg_pump_last_cycle_duration_seconds{pit,pump} | Gauge |
| sg_node_boot_info{pit} / sg_node_uptime_seconds{pit} | Proposed boot/change tracking; avoid ever-growing boot ID labels |
| sg_event_capture_gap_total{pit} | Counter |
| up{job,instance} | Prometheus target reachability, not proof of sensor health |

Cycle record: event ID (journal only), node/pit/pump ID, schema version, UTC start/end, monotonic duration, level before/after, quality flags, current summaries, overlap flag, result, reason and rule version. Store baseline/calibration version in record so classification is auditable. Record corrections as new evaluation metadata, not fabricated history.

## 7. Alerts and prioritization

| Severity | Condition | Behavior |
|---|---|---|
| Critical | Independent high-water alarm active; or reliable water level persistently above calibrated high threshold | Immediate local alarm independent of software, remote alert when available; never suppress due to maintenance or stale evidence. |
| High | Elevated water without expected primary activity; high water with pump active; unexpected backup activity; pump supply loss | Notify quickly, distinguish simultaneous inflow/high water from diagnosed failure. |
| Warning | Sustained excess runtime, short cycles, refill pattern, current drift, charger/battery status anomaly | Require valid signals, debounce/hysteresis, baseline by individual pump. |
| Monitoring degraded | Missing/invalid sensor, stale node, event gaps, collector/data outage | Show Unknown/degraded distinctly; alert on sustained loss; never show green by default. |
| Advisory | Verification overdue or backup never observed | Review reminder, no automatic pump exercise. |

Thresholds are derived from actual float heights, manufacturer specifications, sampling and several representative natural cycles. No generic amp/voltage/runtime limits are approved yet. Temperature and battery voltage alone are not a battery health verdict.

## 8. Security and failure modes

- IoT VLAN or otherwise isolated segment; permit monitoring host to read only intended node ports; restrict management to admin network. No inbound Internet forwarding, public Caddy routes or cloud requirements.
- Treat local HTTP metrics as sensitive and potentially unauthenticated: network isolation and access control are mandatory. Use authenticated/validated management and OTA where supported; keep secrets outside Git.
- Secure dashboards, use least-privilege service accounts, encrypted backups where appropriate and patch firmware/dependencies deliberately. No control APIs.
- Loss of node, sensor, Wi-Fi, Prometheus, event store, DNS, Internet or UPS: pumps and OEM controllers continue as originally installed. Dashboard/alerts declare uncertain coverage; independent alarm stays separate.
- Sensor failure, obstruction, drift or implausible value: mark invalid; never substitute zero or classify a verified cycle. Physical sensor placement is part of safety review.
- Alarm power and battery state require periodic owner checks. A UPS cannot guarantee unlimited monitoring availability.

## 9. Validation strategy

Synthetic time-series fixtures and a bench sensor/test harness that is isolated from installed pump equipment: normal cycle, simultaneous pumps, no water decrease, rising water, short cycling, sensor stuck/unavailable, stale records, restarts, clock discontinuity, overlapping events and network gaps. Validate alerts and restoration against fixtures only. Observe real cycles during normal weather; compare motor indication and depth against safe external observations; do not induce cycles. Backup acceptance may remain pending indefinitely until a natural event; record accurately. Check independent alarm using manufacturer-approved non-flooding test procedure if available.

Pilot exit: no interference with existing controls; valid sensors and calibrated thresholds; verified fault simulations; alert deliveries tested; monitoring loss visible; reliable natural primary cycle captured; backup monitoring installed where supported (with real-world verification pending as necessary). A representative storm/season review follows pilot. No certification or insurance guarantee is implied.

## 10. References and unresolved decisions

Technical references consulted on 2026-12-29:
- ESPHome Prometheus component: https://esphome.io/components/prometheus/
- ESPHome ultrasonic component (select a suitable sensor, not an exposed generic module): https://esphome.io/components/sensor/ultrasonic/
- Basement Defender homeowner guide, useful comparison for motor exercise (not part of Sump Guardian): https://basementdefender.com/wp-content/uploads/2022/11/basement-defender-2.0-homeowner-guide.pdf
- Zoeller example manufacturer documentation emphasizing adequate submergence and avoiding dry operation: https://zoellerpumps.com/wp-content/uploads/sites/3/2024/12/fm2458.pdf (not a substitute for installation-specific pump manuals).

Open: equipment models, safe sensor interface selection, pit geometry/cover, battery chemistry, alert delivery channel, firmware event implementation, logging retention, thresholds, network segmentation and whether an existing local alarm can be reused. Resolve before physical build.
