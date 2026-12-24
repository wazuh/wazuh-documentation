.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Use the logtest API of the Wazuh indexer to test decoders and Sigma rules against sample events.

Logtest
=======

Logtest is a REST API of the content manager plugin of the Wazuh indexer. It sends a sample event through the engine decoders and, optionally, through the Sigma rules of an integration. Use it to develop and debug decoders and rules without injecting events into a live agent.

The flow involves four components:

.. code-block:: none

   Client
     -> Wazuh indexer, content manager plugin (/_plugins/_content_manager/logtest)
          -> standalone Wazuh engine, for normalization (POST /logtest on its API socket)
          -> Security Analytics plugin, for detection (Sigma rules, by percolation)

The Wazuh indexer package ships and starts a standalone ``wazuh-engine``, with its API socket at ``/usr/share/wazuh-indexer/engine/sockets/engine-api-http.sock``. The content manager plugin calls that engine, set by ``plugins.content_manager.engine.socket_path``. The manager's engine, ``wazuh-manager-analysisd``, registers the same routes on ``/var/wazuh-manager/queue/sockets/engine-api-http.sock``.

Endpoints
---------

+-----------------------------------------------------------+-------------------------------------------------------------+
| Endpoint                                                  | Effect                                                      |
+===========================================================+=============================================================+
| ``POST /_plugins/_content_manager/logtest``               | Normalization, then detection when ``integration`` is given |
+-----------------------------------------------------------+-------------------------------------------------------------+
| ``POST /_plugins/_content_manager/logtest/normalization`` | Normalization only. Returns the engine answer directly.     |
+-----------------------------------------------------------+-------------------------------------------------------------+
| ``POST /_plugins/_content_manager/logtest/detection``     | Detection only, on an event you already normalized          |
+-----------------------------------------------------------+-------------------------------------------------------------+

Request fields
--------------

+-----------------+---------+------------------------------------------------+
| Field           | Type    | Description                                    |
+=================+=========+================================================+
| ``space``       | String  | Required. ``test``, ``standard``, or           |
|                 |         | ``custom``. ``draft`` is refused with ``400``. |
|                 |         | ``test`` and ``custom`` work only after        |
|                 |         | content is promoted to them.                   |
+-----------------+---------+------------------------------------------------+
| ``queue``       | Integer | Required on the combined endpoint. The queue   |
|                 |         | identifier of the event.                       |
+-----------------+---------+------------------------------------------------+
| ``location``    | String  | Required on the combined endpoint. The log     |
|                 |         | path or logical source.                        |
+-----------------+---------+------------------------------------------------+
| ``event``       | String  | Required on the combined endpoint. The raw     |
|                 |         | event.                                         |
+-----------------+---------+------------------------------------------------+
| ``metadata``    | Object  | Optional. Metadata passed to the engine,       |
|                 |         | rooted under ``wazuh``.                        |
+-----------------+---------+------------------------------------------------+
| ``trace_level`` | String  | Optional. ``NONE``, ``ASSET_ONLY``, or         |
|                 |         | ``ALL``. Default: ``NONE``.                    |
+-----------------+---------+------------------------------------------------+
| ``integration`` | String  | Optional on the combined endpoint, required on |
|                 |         | the detection endpoint. The integration ID     |
|                 |         | whose rules run.                               |
+-----------------+---------+------------------------------------------------+
| ``input``       | Object  | Required on the detection endpoint. The        |
|                 |         | normalized event.                              |
+-----------------+---------+------------------------------------------------+

The space must hold a testing policy in the engine. The content manager promotion endpoint, ``POST /_plugins/_content_manager/promote``, loads it. A ``GET`` request to the same path previews the promotion. Both take the space as a parameter: ``GET`` with ``?space=draft``, and ``POST`` with the body ``{"space":"draft","changes":{...}}``.

Example
-------

Run the request against a Wazuh indexer node. For ``<INDEXER_USER>`` and ``<INDEXER_PASSWORD>``, use ``admin`` and the ``WAZUH_INDEXER_ADMIN_PASSWORD`` value in ``/etc/wazuh-indexer/export/credentials.env`` on the indexer node:

