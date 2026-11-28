# Execution Evidence
Prepared by: [MEMBER-4 NAME]

Each defect can also be reproduced by hand against the hosted backend, so the examiner can see it live. Run these in PowerShell.

> These requests change congestion on the shared live site, and because of DEF-005 the change is saved. Always finish with the **Reset** command.

```powershell
$api = "https://smart-traffic-advisory-system.onrender.com"

# DEF-001: run twice; congestion_value stays 10 instead of becoming 20
Invoke-RestMethod -Method Post -Uri "$api/report" -ContentType "application/json" -Body '{"from":"Koramangala","to":"Indiranagar","severity":10}'

# DEF-002: 20.5 is above the maximum but is accepted (stored as 20)
Invoke-RestMethod -Method Post -Uri "$api/report" -ContentType "application/json" -Body '{"from":"Koramangala","to":"Indiranagar","severity":20.5}'

# DEF-004: boolean true is accepted (stored as 1)
Invoke-RestMethod -Method Post -Uri "$api/report" -ContentType "application/json" -Body '{"from":"Koramangala","to":"Indiranagar","severity":true}'

# DEF-006: wrong-case name gives "no route found" (404)
Invoke-WebRequest "$api/route?source=koramangala&destination=Jayanagar" -SkipHttpErrorCheck

# DEF-007: same source and destination is accepted (200, cost 0)
Invoke-RestMethod "$api/route?source=Jayanagar&destination=Jayanagar"

# Reset: put the road back to normal
Invoke-RestMethod -Method Post -Uri "$api/report" -ContentType "application/json" -Body '{"from":"Koramangala","to":"Indiranagar","severity":0}'
```

`-SkipHttpErrorCheck` needs PowerShell 7. On Windows PowerShell 5.1 the DEF-006 command shows a red error box instead, and the message inside it contains `no route found`.

Screenshots of each command's output are saved in `07_Screenshots/`.
