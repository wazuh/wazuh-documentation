.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: The Security Analytics module is the Wazuh detection engine. It evaluates indexed events against Wazuh Sigma rules to generate findings and correlates related findings across detectors.

Security Analytics module
=========================

The Security Analytics module is the Wazuh detection engine. It runs in the Wazuh indexer, evaluates indexed events against :doc:`Wazuh Sigma rules </user-manual/wazuh-indexer/wazuh-sigma-rules>` to generate findings, and correlates related findings across detectors. It complements the :doc:`Wazuh normalization engine </user-manual/manager/wazuh-normalization-engine>` on the Wazuh manager. The normalization engine decodes and enriches raw events, and the detection engine decides which of those events represent security activity.

In the Wazuh dashboard, this module appears as **Ruleset management**, its user-facing name.

Detection doesn't happen while the Wazuh manager processes an event. The Wazuh manager first indexes each normalized event in a ``wazuh-events-v5-<CATEGORY>`` data stream. Detectors then run on a schedule, evaluate the events indexed since their previous run, and write a finding for every match to the ``wazuh-findings-v5-<CATEGORY>`` data stream. The module relies on the :doc:`Alerting module </user-manual/wazuh-indexer/modules/alerting>` to schedule and run detectors, and on the :doc:`Content Manager module </user-manual/wazuh-indexer/modules/content-manager>` for rules and detectors.

Detectors
---------

A detector evaluates events against a set of Sigma rules for a specific log category. When creating or updating a detector, the following constraints apply:

+----------------------------+---------------------+--------------------------------------------------------------------------------------------------------------------------------------+
| Constraint                 | Value               | Description                                                                                                                          |
+============================+=====================+======================================================================================================================================+
| Rule space type            | One space type only | A detector can reference either Standard rules or Custom rules. A detector cannot use both rule types simultaneously.                |
+----------------------------+---------------------+--------------------------------------------------------------------------------------------------------------------------------------+
| Maximum rules per detector | 50 by default       | A detector can reference up to 50 Sigma rules. The ``plugins.security_analytics.max_rules_per_detector`` setting changes this limit. |
+----------------------------+---------------------+--------------------------------------------------------------------------------------------------------------------------------------+

.. warning::

   Requests that violate either constraint are rejected with ``400 Bad Request``. Both constraints apply to detector creation and update operations. These constraints don't apply to the standard detectors that the Content Manager creates from Wazuh Cyber Threat Intelligence (CTI) content. A standard detector accepts only a change to ``enabled`` and can't be deleted. Any other change, and any ``DELETE`` request, returns ``400 Bad Request``.

.. _wazuh_indexer_security_analytics_findings:

Findings
--------

A finding is generated when a monitored event matches a Sigma detection rule. The Security Analytics module creates one finding for each matching event.

A raw finding contains references to the matching event and detector, but does not include the event payload or Sigma rule metadata. Raw findings are stored only when ``plugins.alerting.alert_finding_enabled`` is ``true`` (default ``false``). With the default settings, the ``wazuh-findings-v5-*`` indices hold the only copy of each finding. For the same reason, ``GET /_plugins/_security_analytics/findings/_search``, which searches only the raw findings indices, returns no results with the default settings. Query ``wazuh-findings-v5-*`` instead.

To provide a complete alert context in the Wazuh dashboard, the Security Analytics module enriches each raw finding with additional information.

The enriched finding includes:

+-------------------------+-------------------------------------------------------------------------------+
| Enrichment              | Description                                                                   |
+=========================+===============================================================================+
| Triggering event source | Full event document retrieved from the source index.                          |
+-------------------------+-------------------------------------------------------------------------------+
| ``wazuh.rule`` metadata | Rule name, severity level, compliance mappings, and MITRE ATT&CK information. |
+-------------------------+-------------------------------------------------------------------------------+

Enriched findings are stored in indices matching the ``wazuh-findings-v5-<CATEGORY>*`` pattern, where ``<CATEGORY>`` represents the log category associated with the triggering event.

Detection pipeline
------------------

