# Software Components

## 1. Component inventory

The Phase 2 prototype contains the following components. It replaces the earlier Lab 8 single Python HTTP service.

| Component | Implementation | Responsibility |
| --- | --- | --- |
| Manager dashboard | [frontend/src/App.jsx](../frontend/src/App.jsx), [pages/](../frontend/src/pages/) | Display and manage inventory, fridges, history, alerts and rules. |
| Fridge simulator | [Simulator.jsx](../frontend/src/simulator/Simulator.jsx) | Simulate refrigerator rows, product assignments, images and weights. |
| Browser API and refresh | [api.js](../frontend/src/api.js), [live.js](../frontend/src/live.js), [useApi.js](../frontend/src/useApi.js) | Send HTTP requests, handle responses and refresh stock after browser events. |
| API entry point | [main.py](../backend/main.py) | Register FastAPI routes and expose health and current-user endpoints. |
| Fridge readings | [readings.py](../backend/readings.py) | Handle row configuration, validate snapshots, estimate counts and reconcile stock. |
| Mock recognition | [recognition.py](../backend/recognition.py), [mock_model/](../backend/mock_model/) | Match known sample PNGs to predefined product labels and confidence values. |
| Catalog | [catalog.py](../backend/catalog.py) | Return active products and their weights and recognition labels to the simulator. |
| Product management | [inventory.py](../backend/inventory.py) | List, create, edit, remove and restore catalog products. |
| Manager services | [manager.py](../backend/manager.py) | Serve stock, history, alerts, rules, floor plan, fridge management and item disposal. |
| Alert checks | [checks.py](../backend/checks.py) | Raise expiry, low-stock and weight mismatch alerts. |
| User context | [auth.py](../backend/auth.py) | Supply the first active manager and enforce the manager role in manager routes. No real login. |
| Database access | [db.py](../backend/db.py) | Open a PostgreSQL connection for each request using psycopg. |
| Database | [db/init/](../db/init/) | Create and seed tables for inventory and related records. |
| Local deployment | [docker-compose.yml](../docker-compose.yml), [nginx.conf](../frontend/nginx.conf) | Run the frontend, backend and database together and proxy API requests. |

## 2. Manager dashboard

The React dashboard contains six pages under [frontend/src/pages/](../frontend/src/pages/):

| Page | Purpose |
| --- | --- |
| Current stock | View current quantities and item expiry information; record items thrown out. |
| Inventory | Manage the product catalog. |
| Floor plan | View, search and manage fridge locations and layouts. |
| Stock history | View stock changes, usage and waste reports. |
| Alerts | View and clear alerts. |
| Alert rules | Configure product low-stock and expiry warning thresholds. |

The dashboard uses `api.js` to request data. `live.js` sends and listens for stock-change messages through BroadcastChannel in the same browser origin.

## 3. Fridge simulator and recognition

The simulator loads fridges and products from the API. It allows the operator to set up each row, change its item count and adjust a partly used item's fullness. It sends a configuration update and a reading when the operator closes the simulated door.

A reading is multipart form data with a JSON `reading` field containing row IDs, weights and an optional UTC timestamp, plus an `image_<row_id>` PNG for each submitted row.

The mock model uses SHA-256 hashes to match uploaded PNG bytes to sample images. Known samples return predefined labels and confidence values. Other valid PNGs are unrecognized. The backend can still use a configured row's product to estimate stock. No actual camera, scale or trained recognition model is used.

## 4. Backend interfaces

The following routes summarize the main public prototype interfaces. Use the FastAPI interactive docs at http://localhost:8000/docs for request and response details.

| Method | Path | Purpose |
| --- | --- | --- |
| GET | `/api/health` | Backend health check. |
| GET | `/api/me` | Return the current demo manager. |
| GET | `/api/products` | Active product catalog. |
| GET | `/api/fridges` | List fridges and rows. |
| GET, PUT | `/api/fridges/{fridge_id}/configuration` | Read or save row product assignments. |
| POST | `/api/fridges/{fridge_id}/readings` | Submit a fridge snapshot and reconcile stock. |
| POST | `/api/recognition` | Recognize one sample PNG. |
| GET | `/api/recognition/samples` | List known images and predefined outputs. |
| GET | `/api/recognition/samples/{name}` | Retrieve a known sample image. |
| GET | `/api/manager/stock` | Current stock by category. |
| GET | `/api/manager/history` | Stock history and reports. |
| GET, POST | `/api/manager/products` | List or create catalog products. |
| PATCH, DELETE | `/api/manager/products/{product_id}` | Edit or remove a product. |
| POST | `/api/manager/products/{product_id}/restore` | Restore a removed product. |
| GET | `/api/manager/floor` | Fridge floor plan. |
| POST | `/api/manager/fridges` | Create a fridge. |
| PATCH | `/api/manager/fridges/{fridge_id}` | Update a fridge. |
| GET | `/api/manager/alerts` | List alerts. |
| POST | `/api/manager/alerts/check` | Run stock and expiry checks. |
| POST | `/api/manager/alerts/{alert_id}/clear` | Clear an alert. |
| GET | `/api/manager/rules` | List alert rules. |
| PUT, DELETE | `/api/manager/rules/{product_id}` | Set or remove a product rule. |
| POST | `/api/manager/items/{item_id}/throw-out` | Record item disposal. |

## 5. Database and deployment

PostgreSQL stores the persistent records. The [schema](../db/init/01_schema.sql) creates the tables and the [seed script](../db/init/02_seed.sql) adds demonstration data. The [data dictionary](data-dictionary.md) explains fields and relationships. The backend uses SQL queries through psycopg; the browser never connects directly to the database.

Docker Compose starts three services: `frontend` (8090), `backend` (8000) and `db` (5440). The frontend is built with Vite and served by nginx, which forwards API requests to the backend. PostgreSQL data persists in a named volume. For startup and configuration, see the [README](../README.md).

## 6. Prototype limitations

The current prototype does not implement physical sensors, a trained model, real user or device authentication, production TLS, cloud hosting or offline reading replay. The first complete reading after reconnection updates the current inventory estimate; it cannot recover missing usage history.

The presence of database fields for users and notification preferences does not establish production login or external notification delivery. Alerts are available through the dashboard and API.

See the [architecture](ARCHITECTURE.md), [development methodology](METHODOLOGY.md) and [accepted architecture decisions](decisions/) for further details.
