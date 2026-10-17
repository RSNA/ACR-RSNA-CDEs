# The interim specs and object dossiers (retired 23 September 2026)

Retired by the cleanup onto the reviewer's foundation ([decision record](../../10-decision-record-2026-09-02.md) S69 and S74; [plan](../../../plans/2026-09-23-cleanup-onto-foundation.md)). Kept verbatim so the older pictures and documents that cite them can still be read. Nothing here is current, nothing here is read by any tool, and the ids inside (`RDE2_`) are retired (S72).

## What they were

* Six hand-written JSON specs from August 2026, each describing one object and its neighbours: two FindingClass neighborhoods ([`pulmonary-nodule.neighborhood.json`](pulmonary-nodule.neighborhood.json), [`thyroid-nodule.neighborhood.json`](thyroid-nodule.neighborhood.json)), three DataElements ([`presence.element.json`](presence.element.json), [`severity.element.json`](severity.element.json), [`size-mean-diameter.element.json`](size-mean-diameter.element.json)), and one AnatomicLocation ([`common-bile-duct.location.json`](common-bile-duct.location.json)).
* [`render_neighborhood.py`](render_neighborhood.py), which drew each spec as an object dossier: one card with its sections tagged by kind. The six dossiers it drew are here: [pulmonary nodule](fc-neighborhood.svg), [thyroid nodule](thyroid-neighborhood.svg), [presence](de-presence.svg), [severity](de-severity.svg), [size (mean diameter)](de-size-mean-diameter.svg), [common bile duct](al-common-bile-duct.svg).
* [`spec_to_graph.py`](spec_to_graph.py), which converted the six specs into graph lines at load time so the site and the validator saw one graph. It was a bridge until the specs migrated into `graph/`.

## What replaced them

The reviewer's definition graph (`alpha/graph/definition-graph.json`) now carries the pulmonary nodule, thyroid nodule, presence, and mean diameter in her own form, and our graph files add only what hers lacks ([graph README](../../graph/README.md)). The dossier pictures are replaced by mats on element, measurement, and anatomy hubs, drawn by `tools/render_cards.py` from the merged graph ([09](../../09-mat-and-tree.md)).
