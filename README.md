# G&S Estimator

G&S Estimator was created to give jewelers, prospective sellers, and anyone interested in precious metals a free, centralized way to follow current market prices and understand the value of their gold or silver. The application combines live market updates with a straightforward calculator, helping users produce competitive, market-based estimates without relying on scattered pricing sources or specialized tools.

## Live Application

> **Live application:** [Open G&S Estimator](https://main.d3ung2sz7etr7o.amplifyapp.com/)

**Source code:** https://main.d3ung2sz7etr7o.amplifyapp.com/

## Project Overview

The application gives users a straightforward way to turn precious-metal details into an estimate. The frontend collects estimate inputs and presents results, while the backend protects external-service credentials, retrieves market pricing, and owns the calculation logic.

The original project documentation described a Next.js/React frontend, a Python/FastAPI backend, and an external gold and silver pricing provider. The AWS migration context adds DynamoDB-backed caching, scheduled refreshes with Amazon EventBridge, scoped IAM access, and an emphasis on controlling infrastructure and upstream API costs.

This combination demonstrates practical full-stack engineering: a typed user interface, clear separation of concerns, secure server-side integrations, and cloud architecture shaped by reliability and operating cost.

## Key Features

- Gold and silver estimates based on current market pricing
- Responsive interface built with React, Next.js, TypeScript, and Tailwind CSS
- FastAPI backend that centralizes calculations and external API access
- Server-side handling of credentials and other sensitive configuration
- DynamoDB caching to reuse recently retrieved pricing data
- EventBridge scheduling to refresh cached prices independently of user traffic
- AWS IAM controls intended to limit each component to the access it requires
- JSON-based communication between the web client and backend

## Architecture

```mermaid
flowchart LR
    User[User] --> Web[Next.js web application]
    Web --> API[FastAPI backend on AWS]
    API --> Cache[(DynamoDB price cache)]
    API --> Provider[External metals pricing API]
    Schedule[Amazon EventBridge schedule] --> API
    API --> Web

    classDef aws fill:#fff3e0,stroke:#ff9900,color:#232f3e;
    class Cache,Schedule aws;
```

At a high level, the frontend requests pricing or an estimate from the backend. The backend can use cached pricing from DynamoDB and communicate with the external pricing provider when a refresh is needed. EventBridge initiates refresh work on a schedule so cache maintenance is not dependent on a user request.

The exact AWS request-routing and compute services are intentionally not named here because the deployed API Gateway, Lambda, container, or other runtime configuration was not available for verification.

## Technology Stack

| Area | Technology | Role |
| --- | --- | --- |
| Frontend | Next.js, React, TypeScript | User interface and client-side interactions |
| Styling | Tailwind CSS | Responsive application styling |
| Backend | Python, FastAPI | API, business logic, and estimate calculations |
| Cache / data access | Amazon DynamoDB | Cached market-pricing data |
| Scheduling | Amazon EventBridge | Automated pricing refreshes |
| Cloud | Amazon Web Services | Post-migration application infrastructure |
| External integration | Metals pricing API | Gold and silver market data |
| Version control | GitHub | Source control and deployment integration |

The current AWS frontend host, backend compute service, deployment framework, and observability services should be added after they are confirmed from the repository or AWS account.

## Engineering Decisions

### DynamoDB for price caching

Market prices are read frequently but do not need to be fetched from the upstream provider for every user interaction. Caching the latest pricing data in DynamoDB reduces repeated network calls, lowers dependence on the provider during an estimate request, and creates a fast lookup path for the backend.

No table name, partition key, item schema, TTL, billing mode, or consistency setting is documented here because those details were not present in the supplied materials.

### EventBridge for scheduled refreshes

EventBridge separates price refreshes from normal request traffic. A scheduled event can initiate the backend refresh workflow at a controlled interval, making update behavior more predictable and reducing the chance that a user request has to wait for an upstream pricing call.

The schedule expression, timezone, retry policy, dead-letter configuration, and target identifier require verification.

### IAM and secret handling

The AWS design calls for narrowly scoped permissions: application components should receive only the DynamoDB, scheduling, logging, and secret-access actions they actually use. External API credentials remain on the server side and should be supplied through the deployed environment's secret-management mechanism rather than committed to source control.

Exact IAM roles, policy actions, resource ARNs, and the AWS service used to store secrets were not available for review and are therefore not claimed in this document.

### Cost-conscious architecture

The caching and scheduling decisions reduce unnecessary calls to the external pricing service. Managed AWS services also make it possible to align usage and cost more closely than an always-on process, depending on the project's actual compute and DynamoDB billing configuration.

No monthly cost estimate is included because traffic, AWS Region, pricing-provider limits, refresh frequency, and billing modes were not supplied.

## API

The frontend communicates with a FastAPI service using JSON. The backend is responsible for:

- retrieving current gold and silver pricing;
- reading from and updating the DynamoDB cache;
- validating estimate inputs;
- applying estimation logic; and
- returning structured responses to the frontend.

The previous README listed the following as **example** endpoints, not as a verified production contract:

```text
GET  /gold-price
GET  /silver-price
POST /estimate
GET  /history
```

Before publishing endpoint documentation, confirm the registered FastAPI routes and copy the actual request and response models from the generated OpenAPI documentation. Authentication requirements, status codes, field names, units, and error bodies were not available for verification.

## Project Structure

The supplied README proposed separate frontend and backend areas, but no repository tree was available to confirm their names or contents. At a logical level, the codebase contains:

```text
G&S Estimator
├── Next.js / React frontend
├── Python / FastAPI backend
└── AWS deployment and configuration resources (verify in repository)
```

Replace this section with a repository-derived directory tree once the source is available. This avoids documenting a structure that may not match the implementation.

## AWS Deployment

The project has been migrated to AWS, but the repository's deployment mechanism and exact resource configuration were not supplied. A verified deployment runbook should cover the following:

1. Build and deploy the Next.js frontend to its configured AWS hosting target.
2. Package and deploy the FastAPI backend to its configured AWS compute target.
3. Provision or update the DynamoDB cache table using the project's established configuration.
4. Configure the EventBridge schedule and its backend target.
5. Attach reviewed, least-privilege IAM policies to each runtime role.
6. Configure server-side secrets and non-secret environment settings.
7. Apply the frontend's verified backend base URL and allowed-origin settings.
8. Run health, pricing-refresh, cache, and end-to-end estimate checks against the deployed environment.