Each detector processes events through the following ordered stages:

#. **Scheduling**: The detector runs at its configured interval.
#. **Rule matching**: The detector matches the events indexed since its previous run against the queries compiled from its Sigma rules.
#. **Finding creation**: The detector creates a raw finding for each event that matches one or more rules.
#. **Enrichment**: The module combines the raw finding with the triggering event and the rule metadata, and writes the result to the findings data stream.
#. **Correlation**: The module evaluates the finding against correlation rules to link it with related findings.

.. thumbnail:: /images/manual/wazuh-indexer/detection-pipeline.png
   :title: Detection pipeline
   :alt: Detection pipeline
   :align: center
   :width: 80%

Detector scheduling
^^^^^^^^^^^^^^^^^^^

The module converts each detector into an Alerting document-level monitor that runs at the detector interval.

Each run evaluates only new events. The monitor records the last sequence number it processed on every shard. On the next run, it evaluates documents from that point to the current end of the shard, and then stores the new position. As a result, each event is evaluated once by each detector.

The interval depends on how the detector is created:

-  **Standard detectors**: The interval that the Wazuh CTI content defines, or the ``plugins.content_manager.security_analytics.detector_interval`` setting when the content doesn't define a valid one. The setting defaults to 2 minutes. See :ref:`Security Analytics integration <wazuh_indexer_content_manager_security_analytics_integration>`.
-  **Custom detectors**: 1 minute by default. You can change the interval in **Detector schedule** when you create or edit the detector.

A finding typically appears in the findings data stream within one detector interval after the event is indexed, plus the enrichment flush interval.

.. note::

   A detector evaluates only events indexed after it starts. Events indexed before you create or enable a detector don't generate findings from that detector.

Rule matching
^^^^^^^^^^^^^

The module parses each Sigma rule and compiles its ``detection`` block into an indexer query. It stores these queries in a query index for the rule log category.

During a run, the monitor uses percolate queries to match each new event against all the stored rule queries at once. Rules with aggregation conditions run as bucket-level monitors instead. To learn how to write the ``detection`` block of a rule, see :doc:`Wazuh Sigma rules </user-manual/wazuh-indexer/wazuh-sigma-rules>`.

Finding enrichment
^^^^^^^^^^^^^^^^^^

For each raw finding, the module retrieves the full triggering event, adds the reference to the source document in ``event.doc_id`` and ``event.index``, and adds the metadata of the matched rule under ``wazuh.rule``. It writes one enriched finding for each matched rule. Each enriched finding has a deterministic document ID derived from the event and the rule, so the Wazuh indexer rejects duplicates. See :ref:`Findings <wazuh_indexer_security_analytics_findings>` for the stored fields.

Enrichment runs asynchronously and doesn't delay the detector run. The module indexes enriched findings in bulk requests. If a bulk request fails with a transient error, the module retries it. Findings that still fail after the retries are dropped and logged at the ``ERROR`` level in the Wazuh indexer log.

Only findings from detectors go through enrichment. Findings from Alerting monitors, including Active Response monitors, do not.

Correlation
^^^^^^^^^^^

After dispatching a finding to enrichment, the security analytics module queues the finding for correlation. The correlation engine evaluates the finding against correlation rules and links it with related findings from other detectors within the ``correlation_time_window`` setting.

Wazuh doesn't ship correlation rules out of the box. The ``auto_correlations_enabled`` setting generates correlations automatically from the MITRE ATT&CK tags of the findings. When the correlation backlog fills up, the module places a write block on the ``wazuh-events-v5-*`` data streams so that it can catch up. It lifts the block when the backlog drops to a lower threshold. The ``correlation.events_backpressure.*`` settings control both thresholds. See the :ref:`Settings reference <wazuh_indexer_security_analytics_settings_reference>` for these settings.

.. _wazuh_indexer_security_analytics_configuration:

Configuration
-------------

The Security Analytics module is configured through settings in ``/etc/wazuh-indexer/opensearch.yml``, all using the ``plugins.security_analytics`` prefix. Almost every setting is dynamic, and you can change it at runtime through the Cluster Settings API.

