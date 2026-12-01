# Diagrams

Data flow diagrams use Gane–Sarson notation and are drawn in [draw.io](https://www.drawio.com/).

Each diagram is defined in a JSON file, which is the source of truth. That file lists every entity, process, data store and data flow, along with the layout (box positions and arrow routes). [build_drawio.py](build_drawio.py) generates an editable `.drawio` file from each JSON file, and draw.io exports the PNG.

| Diagram | Source | Editable | Image |
|---|---|---|---|
| Context | [context-dfd.json](context-dfd.json) | [context-dfd.drawio](context-dfd.drawio) | [context-dfd.png](context-dfd.png) |
| Level-0 | [level0-dfd.json](level0-dfd.json) | [level0-dfd.drawio](level0-dfd.drawio) | [level0-dfd.png](level0-dfd.png) |
| Entity relationship | [erd.json](erd.json) | [erd.drawio](erd.drawio) | [erd.png](erd.png) |
| Data pipeline | [pipeline.json](pipeline.json) | [pipeline.drawio](pipeline.drawio) | [pipeline.png](pipeline.png) |

Each diagram matches the built system: the context diagram is version 3.0, and the Level-0 diagram and ERD are version 1.0. Design decisions that changed them are recorded in [../decisions/](../decisions/).

## Regenerate

Run these from this folder after changing any JSON file:

```sh
python build_drawio.py
"C:/Program Files/draw.io/draw.io.exe" -x -f png -s 2 -b 16 -o context-dfd.png context-dfd.drawio
"C:/Program Files/draw.io/draw.io.exe" -x -f png -s 2 -b 16 -o level0-dfd.png level0-dfd.drawio
```

The script uses only the Python standard library. If you move things by hand in draw.io, copy the new positions back into the JSON's `layout` section. Otherwise the next regeneration overwrites your changes.

## Context diagram

![Context data flow diagram](context-dfd.png)

Changes from Deliverable 1:

- **Physical Refrigerator Contents** (E4) and its flow F7, "Item images, shelf weight readings", were added in version 2.0. The cameras and scales are inside the system boundary, so the items they observe must be shown as an external source. Each row sends a PNG image and a weight, with no item counts ([ADR-001](../decisions/ADR-001-cloud-image-recognition.md)).
- **F1** adds row setups: kitchen staff choose which product each fridge row holds, on the fridge, from the product catalog ([ADR-003](../decisions/ADR-003-row-setup-on-the-fridge.md)).
- **F5** adds product details and fridge layout: the manager maintains the product catalog and places fridges on the kitchen floor plan.
- **F6** alerts include stock mismatches, raised when a row's weight doesn't match its listed items.

## Level-0 diagram

![Level-0 data flow diagram](level0-dfd.png)

The Level-0 diagram takes its external entities from the context diagram. Each external flow names its parent context flow; for example, F1a and F1b together make up F1. On every build, the script checks that every context flow appears here with the same external entity, and that every data element is carried exactly once. If any of this is wrong, the build fails.

The header band of each process shows where it runs: **Fridge device** (simulated edge hardware) or **Cloud**.

Version 1.0 matches the built system:

- **1.0** takes each row's setup from staff, using the product catalog it pulls from D2 (F1c, I18), and sends the setup with every reading (I2).
- **2.0** counts items from each row's weight using its configured product (read from D2, I3), and checks the image against the setup.
- **3.0** raises expiry, low-stock, and stock mismatch alerts after every reading, throw-out, and settings change.
- **6.0**, now "Manage Settings, Catalog, and Layout", also maintains the product catalog (I19) and the kitchen layout of fridges (I20).

## Entity relationship diagram

![Entity relationship diagram](erd.png)

The ERD uses UML class notation. [erd.json](erd.json) defines each entity's attributes, with keys, types, nullability and a description of each, plus the relationships and multiplicities. Each class header shows, as a «stereotype», which Level-0 data store the entity belongs to.

```sh
python build_erd.py
"C:/Program Files/draw.io/draw.io.exe" -x -f png -s 2 -b 16 -o erd.png erd.drawio
python build_data_dictionary.py
```

The last command generates the [data dictionary](../data-dictionary.md) from the same JSON file. It also checks that every foreign key points to an existing attribute.

The database schema in [db/init/01_schema.sql](../../db/init/01_schema.sql) implements the ERD, adding the constraints the data dictionary describes: allowed values, one active alert of each kind per row, item, or product, and a unique recognition label per product.

## Data pipeline diagram

![Data pipeline diagram](pipeline.png)

The data pipeline diagram sets out how fridge data must move through the system, from the fridge to the manager dashboard. It names stages and data, not code. The pipeline is schema-on-write (ETL): each reading is validated and transformed before it is stored, and stages 2–6 are applied as one transaction, so every row is applied or none.

- Stages 1–5 break down Level-0 process 2.0, and stage 6 is process 3.0.
- Data stores use the Level-0 IDs and names (D1–D5). D6 Users is left out because no reading touches it.
- In the prototype, a simulator plays the fridge.

```sh
python build_pipeline.py
"C:/Program Files/draw.io/draw.io.exe" -x -f png -s 2 -b 16 -o pipeline.png pipeline.drawio
```

On every build, the script checks that each flow joins known nodes and starts and ends on the edges of its boxes.
