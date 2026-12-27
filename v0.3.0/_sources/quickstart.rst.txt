Quickstart
==========


Install the published package into the environment used to run your Dash app:

.. code-block:: bash

    python -m pip install dash-openlayers

The map below is a complete example app: Python creates the map, the OSM
``TileLayer`` provides a basemap, and the drawing control emits GeoJSON for a
Dash callback.

.. figure:: _static/images/spatial-filter-dashboard.png
   :alt: Example Dash application showing a map, sample observations, and polygon drawing controls.
   :align: center

   A working map with a basemap, vector features, and a drawing toolbar.
   Map tiles © OpenStreetMap contributors.

Create ``app.py``:

.. code-block:: python

    import dash
    from dash import Input, Output, html
    import dash_openlayers as dol

    app = dash.Dash(__name__)
    app.layout = html.Div(
        [
            dol.Map(
                id="map",
                center=[-0.1, 51.5],
                zoom=8,
                children=[
                    dol.TileLayer(id="basemap", source="OSM"),
                    dol.DrawControl(id="draw", geometryTypes=["Polygon"]),
                ],
                style={"height": "600px"},
            ),
            html.Pre(id="drawn-feature"),
        ]
    )


    @app.callback(Output("drawn-feature", "children"), Input("draw", "drawnGeoJSON"))
    def show_drawn_feature(feature):
        return str(feature or "Draw a polygon on the map")


    if __name__ == "__main__":
        app.run(debug=True)


Run it with ``python app.py``. The browser needs network access to the tile
provider; third-party WMS/WMTS/WFS endpoints must permit CORS from the app's
origin.

Development Build
-----------------


For a source checkout, install the JavaScript and Python dependencies, then
build the bundles, Python wrappers, and API reference:

.. code-block:: bash

    npm install
    uv sync
    npm run build
    uv run pytest -q


The component metadata in ``dash_openlayers/metadata.json`` is the input for
Python wrapper generation. The full build also regenerates ``docs/api.rst`` from
that metadata. Run ``uv run python scripts/generate_components.py`` or
``npm run docs:api`` separately when only one generated surface needs updating.

Runnable component demos are under ``tests/demos/``; complete end-to-end apps are
in the :doc:`deployed example gallery <examples>`, with their full source in the
`repository examples directory <https://github.com/rakrsh/dash-openlayers/tree/main/examples>`_.
Preview the documentation locally with ``uv sync --group docs`` followed by
``uv run sphinx-build -b html docs docs/_build/html``. Open
``docs/_build/html/index.html`` in a browser.