.. _wazuh_indexer_security_analytics_settings_reference:

Settings reference
^^^^^^^^^^^^^^^^^^

+------------------------------------------------------------+---------+------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| Setting                                                    | Type    | Default    | Description                                                                                                                                               |
+============================================================+=========+============+===========================================================================================================================================================+
| ``alert_finding_enabled``                                  | Boolean | ``false``  | Enables the rollover job for the finding history indices. Rollover does not run until you set it to ``true``.                                             |
+------------------------------------------------------------+---------+------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``alert_finding_max_docs``                                 | Long    | ``1000``   | Deprecated. Maximum document count for a finding history index before rollover. Minimum 0.                                                                |
+------------------------------------------------------------+---------+------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``alert_finding_rollover_period``                          | Time    | ``12h``    | How often the finding history rollover job runs.                                                                                                          |
+------------------------------------------------------------+---------+------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``alert_history_enabled``                                  | Boolean | ``false``  | Enables the rollover job for the alert history indices. Rollover does not run until you set it to ``true``.                                               |
+------------------------------------------------------------+---------+------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``alert_history_max_age``                                  | Time    | ``30d``    | Maximum age of an alert history index before rollover.                                                                                                    |
+------------------------------------------------------------+---------+------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``alert_history_max_docs``                                 | Long    | ``1000``   | Maximum document count for an alert history index before rollover. Minimum 0.                                                                             |
+------------------------------------------------------------+---------+------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``alert_history_retention_period``                         | Time    | ``60d``    | Retention period after which alert history indices are deleted.                                                                                           |
+------------------------------------------------------------+---------+------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``alert_history_rollover_period``                          | Time    | ``12h``    | How often the alert history rollover job runs.                                                                                                            |
+------------------------------------------------------------+---------+------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``auto_correlations_enabled``                              | Boolean | ``false``  | Automatically generate correlation rules from new findings.                                                                                               |
+------------------------------------------------------------+---------+------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``correlation.detector_cache_ttl``                         | Time    | ``5m``     | TTL for the in-memory monitor-id to detector cache. Set to 0s to disable the cache.                                                                       |
+------------------------------------------------------------+---------+------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``correlation.events_backpressure.enabled``                | Boolean | ``true``   | Write-blocks the events indices when the correlation backlog reaches the high watermark, and lifts the block at the low watermark.                        |
+------------------------------------------------------------+---------+------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``correlation.events_backpressure.high_watermark_percent`` | Integer | ``100``    | Backlog level, as a percentage of ``correlation.max_pending_findings``, at which the events indices are write-blocked. Valid range: 1-100.                |
+------------------------------------------------------------+---------+------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``correlation.events_backpressure.low_watermark_percent``  | Integer | ``60``     | Backlog level, as a percentage of ``correlation.max_pending_findings``, at which the write block is lifted. Valid range: 0-99.                            |
+------------------------------------------------------------+---------+------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``correlation.max_in_flight_findings``                     | Integer | ``50``     | Maximum number of correlation pipelines running concurrently. Valid range: 1-1000.                                                                        |
+------------------------------------------------------------+---------+------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``correlation.max_pending_findings``                       | Integer | ``10000``  | Maximum number of findings waiting in the correlation backlog. Valid range: 1-1000000.                                                                    |
+------------------------------------------------------------+---------+------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``correlation.metadata_cache_ttl``                         | Time    | ``5m``     | TTL for the in-memory caches of log-type list and correlation rules by detector type. Set to 0s to disable both caches.                                   |
+------------------------------------------------------------+---------+------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``correlation_history_max_age``                            | Time    | ``30d``    | Maximum age of a correlation history index before rollover.                                                                                               |
+------------------------------------------------------------+---------+------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``correlation_history_max_docs``                           | Long    | ``1000``   | Maximum document count for a correlation history index before rollover. Minimum 0.                                                                        |
+------------------------------------------------------------+---------+------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``correlation_history_retention_period``                   | Time    | ``60d``    | Retention period after which correlation history indices are deleted.                                                                                     |
+------------------------------------------------------------+---------+------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``correlation_history_rollover_period``                    | Time    | ``12h``    | How often the correlation history rollover job runs.                                                                                                      |
+------------------------------------------------------------+---------+------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``correlation_time_window``                                | Time    | ``5m``     | Time window used to group findings into correlations.                                                                                                     |
+------------------------------------------------------------+---------+------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``enable_detectors_with_dedicated_query_indices``          | Boolean | ``true``   | Create dedicated query indices for new detectors.                                                                                                         |
+------------------------------------------------------------+---------+------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``enable_workflow_usage``                                  | Boolean | ``true``   | Use Alerting composite workflows when running detectors.                                                                                                  |
+------------------------------------------------------------+---------+------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``enriched_findings_bulk_size``                            | Integer | ``100``    | Number of enriched findings accumulated before a bulk index request. Valid range: 10-1000.                                                                |
+------------------------------------------------------------+---------+------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``enriched_findings_enrich_batch_size``                    | Integer | ``100``    | Maximum number of findings taken from the queue per in-flight enrichment. Valid range: 1-1000.                                                            |
+------------------------------------------------------------+---------+------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``enriched_findings_flush_interval``                       | Integer | ``5``      | Interval, in seconds, at which pending index requests are flushed regardless of batch size. Valid range: 1-60.                                            |
+------------------------------------------------------------+---------+------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``enriched_findings_index_enabled``                        | Boolean | ``true``   | Toggle the enriched findings pipeline.                                                                                                                    |
+------------------------------------------------------------+---------+------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``enriched_findings_max_in_flight``                        | Integer | ``5``      | Maximum number of concurrent enrichment chains. Valid range: 1-10.                                                                                        |
+------------------------------------------------------------+---------+------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``enriched_findings_max_pending``                          | Integer | ``100000`` | Maximum number of findings waiting for enrichment. Findings past this limit are dropped and don't reach ``wazuh-findings-v5-*``. Valid range: 1-1000000.  |
+------------------------------------------------------------+---------+------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``enriched_findings_max_pending_retries``                  | Integer | ``10000``  | Maximum number of enriched findings waiting to be written again after a failed write. Past this limit, failed writes are dropped. Valid range: 0-1000000. |
+------------------------------------------------------------+---------+------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``enriched_findings_max_retries``                          | Integer | ``5``      | Maximum number of times the write of an enriched finding is retried after a transient failure. ``0`` disables retries. Valid range: 0-20.                 |
+------------------------------------------------------------+---------+------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``enriched_findings_rule_cache_max_size``                  | Integer | ``10000``  | Maximum number of rule metadata entries cached in memory. Static: set it in ``/etc/wazuh-indexer/opensearch.yml``. Minimum 0.                             |
+------------------------------------------------------------+---------+------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``filter_by_backend_roles``                                | Boolean | ``false``  | Restrict access to detectors, rules, and findings based on the requester's backend roles.                                                                 |
+------------------------------------------------------------+---------+------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``finding_history_max_age``                                | Time    | ``30d``    | Maximum age of a finding history index before rollover.                                                                                                   |
+------------------------------------------------------------+---------+------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``finding_history_retention_period``                       | Time    | ``60d``    | Retention period after which finding history indices are deleted.                                                                                         |
+------------------------------------------------------------+---------+------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``index_timeout``                                          | Time    | ``60s``    | Timeout for Security Analytics index operations.                                                                                                          |
+------------------------------------------------------------+---------+------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``mappings.default_schema``                                | String  | ``ecs``    | Field schema that Sigma rule fields map to by default. ``ecs`` is the Elastic Common Schema.                                                              |
+------------------------------------------------------------+---------+------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``max_case_management_bulk_size``                          | Integer | ``10``     | Maximum number of findings one findings update request can change. ``0`` disables the endpoint. Valid range: 0-100.                                       |
+------------------------------------------------------------+---------+------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``max_detectors``                                          | Integer | ``10``     | Maximum number of user-created detectors (Content Manager detectors do not count). Minimum 0.                                                             |
+------------------------------------------------------------+---------+------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``max_rules_per_detector``                                 | Integer | ``50``     | Maximum number of Sigma rules a detector can reference. Detector requests over the limit are rejected with ``400 Bad Request``. Minimum 0.                |
+------------------------------------------------------------+---------+------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+

