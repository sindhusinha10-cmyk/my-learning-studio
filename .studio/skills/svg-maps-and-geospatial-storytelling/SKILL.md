---
name: svg-maps-and-geospatial-storytelling
description: Compose 2-layer editable SVG maps from verified open TopoJSON/GeoJSON with overlay routes, pins, zones, labels, and animated reveal layers.
cluster: C
version: 1.0.0
triggers: map, geospatial, TopoJSON, GeoJSON, historical boundary, trade route, battle pin, district map, mineral zone
applies_to: step4-visuals, map-design
---

# SVG Maps and Geospatial Storytelling

## 1. Purpose & When to Load

Load when producing any map or geospatial visual. For non-map diagrams use `svg-diagrams-timelines-and-flowcharts`.

Load examples:
- Creating a district map of Madhya Pradesh with mineral zones
- Drawing historical trade routes on a world map
- Mapping battle pins with animated reveal layers
- Showing migration routes with callout labels
- Visualizing crop zones across regions
- Plotting river systems with historical boundaries

Skip examples:
- Creating timelines or flowcharts
- Plotting data charts with axes
- Making comic strips or storyboards
- Drawing architecture diagrams
- Producing mathematical formula renderings

## Core Principles & Non-Negotiable Rules

- **2-layer editable composer**:
  - Layer 1: verified open TopoJSON/GeoJSON base map (India, Madhya Pradesh districts/regions, World).
  - Layer 2: editable overlay JSON for historical boundaries, rivers, trade/migration routes, battle pins, mineral/crop zones, callout labels.
- Base map must be an open, attributed source; record its license (ODbL, CC-BY, etc.) and version date.
- Overlay data is separate JSON so it can be edited without touching the base map.
- Clean label collision avoidance: measure bounding boxes, offset or omit colliding labels.
- Legend and scale bar always present; scale in km and miles.
- Print legibility: >= 12px text for all labels at target print size.
- `<g data-step="n">` layers on routes and pins for animated map storytelling.
- Single consistent projection per map (e.g., EPSG:4326 for web, EPSG:3857 for tiles).
- Color semantics: categorical hues for zones, sequential for intensity, diverging for change.
- Pin symbols: consistent shape per category (circle=city, diamond=battle, square=resource).
- Route styling: solid for confirmed, dashed for inferred, width proportional to significance.
- Metadata: embed base map source, license, projection, and overlay version in SVG comments.
- Zone opacity: max 40% fill so base geography remains visible.
- Label hierarchy: region names >= 14px, feature names >= 12px, callouts >= 11px.
- Graticule: subtle 10-degree grid for reference; matte tone, hairline stroke.
- North arrow: standard cartographic symbol, top-right, 20px size.
- Inset map: required for regional maps showing context; 15% of main map size.

## Step-by-Step Execution Workflow

1. Scope the geography and the story the map must tell.
2. Acquire the verified open base map; record source, license, and version date.
3. Author the overlay JSON: routes, pins, zones, labels with coordinates and attributes.
4. Project consistently (choose one projection and keep it for all layers).
5. Draw Layer 1 base geometry, then Layer 2 overlays in `data-step` groups.
6. Place labels avoiding collisions; add legend and scale bar.
7. Verify all text >= 12px at target print dimensions.
8. Render and inspect; animate-reveal routes/pins in step order.
9. Embed metadata comments: base source, license, projection, overlay version.
10. Archive base map reference, overlay JSON, and projection params for future edits.
11. Validate color palette against semantic rules (categorical/sequential/diverging).
12. Check pin symbol consistency across all categories.
13. Verify route styling semantics (solid/dashed/width).
14. Test graticule and north arrow placement.
15. Generate inset map for regional views.

## Concrete Anti-Patterns to Reject

- Unverified or unattributed base maps.
- Baking overlay data into the base map file.
- Mixing projections in one map.
- Overlapping labels or illegible text (< 12px).
- Missing legend or scale bar.
- Text below 12px at target print size.
- No data-step layers when animation is expected.
- Invented geography or routes with no source citation.
- Pin symbols inconsistent for same category.
- Route styles mixed without semantic meaning.
- Color-only encoding without pattern/texture backup.
- Labels rotated (keep horizontal for legibility).
- Scale bar missing or in only one unit system.
- Base map license not recorded.
- Overlay JSON not versioned separately.
- Zone fill opacity over 40%.
- Region labels smaller than 14px.
- Missing graticule on reference maps.
- No north arrow on oriented maps.
- Inset map missing for regional views.
- Overlay JSON not validated against schema.

## Verification Checklist

- [ ] Base map open, verified, attributed with license and version
- [ ] Overlay kept as separate editable JSON
- [ ] Single consistent projection used throughout
- [ ] Labels collision-free, all >= 12px at print size
- [ ] Legend and scale bar present (km and miles)
- [ ] Routes/pins in `<g data-step>` layers for animation
- [ ] Rendered and visually inspected at target resolution
- [ ] Pin symbols consistent per category
- [ ] Route styles semantic (solid/dashed/width)
- [ ] Color semantics: categorical/sequential/diverging
- [ ] Metadata embedded (source, license, projection, version)
- [ ] Base map reference, overlay JSON, params archived
- [ ] Zone fill opacity <= 40%
- [ ] Region labels >= 14px, feature labels >= 12px
- [ ] Graticule present on reference maps
- [ ] North arrow present and standard
- [ ] Inset map generated for regional views
- [ ] Optimized SVG and PNG fallbacks exported
- [ ] Map registered in geospatial registry
- [ ] Overlay JSON validated against schema
