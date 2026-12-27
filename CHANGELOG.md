# Changelog

Notable changes for each release are recorded here.

## 0.3.0 - 2026-12-27

### Added

- Restored Python 3.10 support. Unit tests run on Python 3.10; browser integration tests and the docs toolchain remain on Python 3.11.5+ to avoid installing a vulnerable SoupSieve release.

### Changed

- Added a version dropdown to the Sphinx documentation sidebar.

### Fixed

- Made README screenshots load on PyPI by using absolute image URLs.

## 0.2.0 - 2026-12-05

### Fixed

- Updated transitive development dependencies to resolve Dependabot security alerts.
- Updated SoupSieve to a patched release and raised the minimum supported Python version to 3.11.5.

## 0.1.1 - 2026-10-31

### Fixed

- Updated JavaScript and Python dependencies with available security fixes.

### Changed

- Limited the `pre-commit` development dependency to Python 3.11+; Python 3.10 runtime support is unchanged.

## 0.1.0 - 2026-10-10

### Added

- Vector layers can load GeoJSON, TopoJSON, KML, and WKT data.
- Vector-tile layers support MVT/PBF sources and attribute-based styling.
- Map callbacks expose geographic pointer events, viewport bounds, and feature information.
- Drawing workflows include an interactive toolbar, geometry modification, and spatial measurements.
- Layer controls support visibility, opacity, ordering, and Dash-driven layer property updates.

### Improved

- Expanded component APIs, examples, generated documentation, and integration coverage.

## 0.0.2

### Added

- GeoJSON data input for vector layers, including CRS-aware parsing.
- WebGL point rendering for large datasets, with data-driven styling.
- Map click and hover event data for Dash callbacks.
- Interactive point, line, polygon, circle, and rectangle drawing with GeoJSON, WKT, and TopoJSON outputs.
- End-to-end application examples for tile maps, GeoPandas choropleths, and callback-driven spatial filtering.

### Improved

- Nested declarative map children and two-way map view synchronization.
- Component API descriptions, generated Python docstrings, and the deployed documentation gallery.
