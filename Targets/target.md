# API Monitoring System - Target Roadmap

## Project Goal

API monitoring system ko beginner project se reliable, maintainable, secure aur
extendable application banana.

## Current Project Snapshot

- [ ] Main runner: `app/api_monitor.py`
- [ ] Monitoring logic: `app/module.py`
- [ ] Current storage: `app/output.json`
- [ ] Current API list code mein hard-coded hai
- [ ] Existing flow ek cycle ke baad repeat/close prompt dikhata hai
- [ ] Automated tests, configuration file, logging aur documentation abhi
      available nahi hain

## Priority Legend

- **P0 - Critical:** Reliability ya data loss rokne ke liye pehle
- **P1 - High:** Core monitoring behavior improve karne ke liye
- **P2 - Medium:** Maintainability aur user experience ke liye
- **P3 - Future:** Advanced features aur production readiness ke liye

---

## Phase 1 - Core Reliability (P0)

### Monitoring Result Accuracy

- [x] HTTP status classification ko `1xx`, `2xx`, `3xx`, `4xx` aur `5xx` ke
      liye explicit banana.
- [x] Unexpected status values ke liye `Unknown Status` fallback add karna.
- [x] API health (`Up`/`Down`), HTTP category aur speed status ko alag fields
      mein rakhna.
- [ ] Server reason phrase (`OK`, `Not Found`, etc.) ko category se alag store
      karna.
- [ ] Redirect policy decide karke consistently apply karna.
- [x] Non-`2xx` response ko automatically unreachable API na maana; health
      policy clearly define karna.
- [ ] Response time ko formatted string ke bajay numeric value mein store karna.
- [ ] Response-time thresholds ko configurable banana.
- [ ] Missing/unavailable response time ko calculations mein safely handle karna.
- [ ] Fixed `5` second timeout ko configurable banana.
- [ ] URL scheme (`http`/`https`) aur URL format validate karna.
- [ ] Unsupported URL schemes reject karna.

### API Health Policy

- [ ] Define karna ki API `Up` aur `Down` kab declare hogi.
- [ ] `401`, `403` aur `404` jaise HTTP responses ko reachable-but-unhealthy
      ya application-level failure ke roop mein distinguish karna.
- [ ] Network failure aur HTTP failure ko separate categories mein track karna.
- [ ] Monitoring system unavailable hone aur monitored API unavailable hone mein
      difference rakhna.

### Exception Handling

- [ ] Timeout, connection, DNS, SSL, invalid URL aur generic request errors ko
      alag-alag identify karna.
- [ ] Har failed request ke result mein clear, user-friendly failure message
      dena.
- [ ] Broad outer exception handling ko operation-level focused handling se
      replace karna.
- [ ] Ek API ki failure se baaki APIs ya future cycles stop na hon.
- [ ] `KeyboardInterrupt` ko gracefully handle karke unnecessary traceback
      avoid karna.
- [ ] Invalid menu input par application crash na ho.
- [ ] Unexpected errors ko silently hide na karna; meaningful output/logging
      dena.

### Retry Mechanism

- [ ] Temporary network failures ke liye configurable retry mechanism add
      karna.
- [ ] Exponential backoff support karna.
- [ ] Maximum retry attempts configurable banana.
- [ ] Final result mein retry attempt count record karna.
- [ ] Retry ke baad hi temporary failure ko final Down result declare karna.

### File Safety

- [ ] Output directory automatically create karna.
- [ ] File paths ko current working directory par depend karne se bachana.
- [ ] JSON file ko proper UTF-8 encoding ke saath read/write karna.
- [ ] Corrupted, missing ya unreadable JSON file ke liye clear handling add
      karna.
- [ ] Save karte waqt permission errors handle karna.
- [ ] Safe/atomic file writing consider karna.
- [ ] Naye results save karte waqt purana history data overwrite na karna.

---

## Phase 2 - Code Structure and Maintainability (P1)

### Module Design

