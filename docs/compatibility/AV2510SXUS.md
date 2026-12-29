# AV2510SXUS (Shark AI Ultra) — Compatibility Matrix

> Sold on Amazon as `AV2501S` (AI Ultra Robot Vacuum). Tested across 3 units with `sharklocal==0.2.2`.

---

## Actions

| Feature | REST | MQTT | Supported mappings |
|---------|:----:|:----:|--------------------|
| Start cleaning | ❌ | ✅ | MQTT: `sharkiq_v1` |
| Stop | ❌ | ✅ | MQTT: `sharkiq_v1` |
| Return to dock | ❌ | ✅ | MQTT: `sharkiq_v1` |
| Explore / Map | ❌ | ❌ | None |
| Get status | ❌ | ✅ | MQTT: `sharkiq_v1` |
| Get event log | ❌ | ❌ | None |
| Get robot ID | ❌ | ❌ | None |
| Get Wi-Fi status | ❌ | ❌ | None |

---

## Status Fields

| Field | REST | MQTT | Supported mappings |
|-------|:----:|:----:|--------------------|
| Operating mode | ❌ | ✅ | MQTT: `sharkiq_v1` |
| Battery level | ❌ | ✅ | MQTT: `sharkiq_v1` |
| Charging status | ❌ | ✅ | MQTT: `sharkiq_v1` |

---

## Operating Modes

| Mode | REST | MQTT | Supported mappings |
|------|:----:|:----:|--------------------|
| `cleaning`           | ❌ | ✅ | MQTT: `sharkiq_v1` |
| `returning_to_dock`  | ❌ | ✅ | MQTT: `sharkiq_v1` |
| `docking`            | ❌ | ✅ | MQTT: `sharkiq_v1` |
| `docked`             | ❌ | ✅ | MQTT: `sharkiq_v1` |
| `idle`               | ❌ | ❌ | None |
| `exploring`          | ❌ | ❌ | None |

---

## Known Issues / Notes
- **REST API:** Local REST API (Ports 443/80) is closed or non-responsive.
- **Firmware tested:** `V1.0.6-20221219V6.6.10-P7.N3308.17.0-Sep_21_2023Lidar2_0M1.1.84Lidar2_0B1.1.14T2.5.020.ccm16`
- **Decoder note:** On `sharklocal<=0.2.1`, `field 9.1 == 3` persisted during `cleaning` (6) and `returning_to_dock` (7), masking them as `docked`. Fixed in `sharklocal==0.2.2` (#39).
- **On-dock mode `13` (`docking`) note:** On `AV2510SXUS`, `field 4 == 13` is also reported while physically docked and idle (e.g., SharkClean app showing `"Ready to Clean"`). When `field 9.1` is omitted (not actively charging), `sharklocal` reports `docking` and `ha-sharklocal` maps `VacuumMode.DOCKING` to `VacuumActivity.RETURNING` instead of `DOCKED`.
- **Map broadcast observation:** On `go_home`, the unit emits an occupancy grid map inside protobuf `field 7`.
