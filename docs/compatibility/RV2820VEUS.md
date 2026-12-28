# RV2820VEUS — Compatibility Matrix

---

## Actions

| Feature | REST | MQTT | Supported mappings |
|---------|:----:|:----:|--------------------|
| Start cleaning | ❌ | ❌ | None |
| Stop | ❌ | ❌ | None |
| Return to dock | ❌ | ❌ | None |
| Explore / Map | ❌ | ❌ | None |
| Get status | ❌ | ❌ | None |
| Get event log | ❌ | ❌ | None |
| Get robot ID | ❌ | ❌ | None |
| Get Wi-Fi status | ❌ | ❌ | None |

---

## Status Fields

| Field | REST | MQTT | Supported mappings |
|-------|:----:|:----:|--------------------|
| Operating mode | ❌ | ❌ | None |
| Battery level | ❌ | ❌ | None |
| Charging status | ❌ | ❌ | None |

---

## Operating Modes

| Mode | REST | MQTT | Supported mappings |
|------|:----:|:----:|--------------------|
| `cleaning`           | ❌ | ❌ | None |
| `returning_to_dock`  | ❌ | ❌ | None |
| `docking`            | ❌ | ❌ | None |
| `docked`             | ❌ | ❌ | None |
| `idle`               | ❌ | ❌ | None |
| `exploring`          | ❌ | ❌ | None |

---

## Known Issues / Notes
- **Local control unavailable in testing:** No working REST or MQTT mapping was found using `sharklocal` 0.2.1. The discovery probe timed out and the generated compatibility report showed no supported features.
- TCP connectivity tested from macOS using Netcat:
  - 80: timed out
  - 443: connection refused
  - 1883: timed out
  - 5555: open (no unsolicited greeting; protocol unknown)
  - 8080: timed out
  - 8443: connection refused
- Results are consistent with the related `RV2820VEUK` model. The timeouts do not establish whether the services are disabled on the device or filtered along the network path.
- Cloud control through [shark2mqtt](https://github.com/CamSoper/shark2mqtt) works on this unit.