- [ ] `app/api_monitor.py` ko runner/dashboard/user interaction tak limit karna.
- [ ] `app/module.py` mein monitoring logic ko clear functions mein organize
      karna.
- [ ] Collection, reporting aur storage logic ko separate karna.
- [ ] Aage ke liye monitoring, scheduling, storage, configuration aur reporting
      modules ka clear structure banana.
- [ ] Har function ko single responsibility dena.
- [ ] Unused imports aur unnecessary repeated code remove karna.
- [ ] Meaningful variable names aur consistent Python naming use karna.
- [ ] Har public function ke liye docstring aur appropriate type hints add
      karna.
- [ ] Existing roadmap ke `main.py` references ko actual file
      `api_monitor.py` ke saath consistent karna.
- [ ] OOP sirf wahan introduce karna jahan monitoring components manage karna
      genuinely simpler ho.
- [ ] CLI aur monitoring engine ke beech clear separation rakhna.
- [ ] Storage layer ko replaceable banana.
- [ ] Monitoring logic ko FastAPI se independent rakhna.
- [ ] Configuration aur business logic ko separate rakhna.

### Configuration

- [ ] Hard-coded API list ko configuration ya user input se replace karna.
- [ ] API name aur URL ke liye proper input flow banana.
- [ ] Timeout, response thresholds aur monitoring interval configurable banana.
- [ ] Configuration file ya environment variables support karna.
- [ ] Example configuration provide karna.

---

## Phase 3 - History, Scheduling and Dashboard (P1)

### Monitoring Runner

- [ ] Automatic fixed-interval monitoring add karna.
- [ ] Monitoring interval user-configurable banana.
- [ ] Cycle number aur har cycle ka timestamp display karna.
- [ ] Repeat prompt ke bajay continuous monitoring aur graceful stop support
      karna.
- [ ] Unnecessary fixed dashboard delay remove ya configurable karna.
- [ ] Har cycle ke baad total, Up, Down aur slow APIs ka short summary dikhana.

### Data and History

- [ ] Har API check result mein timestamp add karna.
- [ ] Har monitored API ke liye unique identifier add karna.
- [ ] Previous results overwrite karne ke bajay monitoring history maintain
      karna.
- [ ] Monitoring result ke JSON schema ka version maintain karna.
- [ ] Duplicate monitoring records identify karna.
- [ ] Timestamp format ko UTC mein standardize karna.
- [ ] History retention policy define karna.
- [ ] Old monitoring records archive ya delete karne ka mechanism plan karna.
- [ ] Saved history load aur inspect karne ka option dena.
- [ ] Export monitoring results ka option dena.
- [ ] API ke total checks, successful checks aur failed checks track karna.
- [ ] Per-API uptime percentage calculate karna.
- [ ] Downtime aur consecutive failures track karna.
- [ ] API recovery detect karna jab Down API dobara available ho.
- [ ] Uptime percentage ke calculation rules clearly define karna.
- [ ] Missed monitoring cycles ko calculations mein correctly handle karna.
- [ ] Slow API aur failed API ko separate track karna.
- [ ] Response-time history se average, minimum aur maximum calculate karna.
- [ ] Consistently slow APIs identify karna, sirf single slow check nahi.

### Dashboard

- [ ] Total monitored APIs display karna.
- [ ] Successful aur failed checks display karna.
- [ ] API availability percentage display karna.
- [ ] Average response time display karna.
- [ ] Fastest aur slowest API display karna.
- [ ] Unavailable APIs highlight karna.
- [ ] Last-checked timestamp display karna.
- [ ] Table formatting aur field names consistent banana.
- [ ] Clear monitoring summary display karna.

---

## Phase 4 - User Experience and API Features (P2)

### User Interaction

- [ ] API name manually enter karne ka option dena.
- [ ] API URL manually enter karne ka option dena.
- [ ] Multiple APIs add karne ka option dena.
- [ ] Existing APIs remove karne ka option dena.
- [ ] Previous results view karne ka option dena.
- [ ] API check manually repeat karne ka option dena.
- [ ] Application exit ka clear option dena.
- [ ] Menu choices validate karna.