All settings use the ``plugins.security_analytics`` prefix shown in the examples below.

History indices
^^^^^^^^^^^^^^^

Each history group (alerts, findings, correlations) is managed by an independent rollover job. Alerts and findings use the five controls below. Correlations have no enable toggle, so their rollover and retention always run:

+--------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Control            | Purpose                                                                                                                                                                       |
+====================+===============================================================================================================================================================================+
| Enable toggle      | Turns rollover on or off. Retention runs either way: indices older than the retention period are deleted, and while the toggle is off, this includes the current write index. |
+--------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Rollover period    | How often the rollover job runs.                                                                                                                                              |
+--------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Max age            | Maximum index age before rollover.                                                                                                                                            |
+--------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Max document count | Maximum document count before rollover.                                                                                                                                       |
+--------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Retention period   | Age after which old indices are deleted.                                                                                                                                      |
+--------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

To tune retention for the alert history indices in the ``/etc/wazuh-indexer/opensearch.yml`` file:

.. code-block:: yaml

   plugins.security_analytics.alert_history_enabled: true
   plugins.security_analytics.alert_history_rollover_period: 12h
   plugins.security_analytics.alert_history_max_age: 30d
   plugins.security_analytics.alert_history_max_docs: 1000
   plugins.security_analytics.alert_history_retention_period: 60d

