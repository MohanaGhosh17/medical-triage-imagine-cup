<div align="center">

<!-- You can replace this placeholder URL with your actual project banner or logo -->
<img src="https://placehold.co/1200x300/0f172a/38bdf8?text=OmniTriage+AI+%7C+Multi-Modal+Clinical+Triage+Platform&font=montserrat" alt="OmniTriage AI Banner" width="100%" />

# 🏥 OmniTriage AI
### Automated Clinical OCR, Multi-Modal Medical Triage & Diagnostic Support

[![Imagine Cup 2027](https://img.shields.io/badge/Microsoft_Imagine_Cup-2027_Healthcare-0078D4?style=for-the-badge&logo=microsoft&logoColor=white)](https://imaginecup.microsoft.com/)
[![Azure Cloud](https://img.shields.io/badge/Cloud-Microsoft_Azure-0089D6?style=for-the-badge&logo=microsoftazure&logoColor=white)](https://azure.microsoft.com/)
[![FHIR Integration Planned](https://img.shields.io/badge/Interoperability-FHIR_planned-E11D48?style=for-the-badge)](https://hl7.org/fhir/)
[![Clinical AI](https://img.shields.io/badge/AI_Safety-Human--in--the--Loop-10B981?style=for-the-badge)](#7-safety-ethics--compliance)

> *"OmniTriage AI turns the paperwork, vitals, and scans of every arriving patient into one ranked, explainable risk queue, so the sickest patient is seen first."*

[Overview](#-1-overview--the-clinical-bottleneck) • [System Architecture](#-2-system-architecture) • [AI & Data Pipeline](#-3-multi-modal-ai--ocr-pipeline) • [Tech Stack](#-4-azure-cloud-stack) • [Getting Started](#-5-getting-started) • [Safety & Compliance](#-7-safety-ethics--compliance)

</div>

---

## 📋 1. Overview & The Clinical Bottleneck

Emergency departments (EDs) and telemedicine platforms face severe bottlenecks processing unstructured intake forms, handwritten lab reports, continuous patient vitals, and medical imaging simultaneously. Delays in initial risk prioritization lead to preventable patient deterioration in crowded waiting rooms.

**OmniTriage AI** is a cloud-native, clinical decision-support platform designed to ingest incompatible clinical data formats, extract structured records via Clinical OCR, fuse multi-modal signals, and generate a **real-time, explainable triage queue (Levels 1–5)**—always keeping a licensed clinician in control.

### 🎯 Core Value Proposition
* **Eliminates Manual Retyping:** Converts handwritten intake notes, referrals, and lab photos (English, Hindi, Bengali) into FHIR-aligned records in seconds.
* **Prevents Silent Deterioration:** Continuously recalculates patient acuity using $NEWS2$ early-warning baselines and trend-aware ML as waiting room vitals update.
* **Explainable & Safe-by-Design:** Displays SHAP-style feature attributions alongside original document scans, enforcing hard clinical safety rules and an **Abstain Rule** when confidence is low.

---

## 🏗️ 2. System Architecture

OmniTriage AI uses an **event-driven, decoupled microservices architecture** built natively on Microsoft Azure. Asynchronous ingestion ensures high throughput during emergency surges while pushing real-time queue updates to clinician dashboards via WebSockets.

### End-to-End Cloud Architecture

```mermaid
flowchart TB
    %% Styling
    classDef input fill:#1e293b,stroke:#38bdf8,stroke-width:2px,color:#f8fafc
    classDef ingest fill:#0f172a,stroke:#818cf8,stroke-width:2px,color:#f8fafc
    classDef ai fill:#1e1b4b,stroke:#c084fc,stroke-width:2px,color:#f8fafc
    classDef fusion fill:#31102f,stroke:#f43f5e,stroke-width:2px,color:#f8fafc
    classDef output fill:#064e3b,stroke:#34d399,stroke-width:2px,color:#f8fafc
    classDef sec fill:#334155,stroke:#94a3b8,stroke-dasharray: 5 5,color:#e2e8f0

    subgraph S1 ["1. Multi-Modal Clinical Inputs"]
        direction LR
        I1["📄 Handwritten Forms &<br/>Scanned Lab Reports"]:::input
        I2["💓 Bedside Monitors &<br/>Manual Vitals"]:::input
        I3["🩻 Medical Scans<br/>(Chest X-Ray, CT, ECG)"]:::input
        I4["🗣️ Patient Narrative<br/>(Voice / Free Text)"]:::input
    end

    subgraph S2 ["2. Secure Ingestion & Event Bus"]
        direction TB
        APIM["🛡️ Azure API Management<br/>+ Microsoft Entra ID (RBAC)"]:::ingest
        BLOB[("🗄️ Azure Blob Storage<br/>(Encrypted Raw Files)")]:::ingest
        BUS{{"⚡ Azure Event Hubs /<br/>Service Bus"}}:::ingest
        APIM --> BLOB
        APIM --> BUS
    end

    subgraph S3 ["3. Parallel AI Processing Layer"]
        direction LR
        AI1["🔍 Clinical OCR & Extraction<br/>Azure Document Intelligence<br/>+ Schema-Constrained LLM"]:::ai
        AI2["📈 Vitals Risk Engine<br/>NEWS2 Baseline +<br/>Trend Deterioration ML"]:::ai
        AI3["🧠 Imaging Triage Module<br/>Urgent Finding Flags +<br/>Grad-CAM Heatmaps"]:::ai
        AI4["💬 Clinical NLP<br/>Red-Flag Symptom &<br/>History Extraction"]:::ai
    end

    subgraph S4 ["4. Multimodal Fusion & Safety Guardrails"]
        direction TB
        FUSE["⚙️ Multimodal Fusion Engine<br/>(LightGBM / CatBoost + Calibrated Probs)"]:::fusion
        SHAP["📊 Explainability Module<br/>(Top Contributing Risk Factors)"]:::fusion
        SAFE{"🚨 Clinical Safety &<br/>Abstain Rule Engine"}:::fusion
        FUSE --> SHAP --> SAFE
    end

    subgraph S5 ["5. Clinician Decision Support & Interoperability"]
        direction LR
        UI["🖥️ Live Triage Dashboard<br/>(React / Next.js + SignalR)"]:::output
        FHIR[("🏥 Azure Health Data Svcs<br/>(FHIR / HL7 EHR Write-back)")]:::output
        AUDIT[("📜 Immutable Audit & Analytics<br/>(Cosmos DB + Power BI)")]:::output
    end

    %% Connections
    S1 --> APIM
    BUS --> AI1 & AI2 & AI3 & AI4
    AI1 & AI2 & AI3 & AI4 --> FUSE

    SAFE -- "High Confidence (Level 1-5)" --> UI
    SAFE -- "Low Confidence / Illegible" --> MANUAL["⚠️ Escalate to Manual<br/>Nurse Review"]:::fusion
    MANUAL --> UI
    UI -- "Clinician Confirm / Override" --> FHIR
    UI -- "Log Decision & Feedback" --> AUDIT

    SEC["🔐 Security Perimeter: Azure Key Vault • Private Link • Defender for Cloud • HIPAA / DPDP Aligned"]:::sec
```

### Four-Layer Functional Breakdown

| Layer | Responsibility | Key Output |
| :--- | :--- | :--- |
| **1. Intake Understanding** | Captures photos/scans of handwritten forms & labs; validates image quality; extracts fields into a strict clinical JSON schema with per-field confidence scores. | **FHIR-Aligned Patient Record** |
| **2. Signal Analysis** | Computes $NEWS2$ scores and deterioration slopes from vitals; flags critical lab values; runs vision models on Chest X-rays for urgent findings (e.g., pneumothorax). | **Component Risk Signals** |
| **3. Multimodal Fusion** | Combines structured demographics, vitals trends, labs, symptom NLP, imaging flags, and OCR quality metrics into a calibrated Gradient Boosted Tree model. | **Triage Level (1–5) + SHAP Reasons** |
| **4. Decision Support** | Renders a live ranked queue with side-by-side document verification, real-time deterioration alerts, one-click clinician override, and immutable audit logs. | **Clinician-Approved Triage Decision** |

---

## 🔬 3. Multi-Modal AI & OCR Pipeline

To prevent LLM hallucinations and ensure clinical reliability, OmniTriage AI separates **perception** (OCR/Vision), **structuring** (Schema-constrained LLM), and **risk scoring** (Tabular ML + Deterministic Safety Rules).

### Clinical OCR & Verification Workflow

```mermaid
sequenceDiagram
    autonumber
    actor Nurse as 👩‍⚕️ Triage Nurse
    participant App as 📱 Capture Client
    participant DocAI as 🔍 Azure Doc Intelligence
    participant LLM as 🤖 Azure OpenAI (JSON Schema)
    participant Val as ✅ Clinical Validator
    participant UI as 🖥️ Clinician Dashboard

    Nurse->>App: Uploads photo of handwritten form / lab report
    App->>App: Quality Gate (Blur, Skew & Glare Check)
    alt Poor Image Quality
        App-->>Nurse: Instant prompt to re-capture image
    else Quality Passed
        App->>DocAI: Extract layout, tables & handwritten text
        DocAI-->>LLM: Raw text + bounding boxes + word confidence
        LLM->>LLM: Map to Clinical Schema (Nulls enforced if missing)
        LLM->>Val: Structured JSON payload
        Val->>Val: Check physiological ranges & unit consistency
        Val->>UI: Push record + highlight low-confidence fields
        UI-->>Nurse: Side-by-side view (Original Scan vs. Extracted Fields)
        Nurse->>UI: One-click confirm or edit (Saved as ground truth)
    end
```

### Multimodal Fusion & Safety Guardrails

The fusion model does **not** rely on an LLM to make the final triage decision. Instead, it uses **LightGBM / CatBoost** trained on structured clinical features:

1. **Demographics & Context:** Age band, arrival mode, time of day, extracted comorbidities.
2. **Vitals & Trajectory:** Heart rate ($HR$), blood pressure ($BP$), respiratory rate ($RR$), $SpO_2$, temperature, consciousness level ($AVPU$), baseline $NEWS2$ score, and rolling trend slopes while waiting.
3. **Extracted Labs:** Critical biomarkers (e.g., Troponin, Lactate, Creatinine, Hemoglobin, Glucose) with unit normalization.
4. **Text & Vision Signals:** Red-flag symptom flags (chest pain, stroke signs, severe bleeding) and Chest X-ray urgency flags with heatmap overlays.
5. **Data Uncertainty Features:** Overall OCR confidence and missing-field count so the model explicitly accounts for data completeness.

> **🛡️ Deterministic Safety Overrides & Abstain Rule:**
> * **Hard Safety Rules:** Any critically abnormal vital sign (e.g., $SpO_2 < 88\%$) automatically enforces a minimum high-acuity triage level regardless of model output.
> * **Abstain Rule:** If OCR confidence or calibrated model probability falls below threshold, the system refuses to auto-score and flags the case for immediate manual triage.

---

## 🛠️ 4. Azure Cloud Stack

| Domain | Azure Service | Role in OmniTriage AI |
| :--- | :--- | :--- |
| **Frontend** | Azure Static Web Apps / App Service | Hosts the React / Next.js Clinician Dashboard and Admin Console |
| **API & Auth** | Azure Container Apps + API Management + Entra ID | Authenticated REST/WebSocket APIs, rate limiting, and RBAC (Nurse, Physician, Admin) |
| **Storage & Messaging** | Azure Blob Storage + Event Hubs / Service Bus | Encrypted raw document storage and decoupled asynchronous event pipelines |
| **Document & Language AI** | Azure AI Document Intelligence + Azure OpenAI | Handwriting/table OCR and schema-constrained JSON clinical extraction |
| **Machine Learning** | Azure Machine Learning | Training pipelines, model registry, calibration, and managed endpoints for Fusion & Vitals ML |
| **Healthcare Data** | Azure Health Data Services (FHIR) | Standards-based clinical repository and EHR interoperability |
| **Operational State & Alerts** | Azure Cosmos DB + Azure SignalR Service | Live queue state, immutable audit logs, and real-time critical deterioration alerts |
| **Security & Observability** | Key Vault, Private Link, Defender for Cloud, Monitor | Secrets management, VNet isolation, threat protection, and model drift monitoring |

---

## 🖼️ 5. Clinician Dashboard Preview

> *Replace these conceptual UI mockups with screenshots of your deployed Next.js dashboard.*

| Live Ranked Triage Queue | Side-by-Side OCR Verification |
| :---: | :---: |
| <img src="https://placehold.co/600x360/0f172a/e2e8f0?text=Live+Triage+Queue+%28ESI+Levels+1-5%29%0A%5B%21%5D+Patient+%23402+-+SpO2+Dropping+%2896%25+-%3E+89%25%29" alt="Triage Queue UI" width="100%"/> | <img src="https://placehold.co/600x360/0f172a/38bdf8?text=Split-Screen+Clinical+OCR+Review%0AOriginal+Handwritten+Lab+%7C+Structured+FHIR+Fields" alt="OCR Verification UI" width="100%"/> |

---

## 🚀 6. Getting Started

### Prerequisites
* **Node.js** `v20.9+` and **Python** `3.11+`
* **Docker Compose** (for local infrastructure)
* **GNU Make** (optional, for the `make` shortcuts)

The current scaffold does not require Azure credentials or connect to Azure services.

### Repository Structure

```text
omnitriage-ai/
├── apps/web/                   # Next.js clinician UI starter
├── services/                   # FastAPI gateway plus planned service boundaries
├── libs/                       # Shared Python schemas and generated TS API types
├── db/                         # Migration and synthetic seed locations
├── ml/                         # Dataset adapters, training, and evaluation locations
├── infra/                      # Local, Azure, Kubernetes, and monitoring locations
├── docs/                       # Architecture, safety, and pitch materials
├── scripts/                    # Local development helpers
└── tests/                      # Safety and integration tests
```

### Local Development Setup

This repository is currently a **starter scaffold**, not a working clinical system.
Only the gateway health endpoint and a static web landing page are implemented.
The local Compose stack starts PostgreSQL, Redis, and MinIO; clinical services,
authentication, data persistence, model inference, and FHIR integration are not
implemented. Use synthetic data only.

1. **Install prerequisites**
   ```powershell
   # Python 3.11+, Node.js 20.9+, and Docker Compose
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   python -m pip install -e ".[dev]"
   ```

2. **Configure local environment and start infrastructure**
   ```powershell
   Copy-Item .env.example .env
   docker compose up -d
   ```

3. **Run checks and seed synthetic examples**
   ```powershell
   make test
   make lint
   make seed
   ```

4. **Start the starter services**
   ```powershell
   # In one terminal, from the repository root:
   uvicorn services.gateway.app.main:app --reload

   # In another terminal:
   cd apps/web
   npm ci
   npm run dev
   ```
   The static web starter is at `http://localhost:3000`; the gateway health check
   is at `http://localhost:8000/health`. Neither is connected to clinical data.

---

## 🛡️ 7. Safety, Ethics & Compliance

OmniTriage AI is built strictly as a **Clinical Decision-Support (CDS)** system—never an autonomous diagnostic device.

* **Human-in-the-Loop:** Every triage level is a recommendation that requires one-click confirmation or override by a licensed nurse or physician.
* **Sensitivity-First Calibration:** Under-triage is treated as the highest-cost error. Thresholds prioritize high sensitivity for Level 1–2 high-acuity patients.
* **Fairness & Bias Auditing:** Models are evaluated across age groups, biological sex, regional languages (English, Hindi, Bengali), and diverse handwriting styles.
* **Data Privacy & Regulatory Alignment:** End-to-end encryption (TLS 1.3 in transit, AES-256 at rest), Azure Private Link isolation, and immutable audit trails aligned with **India's DPDP Act 2023**, **HIPAA**, and **GDPR**.

---

## 📊 8. Evaluation Benchmarks & Roadmap

| Metric | Target Focus | Validation Methodology |
| :--- | :--- | :--- |
| **Under-Triage Rate** | Minimized (Primary Safety KPI) | Retrospective testing on MIMIC-IV-ED + hospital shadow-mode pilot |
| **High-Acuity Sensitivity** | Maximized for ESI Levels 1 & 2 | Stratified validation against clinician gold-standard triage |
| **Critical Field OCR Accuracy** | High precision on vitals, allergies & labs | Benchmarked on IAM Handwriting + synthetic multi-lingual clinical forms |
| **Door-to-Triage Time** | Significant reduction vs. manual entry | End-to-end latency tracking from document upload to confirmed record |

### 12-Week Imagine Cup Execution Roadmap
* **Weeks 1–4:** Synthetic handwritten form generator, Azure Document Intelligence pipeline, schema-constrained extraction & validation rules.
* **Weeks 5–8:** Vitals ingestion ($NEWS2$ + deterioration ML), LightGBM fusion model training, probability calibration, SHAP explainability & abstain logic.
* **Weeks 9–12:** Live Next.js dashboard with SignalR alerts, FHIR read/write integration, Chest X-ray heatmap stretch module, and clinician shadow-mode validation.

---

## ⚠️ Disclaimer

*This repository and documentation describe a research and startup prototype built for the Microsoft Imagine Cup 2027. OmniTriage AI does not provide medical advice, diagnosis, or treatment. Any clinical deployment requires formal regulatory clearance (e.g., CDSCO, FDA, CE) and validation by qualified healthcare professionals.*