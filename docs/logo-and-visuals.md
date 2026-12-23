# Logo and Visual Assets

![Graph Analytics Platform logo](../assets/logo.svg)

The project logo lives at `assets/logo.svg`: a hub node (amber) connected to
four satellite nodes on a deep indigo/violet rounded square. It mirrors what
the platform computes — centrality (the hub), communities (the satellites),
and weighted structure (the gradient edges).

## Usage

- README header, documentation pages, and slide decks: use the SVG as-is;
  it scales from favicon size to banner size without raster artifacts.
- Dark and light backgrounds both work: the rounded-square backdrop is part
  of the artwork, so no transparent-edge halo appears.
- Keep clear space of roughly one satellite-node radius around the mark and
  do not recolor individual nodes — the palette matches the repository card
  gradient already used in the README snapshot section.

## Companion example

`examples/centrality_community_walkthrough.py` shows the two ideas drawn in
the logo — PageRank centrality and label-propagation communities — on a
seven-node network, with tests in `tests/test_walkthrough_example.py`.
