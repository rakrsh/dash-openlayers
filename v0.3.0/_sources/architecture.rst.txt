Architecture
============


This diagram shows the high-level component architecture and runtime interactions between the React components (OpenLayers), the Dash Python layer, and projection registration.

.. code-block:: text

    Python Dash layout
          |
          | component props
          v
    Generated Python wrappers
          |
          | serialized component tree
          v
    React components ----------------------> OpenLayers Map
          ^                                  /    |     \
          |                                 /     |      \
          | setProps(event data)       layers  view  interactions
          |                                 \     |      /
          +----------------------------------\----+-----/
                       browser events and edited features

The ``Map`` component owns the OpenLayers map and provides it to child layers
and interactions through ``OLContext``. Children create their OpenLayers
objects in React effects and remove them during cleanup. User actions produce
events or GeoJSON, which React sends back to Python through Dash ``setProps``.

.. figure:: _static/images/spatial-filter-selected.png
   :alt: The spatial filter example showing a drawn area and filtered features.
   :align: center

   Example of the Python -> React -> OpenLayers -> Dash callback round trip.
   Map tiles © OpenStreetMap contributors.


Notes:
- ``dol.Map`` creates the OpenLayers ``ol/Map`` and exposes it via ``OLContext`` so children attach directly to the map.
- Interactions (draw/modify) write GeoJSON which is propagated back to Dash via ``setProps``.
- ``proj4js`` definitions are registered at map initialization and used by ``ol/View`` when a non-standard projection is selected.