.. code-block:: console

   $ curl -sk -u <INDEXER_USER>:<INDEXER_PASSWORD> -X POST "https://<INDEXER_IP>:9200/_plugins/_content_manager/logtest" -H 'Content-Type: application/json' -d '{"space":"standard","queue":1,"location":"/var/log/auth.log","event":"Jan  5 10:00:01 web-server-01 sshd[1234]: Accepted publickey for admin from 192.168.1.100 port 54321 ssh2","trace_level":"NONE"}'

Without ``integration``, the answer carries the normalization and a skipped detection:

.. code-block:: json
   :class: output

   {
     "status": 200,
     "message": {
       "normalization": {
         "output": { },
         "asset_traces": [],
         "validation": { "valid": true, "errors": [] }
       },
       "detection": {
         "status": "skipped",
         "reason": "'integration' field not provided"
       }
     }
   }

Response fields
---------------

+------------------------------------------------------------+---------------------------------------------------------------+
| Field                                                      | Description                                                   |
+============================================================+===============================================================+
| ``normalization.output``                                   | The normalized event                                          |
+------------------------------------------------------------+---------------------------------------------------------------+
| ``normalization.asset_traces``                             | The decoders that processed the event, at the requested trace |
|                                                            | level                                                         |
+------------------------------------------------------------+---------------------------------------------------------------+
| ``normalization.validation``                               | ``valid`` and ``errors``                                      |
+------------------------------------------------------------+---------------------------------------------------------------+
| ``normalization.status``, ``normalization.error``          | Present when the engine fails. Detection is then skipped.     |
+------------------------------------------------------------+---------------------------------------------------------------+
| ``detection.status``                                       | ``success``, ``error``, or ``skipped``                        |
+------------------------------------------------------------+---------------------------------------------------------------+
| ``detection.reason``                                       | Present when detection is skipped                             |
+------------------------------------------------------------+---------------------------------------------------------------+
| ``detection.rules_evaluated``, ``detection.rules_matched`` | Rule counts. An integration with no rules gives ``0`` and     |
|                                                            | ``0``.                                                        |
+------------------------------------------------------------+---------------------------------------------------------------+
| ``detection.matches[].rule``                               | ``id``, ``title``, ``level``, and ``tags`` of a matched rule  |
+------------------------------------------------------------+---------------------------------------------------------------+
| ``detection.matches[].matched_conditions``                 | The rule conditions the event satisfies                       |
+------------------------------------------------------------+---------------------------------------------------------------+

Detection flow
--------------

When the request names an integration, ``LogtestService`` runs these steps:

#. It looks up the integration in the ``wazuh-threatintel-integrations`` index, by ``document.id`` and ``space.name``. An unknown integration gets ``400``.
#. It sends the event to the engine and takes the normalized event from ``output``.
#. It reads the rule IDs from the integration's ``document.rules``.
#. It fetches the rules from the ``wazuh-threatintel-rules`` index, with ``document.id`` in that list, the same ``space.name``, and ``document.enabled`` set to ``true``. Only enabled rules are evaluated.
#. It sends the normalized event, the rules, and the detector coordinates to the Security Analytics plugin. The plugin compiles each rule and percolates the event against it.
#. It combines both results under ``normalization`` and ``detection``.

The detector source indices depend on the space:

-  In the ``standard`` space, they come from the integration's ``document.detector.source``. When it names none, the index is ``wazuh-events-v5-<CATEGORY>``.
-  In the ``test`` and ``custom`` spaces, the index is always ``wazuh-events-v5-<CATEGORY>``.

Limits
------

Low-privilege accounts can reach the logtest endpoints, so two controls bound each request:

-  **Body size.** ``plugins.content_manager.logtest.max_body_bytes`` caps the request body: 1 MiB by default, dynamic, from 1 KiB to 16 MiB. A larger body gets ``413`` before parsing.
-  **Concurrency.** The three endpoints run on the ``content_manager_logtest`` thread pool, with half the allocated processors (at least one) and a queue of 100. A full queue answers ``429``. Change them with the static node settings ``plugins.content_manager.thread_pool.logtest.size`` and ``plugins.content_manager.thread_pool.logtest.queue_size`` in ``opensearch.yml``.

