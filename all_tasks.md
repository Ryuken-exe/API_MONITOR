# API Monitor Tasks

## `module.py`

- [x] 1. `except` block mein `response.status_code` ki problem fix karo.
- [x] 2. `start_time`, `end_time` aur `calc_time` se `global` hatao.
- [x] 3. Failed request ka response time bhi calculate karo.
- [x] 4. `reason` ko dynamic banao, har baar `"OK"` mat rakho.
- [x] 5. HTTP 2xx, 4xx aur 5xx status codes ko properly handle karo.
- [x] 6. Exception handling ko improve karo.
- [x] 7. Invalid URL aur timeout errors ko properly handle karo.

## `api_monitor.py`

- [x] 8. Multiple APIs input karne ka option add karo.
- [x] 9. `links` variable ka naam change karke `url` rakho.
- [x] 10. Unnecessary `if result:` condition remove karo.
- [x] 11. Empty API name aur URL ki validation karo.
- [x] 12. Invalid input handling improve karo.
- [x] 13. Exception handling ko specific banao.
- [x] 14. Dashboard mein total, success aur failed APIs ki counting verify karo.

## Future improvements

- [ ] 15. Continuous API monitoring add karo.
- [ ] 16. Har API ko fixed interval par check karo.
- [ ] 17. API uptime percentage calculate karo.
- [ ] 18. Monitoring history maintain karo.
- [ ] 19. Response time ke basis par slow APIs identify karo.

> Recommendation: Pehle 1–14 complete karo. Uske baad 15–19 par kaam karo.
