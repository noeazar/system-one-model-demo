"""The questions (choice, noul, score) asked about every report."""

QUESTIONS = {
    "owner": {
        "type": "choice",
        "instructions": (
            "Which team should investigate first, based on the evidence?"
        ),
        "criteria": {
            "application": "Application logic, code defects, or API behavior",
            "platform": (
                "Database capacity, infrastructure, networking, "
                "or shared runtime resources"
            ),
            "security": (
                "Suspected attacks, unauthorized access, or data exposure"
            ),
        },
    },
    "notify_now": {
        "type": "noul",
        "instructions": (
            "Does this report justify notifying the on-call engineer now? "
            "Notify for ongoing production customer impact or an active "
            "security incident. Do not notify for staging-only problems "
            "or resolved incidents without ongoing impact."
        ),
        "criteria": {
            "false": "No immediate notification is warranted",
            "true": "Immediate on-call attention is warranted",
        },
    },
    "severity": {
        "type": "score",
        "instructions": "Rate the current impact, not historical impact.",
        "criteria": [
            "No current production impact",
            "Minor degradation with a practical workaround",
            "Significant production impact affecting some customers",
            "Critical production impact blocking a core customer workflow",
        ],
    },
}
