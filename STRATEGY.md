# Strategy

## Method
Kruskal over one C-level sort. The edges are read as **one flat list of ints**, sliced
into `(w, u, v)` triples with step-3 slices, and handed to `sorted()` in a single call -
no per-edge Python work before the sort. The union-find uses **path halving** and
**union by size**, both inlined into the scan loop, and the scan breaks the moment
`n - 1` edges are in.

Measured on this machine (50,000 vertices / 100,000 edges, the largest a test may hold):
parse 62 ms, slice+sort 103 ms, union-find scan 105 ms - about 0.29 s end to end.

## Choices
- **Kruskal, not Prim.** With weights up to 2^62 - 1 and dense graphs common in the set,
  Prim's heap carries O(m log n) Python-level operations; Kruskal's `sorted()` is C-level
  and its scan is one pass.
- **`sorted(zip(w, u, v))`** sorts on the weight with no key function. Equal weights are
  common in this set, and the tie order does not matter: every minimum spanning tree has
  the same total.
- **Self-loops are skipped** before the find (`u == v`): a loop can never join two
  components, and skipping it early saves both finds.

## Correctness notes
- Disconnected (the scan does not reach `n - 1`) answers **-1**; `n == 1` answers 0
  before the scan, which is what the rules say a lone vertex does.
- `m == 0` is handled without building a list.
- Weights and totals are Python ints: a test's answer reaches about 9.1 x 10^22, past 2^63.