The table below summarizes the Security Analytics history-index settings for alerts, findings, and correlations, highlighting differences in available controls and configuration names:

+-----------------+------------------------------------+-----------------------------------------+------------------------------------------+
| Control         | Alerts                             | Findings                                | Correlations                             |
+=================+====================================+=========================================+==========================================+
| Enable          | ``alert_history_enabled``          | ``alert_finding_enabled``               | Always on                                |
+-----------------+------------------------------------+-----------------------------------------+------------------------------------------+
| Rollover period | ``alert_history_rollover_period``  | ``alert_finding_rollover_period``       | ``correlation_history_rollover_period``  |
+-----------------+------------------------------------+-----------------------------------------+------------------------------------------+
| Max age         | ``alert_history_max_age``          | ``finding_history_max_age``             | ``correlation_history_max_age``          |
+-----------------+------------------------------------+-----------------------------------------+------------------------------------------+
| Max docs        | ``alert_history_max_docs``         | ``alert_finding_max_docs`` (deprecated) | ``correlation_history_max_docs``         |
+-----------------+------------------------------------+-----------------------------------------+------------------------------------------+
| Retention       | ``alert_history_retention_period`` | ``finding_history_retention_period``    | ``correlation_history_retention_period`` |
+-----------------+------------------------------------+-----------------------------------------+------------------------------------------+

Updating a setting at runtime
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

In the ``curl`` examples on this page, replace ``<WAZUH_INDEXER_USERNAME>`` and ``<WAZUH_INDEXER_PASSWORD>`` with the credentials of a Wazuh indexer user that has the permissions the request needs, such as ``admin``. The ``admin`` password is the ``WAZUH_INDEXER_ADMIN_PASSWORD`` value in ``/etc/wazuh-indexer/export/credentials.env`` of a Wazuh indexer node, or in the ``credentials.env`` file of ``wazuh-install-files.tar``.

Almost every Security Analytics setting is dynamic. To change one without restarting the node, use the Cluster Settings API. Replace ``<WAZUH_INDEXER_IP>`` with the IP address of the Wazuh indexer node:

.. code-block:: bash

   curl -sk -u <WAZUH_INDEXER_USERNAME>:<WAZUH_INDEXER_PASSWORD> -X PUT "https://<WAZUH_INDEXER_IP>:9200/_cluster/settings" \
     -H 'Content-Type: application/json' -d'
   {
     "persistent": {
       "plugins.security_analytics.correlation.max_in_flight_findings": 100
     }
   }'

