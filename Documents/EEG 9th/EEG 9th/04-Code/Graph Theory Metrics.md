---
tags: [code]
---

# Graph Theory Metrics

## Purpose
Derive graph-level biomarkers from connectivity matrices.

## File Location
`/path/to/graph_metrics.py`

## Metrics Computed
| Metric | Library | Notes |
|--------|---------|-------|
| Clustering coefficient | NetworkX | |
| Characteristic path length | NetworkX | |
| Small-world index | custom | |
| Betweenness centrality | NetworkX | |
| Modularity | python-louvain | |

## Pseudocode
```
load_connectivity_matrix()
  → threshold_matrix(density=0.15)
  → build_graph()
  → compute_all_metrics()
  → export_biomarker_table()
```

## Known Issues / Notes
