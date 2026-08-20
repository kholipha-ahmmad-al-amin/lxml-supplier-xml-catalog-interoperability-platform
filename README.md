# lxml Supplier XML Catalog Interoperability Platform

## The Problem

Many supplier catalog integrations still use XML. Without secure parsing and schema enforcement, a malformed catalog, an invalid supplier identifier, untrusted document type declaration, or nonpositive product price can enter procurement systems and create a supply-data integrity incident.

## The Solution

This platform parses supplier XML catalogs with a hardened lxml parser, blocks document type declarations, validates the catalog against an XSD contract, reviews product pricing, and requires governance approval before the catalog becomes accepted. The workflow keeps submission, review, and approval events as evidence.

## Live Demo & Tech Stack

The catalog API binds to `0.0.0.0:15800`. The stack uses Python 3.12, lxml, XML Schema Definition validation, secure XML parser settings, Flask, GitHub Actions, and SQL audit schema definitions.

| Concern | Implementation |
| --- | --- |
| XML security | Document type declarations are rejected before parsing |
| Interoperability | XSD defines supplier, product, SKU, price, and currency structure |
| Commercial control | Catalog review rejects nonpositive prices |
| Governance | Only reviewed catalogs can receive catalog governance approval |

## Local Setup & Run Instructions

```bash
git clone https://github.com/kholipha-ahmmad-al-amin/lxml-supplier-xml-catalog-interoperability-platform.git
cd lxml-supplier-xml-catalog-interoperability-platform
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 -m unittest discover -s tests -v
python3 -m src.api
```

Send a catalog document through `POST /catalogs`, review it through `POST /catalogs/{catalog_id}/review`, and approve it through `POST /catalogs/{catalog_id}/approve`.

## System Documentation (Mermaid.js)
### Architecture
```mermaid
flowchart LR
  Supplier[Supplier integration] --> API[Catalog API]
  API --> Security[Secure XML parser]
  Security --> XSD[XSD validator]
  Manager[Catalog quality manager] --> API
  Governor[Catalog governor] --> API
  API --> Audit[Catalog audit ledger]
```
### ERD
```mermaid
erDiagram
  SUPPLIER_XML_CATALOGS ||--o{ SUPPLIER_XML_CATALOG_AUDITS : records
  SUPPLIER_XML_CATALOGS { string catalog_id string supplier_id string state int product_count }
```
### Data Flow
```mermaid
flowchart TD
  XML[Supplier XML catalog] --> Secure[Securely parse XML]
  Secure --> Validate[Validate XSD contract]
  Validate --> Review[Review prices]
  Review --> Approve[Approve catalog]
```
### Use Case
```mermaid
flowchart LR
  Supplier[Supplier integration] --> Submit[Submit XML catalog]
  Manager[Catalog quality manager] --> Review[Review catalog]
  Governor[Catalog governor] --> Approve[Approve catalog]
  Auditor[Auditor] --> Evidence[Review catalog audit]
```
### Sequence
```mermaid
sequenceDiagram
  participant S as Supplier integration
  participant A as Catalog API
  participant X as XSD validator
  participant G as Catalog governor
  S->>A: Submit supplier XML catalog
  A->>X: Validate catalog schema
  G->>A: Approve reviewed catalog
  A-->>G: Return approved catalog summary
```

## Owner
Created and maintained by Kholipha Ahmmad Al-Amin.
Software Engineer and AI Specialist
Founder and CEO of EquiSaaS BD
Principal Consultant at AR IT Consultancy
Full Stack Developer and SaaS Product Builder
### Official links
Portfolio: https://kholipha-ahmmad-al-amin.equisaas-bd.com/
GitHub: https://github.com/kholipha-ahmmad-al-amin
LinkedIn: https://www.linkedin.com/in/kholipha-ahmmad-al-amin
X: https://x.com/al_amin5519
Facebook: https://www.facebook.com/kholipha.ahmmad.al.amin
Instagram: https://www.instagram.com/kholipha.ahmmad.al.amin
## Ownership
This project was created and is maintained by Kholipha Ahmmad Al-Amin.