Engine routes
-------------

The engine exposes logtest on its API socket:

+---------------------+-------------------------------------------------------+
| Route               | Effect                                                |
+=====================+=======================================================+
| ``POST /logtest``   | Runs an event against the test environment of a space |
+---------------------+-------------------------------------------------------+
| ``DELETE /logtest`` | Removes the test environment of a space               |
+---------------------+-------------------------------------------------------+

The ``POST /logtest`` request carries ``queue``, ``location``, ``metadata``, ``event``, ``trace_level``, and ``space``. The answer carries ``output``, ``asset_traces``, and ``validation``, as defined in ``<WAZUH_REPO>/src/engine/source/proto/src/tester.proto``.

Code structure
--------------

The plugin code is in ``plugins/content-manager/src/main/java/com/wazuh/contentmanager/`` of the wazuh-indexer-plugins repository.

+------------------------------------------------------+-----------------------------------------------------------------------+
| Class                                                | Role                                                                  |
+======================================================+=======================================================================+
| ``rest/service/RestPostLogtestAction``,              | Check the body size and dispatch to the transport layer               |
| ``RestPostLogtestNormalizationAction``,              |                                                                       |
| ``RestPostLogtestDetectionAction``                   |                                                                       |
+------------------------------------------------------+-----------------------------------------------------------------------+
| ``transport/TransportLogtestAction``,                | Validate the request and call the service on the logtest              |
| ``TransportLogtestNormalizationAction``,             | thread pool                                                           |
| ``TransportLogtestDetectionAction``                  |                                                                       |
+------------------------------------------------------+-----------------------------------------------------------------------+
| ``cti/catalog/service/LogtestService``               | Orchestrates: ``executeLogtest()``,                                   |
|                                                      | ``executeNormalization()``, and                                       |
|                                                      | ``executeDetectionAsync(integrationId, space, inputEvent, listener)`` |
+------------------------------------------------------+-----------------------------------------------------------------------+
| ``engine/service/EngineServiceImpl``                 | Sends ``POST /logtest`` to the engine socket                          |
+------------------------------------------------------+-----------------------------------------------------------------------+
| ``cti/catalog/service/SecurityAnalyticsServiceImpl`` | Sends the rules and the event to the Security Analytics plugin        |
+------------------------------------------------------+-----------------------------------------------------------------------+
| ``utils/Constants``                                  | Index names, field names, and messages                                |
+------------------------------------------------------+-----------------------------------------------------------------------+

Tests:

+-----------------------------------------------+--------------------------------------------------------------+
| Test class                                    | Covers                                                       |
+===============================================+==============================================================+
| ``TransportLogtestActionTests``,              | Request validation of each endpoint                          |
| ``TransportLogtestNormalizationActionTests``, |                                                              |
| ``TransportLogtestDetectionActionTests``      |                                                              |
+-----------------------------------------------+--------------------------------------------------------------+
| ``LogtestServiceTests``                       | Orchestration, engine errors, rule fetching, and response    |
|                                               | structure                                                    |
+-----------------------------------------------+--------------------------------------------------------------+
| ``LogtestIT``                                 | End-to-end requests on a test cluster, with real percolation |
|                                               | on the detection endpoint                                    |
+-----------------------------------------------+--------------------------------------------------------------+

The integration tests set ``plugins.content_manager.engine.mock`` to ``true``, because the test cluster has no engine socket. They set ``plugins.content_manager.security_analytics.mock`` to ``false``, so detection runs for real.

To add a validation field:

#. Add the field constant to ``Constants.java``.
#. Add the validation to the transport actions that need it. The REST handlers need no change.
#. Add unit tests in the matching test classes, and an integration test in ``LogtestIT``.

To add an engine response field:

#. Extract the field in ``LogtestService.executeEngine()``.
#. Add it to the ``normalization`` map in ``buildCombinedResponse()``.
#. Add test cases in ``LogtestServiceTests`` and document the field in the content manager API reference.
