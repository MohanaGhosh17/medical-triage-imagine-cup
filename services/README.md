# Services

Planned service boundaries are being scaffolded. Only `gateway` currently exposes
an executable endpoint (`GET /health`); authentication, routing, ingestion, OCR,
triage, risk scoring, persistence, and clinical workflows are not implemented.

All future services must remain decision-support tools with explicit clinician
review. Do not send real patient data to this development scaffold.
