# Development Methodology

## 1. Selected approach and scope

The Smart Inventory Fridge follows **Iterative and Incremental Development (IID)**, supported by structured project planning. The team builds the system in small steps, tests each part and improves it as work progresses. The project scope, schedule, responsibilities, budget and risks guide this work.

Deliverable 1 proposed a full commercial system. For Deliverable 2, the scope was reduced to a working software prototype. A browser-based fridge simulator replaces physical cameras and scales. A mock recognition service replaces a trained image recognition model. The React dashboard, FastAPI backend and PostgreSQL database run locally.

IID suits this project because the simulator, backend, database and dashboard must work together. Small increments allow the team to find integration problems early and adapt to changes in scope. This follows Larson and Gray (2021), *Project Management: The Managerial Process*, 8th ed., Chapter 15, Section 15.2.

## 2. Development process

| Stage | Main work |
| --- | --- |
| Requirements and planning | Define the revised scope, tasks, responsibilities, risks and acceptance criteria. |
| System design | Define the architecture, data flows, database and component interfaces. |
| Incremental development | Build and improve the simulator, backend, database and dashboard in smaller steps. |
| Integration | Connect components and check that data flows correctly. |
| Testing and improvement | Check functionality, review code and resolve problems. |
| Demonstration and documentation | Prepare the local Docker setup, document the prototype and demonstrate its features. |

These stages can overlap. Integration and testing are part of each increment, not just the final stage.

```mermaid
flowchart TD
    A[Requirements and planning] --> B[System design]
    B --> C[Plan and prioritize tasks]
    C --> D[Design and implement]
    D --> E[Test and integrate]
    E --> F[Review and improve]
    F -->|Next increment| C
    F -->|Required features ready| G[Final validation]
    G --> H[Local demonstration and documentation]
```

## 3. Development increments

The following summarizes the project's development work and remaining validation. It is not a record of fixed sprint dates.

| Increment | Main work |
| --- | --- |
| Initial prototype | Build the earlier Lab 8 Python HTTP service with simulated inventory and alerts. |
| System and database design | Define data flow diagrams, ERD, data dictionary and PostgreSQL schema and seed data. |
| Backend and fridge simulator | Add FastAPI routes, mock recognition, row configuration, weight-based stock estimation and alert checks. |
| Manager dashboard | Add React pages for stock, product inventory, floor plan, history, alerts and alert rules. |
| Integration and containerization | Connect the frontend, backend and database and package them with Docker Compose. |
| Validation and documentation | Perform static and dynamic analysis, verify prototype requirements, address defects and finalize the project report. |

## 4. Version control and teamwork

Git tracks code and documentation changes. GitHub Issues support task tracking, and feature branches and pull requests support review and integration. The current manager dashboard implementation is on `feat/manager-dashboard`. Contributors should target the agreed integration branch and avoid overwriting each other's work.

For each increment:

1. Identify and prioritize tasks.
2. Assign responsibilities and work on an appropriate branch.
3. Design and implement the changes.
4. Test the affected features and update documentation.
5. Review the changes and integrate them through the agreed workflow.
6. Use feedback to improve the next increment.

A task is done when its requirements are met, relevant checks pass, known blocking problems are fixed, documentation is current, and the changes are reviewed and ready to integrate. These are completion criteria, not a claim that every task has already passed review.

## 5. Testing and risk management

The team should use the following checks to validate the prototype.

| Risk | Verification or response |
| --- | --- |
| Incorrect inventory estimates | Test known weights, unit weights, partly used items and mock images. |
| Integration failures | Test the simulator-to-API-to-database-to-dashboard flow. |
| Connection failures | Check failed requests and recovery using a new complete reading; do not assume offline replay. |
| Software defects | Review code and perform static analysis, dynamic analysis and functional checks. |
| Schedule, cost or scope changes | Track tasks, review milestones and assess changes against the revised scope. |

API checks include `GET /api/health`, product and fridge queries, valid and invalid readings, stock changes and alert behavior. System checks include product management, the six dashboard tabs, same-browser updates and Docker Compose startup. Verify persistent data after a normal restart.

The mock cannot establish real-world image recognition accuracy, physical sensor reliability or production performance. No automated test suite or passing analysis results are claimed here; record actual results and evidence in the testing report.

## 6. Project monitoring and control

Use the WBS, project network, RACI matrix, budget baseline and risk register in the Phase 2 report to track the revised project. Review changes for their effect on time, cost, performance and risk before accepting them.

The accepted [ADR-001](decisions/ADR-001-cloud-image-recognition.md) moves recognition and processing to the backend. [ADR-002](decisions/ADR-002-no-offline-buffering.md) removes offline buffering. Update the scope and acceptance criteria accordingly. The prototype should be evaluated against its revised requirements, not against unverified commercial-system targets.

See the [architecture](ARCHITECTURE.md), [component inventory](COMPONENTS.md) and [README](../README.md) for implementation details.
