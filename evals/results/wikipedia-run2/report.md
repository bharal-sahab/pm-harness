# Golden eval: run2

**Result: FAIL**

| Metric | Value | Bar |
|--------|-------|-----|
| Average key-point coverage | 0.45 | >= 0.85 |
| Lowest single question | 0.00 | >= 0.5 |
| Grounded answers | 0.80 | >= 0.9 |
| Invalid citations | 0 | 0 |

| ID | Coverage | Grounded | Confidence | Missed key points |
|----|----------|----------|------------|-------------------|
| Q01 | 0.00 | no | unknown | knowledge-base gap (answer was 'unknown') |
| Q02 | 0.67 | yes | low | Tapping opens the Notifications Center list in the app |
| Q03 | 0.67 | yes | medium | wikipedia://saved opens the Saved screen |
| Q04 | 0.33 | yes | medium | Reading-list sync is turned off but local lists stay; Saved offline articles stay on the phone |
| Q05 | 0.67 | yes | high | Some lanes go to internal testers only, others to external testers with beta review |
| Q06 | 0.33 | yes | medium | Features can be switched off or limited to certain wikis remotely; Enrolled installs get a saved 50/50 control or treatment group |
| Q07 | 0.67 | yes | high | Each flavor reports a different distribution channel |
| Q08 | 0.33 | yes | medium | Notification permission waits until after onboarding and login, on Android 13+; Storage permission appears when saving images or exporting on older Android |
| Q09 | 0.00 | yes | unknown | knowledge-base gap (answer was 'unknown') |
| Q10 | 0.67 | yes | medium | Shared reading-list links open an import preview |
| Q11 | 0.67 | yes | high | Pull requests build and test without publishing |
| Q12 | 0.33 | yes | medium | Offline or "prefer offline" mode serves stale cached content; Remote config refreshes at most every six hours or after an upgrade |
| Q13 | 0.67 | yes | high | The lineups differ between the two apps |
| Q14 | 1.00 | yes | high | - |
| Q15 | 0.33 | no | low | Android shows a dialog with a don't-show-again checkbox; Same intent, different prompt and dismissal rules |
| Q16 | 0.67 | yes | high | Android supports much older devices than iPhone |
| Q17 | 0.00 | yes | medium | iPhone prompts once, on the first Places visit; Android asks when the map loads or from the my-location button; The timing differs between the apps |
| Q18 | 1.00 | yes | high | - |
| Q19 | 0.00 | no | unknown | knowledge-base gap (answer was 'unknown') |
| Q20 | 0.00 | no | medium | At most 24 results per search request; Full-text search runs only when title search returns fewer than 12 results; Full-text hits are added after the title matches |