**Output**

.. code-block:: json
   :class: output

   {"acknowledged":true,"persistent":{"plugins":{"security_analytics":{"correlation":{"max_in_flight_findings":"100"}}}},"transient":{}}

Case management
---------------

Case management enables analysts to track and manage the lifecycle of findings generated by the Security Analytics detectors.

By default, findings contain only detection information. Case management extends findings with a ``wazuh.case`` object that supports investigation and triage workflows directly from the Wazuh dashboard.

.. _wazuh_indexer_security_analytics_case_fields:

Case fields
^^^^^^^^^^^

Case information is stored under the ``wazuh.case`` field in enriched findings.

+------------------------------------+-----------------+--------------------------------------------------------------------------+
| Field                              | Type            | Description                                                              |
+====================================+=================+==========================================================================+
| ``wazuh.case.title``               | match_only_text | Case title.                                                              |
+------------------------------------+-----------------+--------------------------------------------------------------------------+
| ``wazuh.case.description``         | match_only_text | Case description.                                                        |
+------------------------------------+-----------------+--------------------------------------------------------------------------+
| ``wazuh.case.status``              | keyword         | Current case status.                                                     |
+------------------------------------+-----------------+--------------------------------------------------------------------------+
| ``wazuh.case.severity``            | keyword         | ``informational``, ``low``, ``medium``, ``high``, or ``critical``.       |
+------------------------------------+-----------------+--------------------------------------------------------------------------+
| ``wazuh.case.priority``            | keyword         | ``low``, ``medium``, ``high``, or ``urgent``.                            |
+------------------------------------+-----------------+--------------------------------------------------------------------------+
| ``wazuh.case.tlp``                 | keyword         | ``TLP:RED``, ``TLP:AMBER``, ``TLP:GREEN``, or ``TLP:CLEAR``.             |
+------------------------------------+-----------------+--------------------------------------------------------------------------+
| ``wazuh.case.tags``                | keyword[]       | Tags used for organization and filtering.                                |
+------------------------------------+-----------------+--------------------------------------------------------------------------+
| ``wazuh.case.comments.comment``    | match_only_text | Text of an analyst comment. ``comments`` is an array of comment objects. |
+------------------------------------+-----------------+--------------------------------------------------------------------------+
| ``wazuh.case.comments.author``     | keyword         | Author of the comment.                                                   |
+------------------------------------+-----------------+--------------------------------------------------------------------------+
| ``wazuh.case.comments.created_at`` | date            | The time when the comment was created.                                   |
+------------------------------------+-----------------+--------------------------------------------------------------------------+
| ``wazuh.case.comments.updated_at`` | date            | The time when the comment was last updated.                              |
+------------------------------------+-----------------+--------------------------------------------------------------------------+
| ``wazuh.case.created_at``          | date            | The time when the case was created.                                      |
+------------------------------------+-----------------+--------------------------------------------------------------------------+
| ``wazuh.case.updated_at``          | date            | The time when the case was last updated.                                 |
+------------------------------------+-----------------+--------------------------------------------------------------------------+
| ``wazuh.case.user.name``           | keyword         | The user who last updated the case.                                      |
+------------------------------------+-----------------+--------------------------------------------------------------------------+

The following case statuses are supported:

+------------------+-----------------------------------------------------------+
| Status           | Description                                               |
+==================+===========================================================+
| ``active``       | Finding requires investigation.                           |
+------------------+-----------------------------------------------------------+
| ``acknowledged`` | The finding has been reviewed and is under investigation. |
+------------------+-----------------------------------------------------------+
| ``completed``    | Investigation has been completed.                         |
+------------------+-----------------------------------------------------------+
| ``error``        | An error occurred during processing.                      |
+------------------+-----------------------------------------------------------+
| ``deleted``      | The case was deleted.                                     |
+------------------+-----------------------------------------------------------+
| ``audit``        | Case update recorded for auditing purposes.               |
+------------------+-----------------------------------------------------------+