### Request Support

- [ ] GET, POST, PUT aur DELETE methods support karna.
- [ ] Custom request headers support karna.
- [ ] Query/body request parameters support karna.
- [ ] API authentication ka safe support add karna.
- [ ] `requests.Session()` se connection reuse consider karna.
- [ ] Concurrent API checks consider karna, jab sequential monitoring stable ho.
- [ ] Concurrent requests ke liye maximum worker limit define karna.
- [ ] Concurrent JSON writes ko safely manage karna.
- [ ] Monitoring cycle overlap prevent karna.
- [ ] Resource usage aur request load monitor karna.

### Alerts and Reports

- [ ] Failure notifications ka design decide karna.
- [ ] Down hone par email ya Telegram alert add karna.
- [ ] Recovery notification add karna.
- [ ] Monitoring summary reports generate karna.

---

## Phase 5 - Security and Data Evolution (P2/P3)

### Security

- [ ] User-provided URLs validate karna.
- [ ] Arbitrary URLs accept hone par SSRF protection add karna.
- [ ] Credentials plain text mein store na karna.
- [ ] Secrets ko source code ke bahar rakhna.
- [ ] Authentication headers ya sensitive request data print/log na karna.
- [ ] Sensitive values ko output JSON aur reports se protect karna.

### Storage Evolution

- [ ] JSON schema aur validation rules define karna.
- [ ] APIs aur monitoring records ke liye PostgreSQL schema plan karna.
- [ ] JSON workflow stable hone ke baad history storage PostgreSQL mein move
      karna.
- [ ] Suitable Python database toolkit select karke integration add karna.

---

## Phase 6 - Testing, Documentation and Operations (P2/P3)

### Testing

- [ ] Successful response test karna.
- [ ] `3xx`, `4xx` aur `5xx` response tests add karna.
- [ ] Timeout, connection failure, DNS failure aur SSL failure tests add karna.
- [ ] Invalid URL aur unsupported scheme tests add karna.
- [ ] Missing directory, permission error aur corrupted JSON tests add karna.
- [ ] Invalid user input test karna.
- [ ] Individual functions ke unit tests likhna.
- [ ] Real APIs par depend karne ke bajay mocking use karna.
- [ ] Dashboard counts aur uptime calculations ko known sample data se test
      karna.
- [ ] Complete application workflow test karna.
- [ ] Future FastAPI endpoints ke automated tests add karna.

### Logging and Documentation

- [ ] Monitoring start, cycle, API result, failure aur unexpected error logging
      add karna.
- [ ] `requirements.txt` ya equivalent dependency manifest maintain karna.
- [ ] `README.md` add karna.
- [ ] Installation instructions document karna.
- [ ] Application run karne ka tarika document karna.
- [ ] Available features aur example output document karna.
- [ ] Configuration aur security guidance document karna.
- [ ] Source files clean aur readable rakhna.

### Deployment

- [ ] Clean Git/GitHub project structure maintain karna.
- [ ] Docker aur Docker Compose support add karna.
- [ ] Linux environment mein project run karke verify karna.
- [ ] Common operations ke liye basic Bash scripts add karna.
- [ ] Monitoring service deploy karna.
- [ ] Deployment ke baad scheduled checks continue hone verify karna.

---

## Future Expansion

- [ ] FastAPI service se API status aur monitoring-history endpoints expose karna.
- [ ] PostgreSQL-backed monitoring service banana.
- [ ] Production-ready error handling aur configuration management complete
      karna.

## Completion Rules

- [ ] Har task ko implement karke test karne ke baad hi tick karna.
- [ ] Current phase complete hone se pehle next phase start na karna.
- [ ] Reliability aur data safety ko feature expansion se higher priority dena.

## Current Focus

- [ ] Phase 1: Core reliability aur file safety
- [ ] Phase 2: Code structure aur configuration
- [ ] Phase 3: Automatic monitoring aur timestamped history
