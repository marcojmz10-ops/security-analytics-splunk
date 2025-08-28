Security Log Analytics Dashboard (Splunk)
----------------------------------------

This project demonstrates how Splunk can be applied to analyze and monitor logs in a data center environment. Over one million synthetic log entries (Apache access logs and SSH authentication failures) were ingested into Splunk and analyzed using SPL queries. A dashboard was created to surface operational and security insights.

Objectives
- Detect failed login attempts and identify brute-force activity
- Monitor web traffic volume and determine peak usage periods
- Identify unusual spikes in HTTP error codes using statistical methods
- Highlight application paths with the highest error rates

Project Workflow
- Log Generation
  • Python script generated ~800k Apache access logs and ~250k SSH authentication failure logs
- Data Ingestion
  • Logs indexed into Splunk under a custom index (secops)
  • Applied sourcetypes:
    - access_combined for Apache logs
    - linux_secure for SSH authentication logs
- Search Development
  • Wrote SPL queries with regex extractions for usernames, IPs, error codes, and request paths
- Dashboard Creation
  • Built a four-panel dashboard including:
    - Failed login trends
    - Web traffic by hour
    - HTTP error anomaly detection (z-score)
    - Top noisy endpoints by error rate

Skills Demonstrated
- Splunk (SPL queries, dashboards, field extractions)
- Log analysis and parsing (Apache and SSH logs)
- Regular expressions for log parsing
- Anomaly detection using z-score
- Security monitoring and infrastructure operations

Repository Structure
- README.txt
- generate_logs.py
- /splunk
  • searches.spl (SPL queries)
  • dashboard.json (or dashboard.xml if using Classic)
- /screenshots (dashboard images)

Summary
- Generated and analyzed over 1M synthetic log entries
- Developed SPL queries to detect failed logins, monitor traffic, and flag anomalies
- Built a Splunk dashboard to present security and operational insights
- Simulated tasks relevant to data center operations and security monitoring