Updating findings
^^^^^^^^^^^^^^^^^

You can update case information using the Security Analytics findings update API.

**Request**

.. code-block:: none

   PUT /_plugins/_security_analytics/findings/_update

The request body contains one or more findings to update.

.. code-block:: json

   {
     "findings": [
       {
         "_id": "<FINDING_DOCUMENT_ID>",
         "_index": "<FINDING_INDEX_NAME>",
         "case": {
           "status": "acknowledged",
           "comments": [
             {
               "comment": "Reviewed by SOC analyst",
               "author": "<ANALYST_NAME>"
             }
           ],
           "tags": ["critical", "reviewed"]
         }
       }
     ]
   }

Set ``_index`` to the backing index that stores the finding, as returned in the ``_index`` field of a search hit, for example ``.ds-wazuh-findings-v5-security-000001``. The data stream name, such as ``wazuh-findings-v5-security``, isn't accepted: that finding fails with ``400`` inside a ``207`` response. All fields within the ``case`` object are optional. Updates are applied as partial updates and only the supplied fields are modified. The ``comments`` array replaces the stored comments. To add a comment, send the existing comments with the new one. A request can update up to 10 findings by default, set by ``plugins.security_analytics.max_case_management_bulk_size``. Setting it to ``0`` disables the endpoint. The endpoint stores ``status``, ``severity``, and ``priority`` in lowercase and ``tlp`` in uppercase, so ``"status": "ACKNOWLEDGED"`` is stored as ``acknowledged``. It rejects any other value, and any key in ``case`` that isn't listed in :ref:`Case fields <wazuh_indexer_security_analytics_case_fields>`.

.. note::

   The Wazuh dashboard sets ``created_at``, ``updated_at``, ``user.name``, and the ``author`` and ``created_at`` of each comment. The API stores these fields only when the request includes them.

Response codes
^^^^^^^^^^^^^^

+-------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Status code | Description                                                                                                                                                                                                             |
+=============+=========================================================================================================================================================================================================================+
| ``200``     | Finding updated successfully.                                                                                                                                                                                           |
+-------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``207``     | Partial success. Some findings were updated while others failed, for example because a finding wasn't found or ``_index`` names the data stream instead of its backing index.                                           |
+-------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``400``     | Invalid request, missing required fields, empty findings array, or maximum update limit exceeded, an unknown or invalid ``case`` field, or case management turned off (``max_case_management_bulk_size`` set to ``0``). |
+-------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

Investigation workflow
^^^^^^^^^^^^^^^^^^^^^^

A typical investigation workflow consists of the following stages:

#. A Sigma rule matches an event and creates a finding.
#. An analyst reviews the finding and changes its status to ``acknowledged``.
#. The analyst adds investigation notes and tags to the case.
#. The finding status is updated to ``completed`` when the investigation is finished.

Case management operations are typically performed through the Wazuh dashboard, which automatically manages user attribution and timestamps. In the Wazuh dashboard, go to **Security operations > Case Management** and open the **Cases** tab. You can also open a finding from the **Findings** tab of a module, select its **Case** tab, set **Status**, and click **Create case** or **Update case**.

Querying findings by status
^^^^^^^^^^^^^^^^^^^^^^^^^^^

You can filter findings using the ``wazuh.case.status`` field. Keyword matching is case-sensitive and the update endpoint stores the status in lowercase, so query it in lowercase.

The following example returns all acknowledged findings. Replace ``<WAZUH_INDEXER_IP>`` with the IP address of the Wazuh indexer node.

.. code-block:: console

   curl -k -u <WAZUH_INDEXER_USERNAME>:<WAZUH_INDEXER_PASSWORD> -X GET "https://<WAZUH_INDEXER_IP>:9200/wazuh-findings-v5-*/_search" \
   -H "Content-Type: application/json" \
   -d '{
     "query": {
       "term": {
         "wazuh.case.status": {
           "value": "acknowledged"
         }
       }
     }
   }'
