# System Architecture

## 1. Overview

The Smart Inventory Fridge is a local, three-tier client-server prototype. Its React frontend includes a manager dashboard and a fridge simulator. A Python FastAPI backend processes readings and serves JSON APIs. PostgreSQL stores inventory and related records.

The simulator replaces physical refrigerator hardware. Recognition uses predefined PNG images rather than a trained model. The backend represents the proposed cloud processing layer, but runs locally in this prototype.

## 2. Component interaction

```mermaid
flowchart LR
    M[Manager] --> D[React manager dashboard]
    U[Simulator operator] --> S[React fridge simulator]
    D <-->|HTTP JSON| A[FastAPI backend]
    S <-->|JSON and multipart readings| A
    A --> R[Mock recognition]
    R --> A
    A <-->|SQL via psycopg| P[(PostgreSQL)]
    S -.->|Browser stock change event| D
    D -.->|Browser stock change event| S
```

In Docker, nginx serves both frontend pages and forwards `/api/` requests to FastAPI. In development, Vite provides the API proxy. The browser's BroadcastChannel lets the dashboard and simulator refresh data after stock changes in another tab on the same origin. This is not server push or cross-device synchronization.

## 3. Main data flow

1. The manager maintains the product catalog and fridge layout using the dashboard.
2. The simulator retrieves active products and fridge rows. The operator assigns a product to a row, adds or removes items and adjusts the amount left in a partly used item.
3. On a simulated door close, the simulator saves the row configuration and sends a snapshot containing row IDs, weights in grams and PNG images to the readings API. No recognition or inventory processing takes place on a physical device.
4. The backend validates the reading and matches the images against predefined samples. An assigned row uses its configured product. An unassigned row can adopt a recognized catalog product.
5. The backend estimates counts from weight and unit weight, including a partly used item. New items receive expiry dates based on the reading date and shelf life. When stock decreases, the soonest-expiring items are removed first; expired removals are recorded as waste, and other removals count as usage.
6. The backend stores changes in PostgreSQL and runs expiry, low-stock and weight mismatch checks. Readings are applied atomically; older readings are rejected. The response also reports image mismatches and omitted rows.
7. The dashboard retrieves the updated stock, floor plan, history and alerts through the API. The simulator and dashboard notify each other of stock changes through browser events.

## 4. Data storage and alerts

The schema is defined in [01_schema.sql](../db/init/01_schema.sql), and [02_seed.sql](../db/init/02_seed.sql) provides sample data. PostgreSQL stores categories, products, users, fridges, rows, stock items, alert thresholds, notification preferences, waste records, stock snapshots and alerts. See the [ERD and diagrams](diagrams/README.md) and [data dictionary](data-dictionary.md).

Alerts are raised by backend checks and shown in the dashboard. Managers can clear alerts and configure rules. Checks run on readings and can be triggered through the manager API when alerts are viewed. This is not a production background notification service.

## 5. Deployment

Run from the repository root:

```sh
docker compose up -d --build
```

| Service | Default host address | Responsibility |
| --- | --- | --- |
| Frontend | http://localhost:8090 | nginx serves the dashboard and `/simulator.html` and proxies API requests. |
| Backend | http://localhost:8000 | FastAPI; interactive API documentation at `/docs`. |
| Database | localhost:5440 | PostgreSQL 17; persistent Docker volume. |

The backend connects to the database over the Compose network. Health checks control startup order. The database initialization scripts run when its data volume is first created. See the [README](../README.md) for environment variables and development startup instructions. Stop with `docker compose down`; adding `-v` deletes the stored database data.

## 6. Architecture decisions and limitations

- [ADR-001: Backend image recognition](decisions/ADR-001-cloud-image-recognition.md). The simulator sends images and weights; the backend performs recognition and estimates counts. This replaces the original on-device processing requirement.
- [ADR-002: No offline buffering](decisions/ADR-002-no-offline-buffering.md). During a connection outage, the last known stock remains visible. A new complete reading restores the current stock estimate after reconnection, but missing history is not replayed.
- Recognition is an exact match against sample images, not general computer vision. Confidence values are predefined, not measured model accuracy.
- The system assumes an active manager from the sample database. Real user login, device authentication, production TLS and hosted cloud deployment are outside the current implementation.
- Physical hardware, validated recognition accuracy and commercial-scale performance are not demonstrated by this mock.

See [COMPONENTS.md](COMPONENTS.md) for code responsibilities and interfaces.
