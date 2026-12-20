"""Model registry and lazy runtimes (deferred to WP07).

Target modules: ``registry.py``, ``weights.py``, ``segmentation.py`` and
``depth.py``, implementing the ``ModelRuntime`` port. Weight loading must stay
lazy and local; nothing is downloaded at import time.
"""

__all__: list[str] = []
