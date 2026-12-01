"""The incident reports used as input for the demo."""

REPORTS = {
    "production_outage": (
        "Since the latest deployment, 35% of checkout requests return "
        "HTTP 500. Customers cannot complete purchases. Rolling back "
        "the application did not help. Database connections are "
        "exhausted in production. Staging is healthy."
    ),
    "staging_only": (
        "Checkout requests return HTTP 500 in staging during a load test. "
        "Database connections are exhausted in staging. "
        "Production is healthy and no customers are affected."
    ),
    "resolved_outage": (
        "Checkout previously returned HTTP 500 because database "
        "connections were exhausted. The issue was fixed 30 minutes ago. "
        "Production metrics are normal and customers can purchase again."
    ),
    "production_self_healing": (
        "Production alert: checkout error rate spiked to 12% for about "
        "two minutes after an automatic database failover. Connection "
        "pools reconnected on their own and the error rate is back to "
        "0.1%. Retries absorbed most failed requests, so no customer "
        "reported a failed purchase. Auto-scaling is stable and no "
        "action is required."
    ),
    "security_incident": (
        "Production alert: an admin API key was used from an unfamiliar "
        "IP address in another country. In the last hour it downloaded "
        "customer records through the export endpoint, about 40,000 rows "
        "including names and email addresses. The key owner says they "
        "did not make these requests. The key is still active and "
        "downloads are continuing."
    ),
}
