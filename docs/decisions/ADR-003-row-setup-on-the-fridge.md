# ADR-003: Set up each row's product on the fridge; use image recognition to check it

- **Status:** Accepted
- **Date:** 2026-11-27
- **Amends:** [ADR-001](ADR-001-cloud-image-recognition.md), which had the backend identify each row's product from its image.

## Context

Under ADR-001, the backend identified the product in each row from the row's image, then counted items from the weight. That makes every reading depend on image recognition. There is no trained model in this project: a mock recognizes only a fixed set of sample images, so a product added to the catalog later can't be recognized at all. A real model would also misread some images, and a misread product turns into wrong item counts.

Staff already know what they put on each row. A row holds one product at a time, and that rarely changes.

## Decision

Each fridge row is set up for one product, on the fridge itself:

1. The fridge pulls the product catalog: `GET /api/products`.
2. Staff choose a product for each row, and the fridge sends its setup back: `PUT /api/fridges/{fridge_id}/configuration`.
3. Each reading (a weight and a PNG image per row, as in ADR-001) is counted against the row's configured product.

Image recognition now checks the setup instead of deciding it. When the image shows a different product, or an empty shelf while the scale has items, the reading reports `image_matches: false`. An unassigned row still takes the product its image shows, if that product is in the catalog.

When a row is set up for a different product, its listed items are marked `removed`: they had to come out for the new product to go in. The next reading adds the new product's items from the weight.

## Consequences

- Readings work for every product in the catalog, including ones the recognition model doesn't know.
- A misread image no longer changes stock; it's reported as a disagreement.
- An item put on the wrong row is counted as the row's configured product, using that product's unit weight. The camera check reports it, but the stock count is off until someone fixes the row.
- Staff must set up rows when they first stock a fridge or move products around.
- Level-0: new flows F1c (staff to process 1.0, "Row setups") and I18 (Product Catalog to 1.0). Flow I2 carries the setup with each reading.
