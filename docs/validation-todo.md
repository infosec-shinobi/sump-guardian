# Validation backlog

| ID | Item | Status |
|---|---|---|
| V001 | Document generic safety boundary and no-actuation design | Implemented in design; code seed contains no hardware paths |
| V002 | Synthetic scenario contract and determinism | Automated tests, local Python 3.13 |
| V003 | Hosted CI on Python 3.13 and 3.14 | Await first run |
| V004 | Identify supported safe AC and backup sensing options | Pending installation discovery |
| V005 | Confirm pit geometry, cover, existing local alarms and suitable independent high-water alarm | Pending installation discovery |
| V006 | Confirm battery/charger compatibility and maintenance guidance against actual manufacturer instructions | Pending installation discovery |
| V007 | Depth sensor range, blind zone, condensation and calibration | Pending hardware |
| V008 | Physical verification of primary pump via natural cycle only | Pending hardware and natural cycle |
| V009 | Physical evidence of backup pump operation via natural cycle only | Pending; may remain unobserved |
| V010 | Isolated bench sensor failure/reboot and network loss validation | Pending firmware |
| V011 | Independent alarm, notification delivery and monitoring outage | Pending deployment |
| V012 | Multi-pit validation and seasonal observation | Pending deployment |

Do not induce a pump run, add water, bypass floats, disconnect a battery or switch pump power to close an item. No physical validation has been completed. Keep installation-specific inventory and photos outside this public repository.
