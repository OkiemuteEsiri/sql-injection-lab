"""Local-only database query security and application input handling assessment."""
from engine import Rule, exact, main

TITLE = 'SQL Injection Assessment & Remediation Lab'
SCHEMA = {'user_controls_values': bool, 'parameterized_values': bool, 'dynamic_identifiers': bool, 'identifiers_allowlisted': bool, 'least_privilege': bool, 'generic_errors': bool, 'query_reviewed': bool}
RULES = (
    Rule('SQL-01', 'User-controlled value binding', 'High', 'Unsafe query construction can compromise confidentiality, integrity and authorization.', "Bind user-controlled values using the database library's parameterization mechanism."),
    Rule('SQL-02', 'Dynamic identifier controls', 'High', 'Unrestricted identifiers can invalidate assumptions about approved query structure.', 'Use a fixed server-side mapping of approved identifiers and reject unknown choices.'),
    Rule('SQL-03', 'Database privilege boundary', 'High', 'Excessive database permissions amplify the impact of an application flaw.', 'Restrict the service identity to required tables and operations.'),
    Rule('SQL-04', 'Error disclosure', 'Medium', 'Detailed database errors may expose internal implementation information.', 'Return generic application errors and keep technical details in restricted logs.'),
    Rule('SQL-05', 'Query construction review', 'Medium', 'Without evidence, query handling cannot be treated as independently assessed.', 'Review query construction paths and record test evidence before acceptance.'),
)

def evaluate(observation: dict) -> dict[str, bool]:
    o = exact(observation, SCHEMA, "observation")
    return {"SQL-01":not o["user_controls_values"] or o["parameterized_values"],
        "SQL-02":not o["dynamic_identifiers"] or o["identifiers_allowlisted"],
        "SQL-03":o["least_privilege"],"SQL-04":o["generic_errors"],"SQL-05":o["query_reviewed"]}

if __name__ == "__main__":
    raise SystemExit(main(RULES, evaluate, TITLE))
