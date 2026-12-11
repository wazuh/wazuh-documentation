.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: The Wazuh indexer stores data using data streams and stateful indices. Find more information in this section of the documentation.

Wazuh indices
=============

The Wazuh indexer stores data using :ref:`data streams <wazuh_indexer_indices_data_streams>` and :ref:`stateful indices <wazuh_indexer_indices_stateful_indices>`.

Data streams handle continuously generated, time-based data such as events, findings, active response requests, and operational metrics. Each data stream writes to a sequence of backing indices, which Wazuh rolls over and retains according to its lifecycle policy.

Stateful indices store the latest known state of monitored endpoints, including inventory, vulnerability, and security-configuration assessment data.

.. _wazuh_indexer_indices_data_streams:

Data streams
------------

Wazuh writes data to the stream name while managing the underlying backing indices automatically. Backing indices are the individual indices that sit behind a data stream and hold its actual data.

Each data stream is associated with an index template that defines its mappings and settings and applies its rollover and retention policy.

The following table lists the Wazuh data streams and the type of information each stores:

+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
| Data stream                      | Description                                                                                                                                  |
+==================================+==============================================================================================================================================+
| ``wazuh-events-raw-v5``          | Stores incoming events before processing and normalization, when raw event indexing is enabled. Raw event indexing is disabled by default.   |
+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
| ``wazuh-events-v5-<CATEGORY>``   | Stores normalized and categorized events using the Wazuh Common Schema (WCS).                                                                |
+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
| ``wazuh-events-v5-unclassified`` | Stores events that could not be assigned to a category.                                                                                      |
+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
| ``wazuh-findings-v5-<CATEGORY>`` | Stores findings generated when Security Analytics detectors match Sigma rules.                                                               |
+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
| ``wazuh-active-responses``       | Stores active response execution requests.                                                                                                   |
+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
| ``wazuh-metrics-agents``         | Stores operational metrics for monitored endpoints.                                                                                          |
+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
| ``wazuh-metrics-comms-v4``       | Stores Wazuh manager communication and performance metrics for the legacy communication protocol, which Wazuh agents earlier than 5.0.0 use. |
+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
| ``wazuh-metrics-normalization``  | Stores metrics about how the Wazuh manager normalizes (decodes) events.                                                                      |
+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
| ``wazuh-ai-assistant-sessions``  | Stores the conversations users have with the AI assistant.                                                                                   |
+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
| ``security-auditlogs``           | Stores the security plugin's audit events, such as failed logins, denied requests, and changes to the security configuration.                |
+----------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+

.. _wazuh_indexer_indices_event_data_streams:

Event data streams
^^^^^^^^^^^^^^^^^^

The Wazuh manager normalizes each event to the Wazuh Common Schema (WCS) and sends it to the data stream of its category, wazuh-events-v5-<CATEGORY>. Events that no integration classifies go to wazuh-events-v5-unclassified when unclassified event indexing is on for the space. Raw event indexing keeps a copy of each original event in wazuh-events-raw-v5. It is off by default. To turn it on, see :ref:`Update settings <wazuh_indexer_setup_update_settings>`.

Findings data streams
^^^^^^^^^^^^^^^^^^^^^

The Security Analytics module stores detector findings in category-specific findings data streams.

A finding is generated when an event matches a Sigma detection rule. Each finding contains the detection result, the triggering event, rule metadata, and investigation information such as case status, analyst comments, and tags. Findings are stored using the ``wazuh-findings-v5-<CATEGORY>`` index pattern.

Active response data stream
^^^^^^^^^^^^^^^^^^^^^^^^^^^

When an Active Response monitor matches an event, it writes a response request to the ``wazuh-active-responses`` data stream. The Wazuh manager reads each request and sends the action to the targeted Wazuh agents.

.. _wazuh_indexer_indices_stateful_indices:

Stateful indices
----------------

Stateful indices store information that changes over time and reflects the current state of monitored endpoints. The ``wazuh-states-*`` indices hold Wazuh global state data, which is collected from all monitored endpoints and gives a consolidated view of their current state.

The following stateful indices are available:

+-----------------------------------------------+-----------------------------------------------------------------+
| Index pattern                                 | Description                                                     |
+===============================================+=================================================================+
| ``wazuh-agent-config``                        | Latest configuration that each Wazuh agent reports, per module. |
+-----------------------------------------------+-----------------------------------------------------------------+
| ``wazuh-agent-stats``                         | Latest statistics that each Wazuh agent reports, per module.    |
+-----------------------------------------------+-----------------------------------------------------------------+
| ``wazuh-states-sca``                          | Security Configuration Assessment results.                      |
+-----------------------------------------------+-----------------------------------------------------------------+
| ``wazuh-states-fim-files``                    | File Integrity Monitoring file metadata.                        |
+-----------------------------------------------+-----------------------------------------------------------------+
| ``wazuh-states-fim-registry-keys``            | Monitored Windows registry keys.                                |
+-----------------------------------------------+-----------------------------------------------------------------+
| ``wazuh-states-fim-registry-values``          | Monitored Windows registry values.                              |
+-----------------------------------------------+-----------------------------------------------------------------+
| ``wazuh-states-vulnerabilities``              | Vulnerability assessment results.                               |
+-----------------------------------------------+-----------------------------------------------------------------+
| ``wazuh-states-inventory-users``              | User account inventory.                                         |
+-----------------------------------------------+-----------------------------------------------------------------+
| ``wazuh-states-inventory-groups``             | Local group inventory.                                          |
+-----------------------------------------------+-----------------------------------------------------------------+
| ``wazuh-states-inventory-packages``           | Installed software inventory.                                   |
+-----------------------------------------------+-----------------------------------------------------------------+
| ``wazuh-states-inventory-processes``          | Running process inventory.                                      |
+-----------------------------------------------+-----------------------------------------------------------------+
| ``wazuh-states-inventory-services``           | Service inventory.                                              |
+-----------------------------------------------+-----------------------------------------------------------------+
| ``wazuh-states-inventory-ports``              | Open port inventory.                                            |
+-----------------------------------------------+-----------------------------------------------------------------+
| ``wazuh-states-inventory-networks``           | Network address inventory.                                      |
+-----------------------------------------------+-----------------------------------------------------------------+
| ``wazuh-states-inventory-interfaces``         | Network interface information.                                  |
+-----------------------------------------------+-----------------------------------------------------------------+
| ``wazuh-states-inventory-protocols``          | Routing and protocol information.                               |
+-----------------------------------------------+-----------------------------------------------------------------+
| ``wazuh-states-inventory-hardware``           | Hardware inventory.                                             |
+-----------------------------------------------+-----------------------------------------------------------------+
| ``wazuh-states-inventory-system``             | Operating system and host information.                          |
+-----------------------------------------------+-----------------------------------------------------------------+
| ``wazuh-states-inventory-hotfixes``           | Installed updates and hotfixes.                                 |
+-----------------------------------------------+-----------------------------------------------------------------+
| ``wazuh-states-inventory-browser-extensions`` | Browser extension inventory.                                    |
+-----------------------------------------------+-----------------------------------------------------------------+

Content Manager indices
-----------------------

The Content Manager module stores detection content and threat intelligence data in the following indices:

+-------------------------------------------+-----------------------------------------------------------------------------------+
| Index                                     | Description                                                                       |
+===========================================+===================================================================================+
| ``wazuh-threatintel-rules``               | Sigma rules, both from the Wazuh CTI and user-created, for every space.           |
+-------------------------------------------+-----------------------------------------------------------------------------------+
| ``wazuh-threatintel-decoders``            | Decoders.                                                                         |
+-------------------------------------------+-----------------------------------------------------------------------------------+
| ``wazuh-threatintel-integrations``        | Integrations.                                                                     |
+-------------------------------------------+-----------------------------------------------------------------------------------+
| ``wazuh-threatintel-kvdbs``               | Key-value databases (KVDBs).                                                      |
+-------------------------------------------+-----------------------------------------------------------------------------------+
| ``wazuh-threatintel-policies``            | Routing policies.                                                                 |
+-------------------------------------------+-----------------------------------------------------------------------------------+
| ``wazuh-threatintel-filters``             | Wazuh normalization engine filters. A filter runs before decoding                 |
|                                           | (``pre-filter``) or before output (``post-filter``) and can mark events as        |
|                                           | discarded.                                                                        |
+-------------------------------------------+-----------------------------------------------------------------------------------+
| ``wazuh-threatintel-enrichments``         | Indicators of Compromise (IoC).                                                   |
+-------------------------------------------+-----------------------------------------------------------------------------------+
| ``.wazuh-threatintel-vulnerabilities``    | Common Vulnerabilities and Exposures (CVE) data from the Wazuh CTI. Hidden index. |
+-------------------------------------------+-----------------------------------------------------------------------------------+
| ``.wazuh-cti-consumers``                  | Synchronization state of each CTI consumer.                                       |
+-------------------------------------------+-----------------------------------------------------------------------------------+
| ``.wazuh-settings``                       | Settings stored with the Wazuh indexer API.                                       |
+-------------------------------------------+-----------------------------------------------------------------------------------+
| ``.wazuh-setup-status``                   | Readiness marker of the Setup module.                                             |
+-------------------------------------------+-----------------------------------------------------------------------------------+
| ``.opendistro-ism-config``                | ISM policies and their state.                                                     |
+-------------------------------------------+-----------------------------------------------------------------------------------+
| ``.wazuh-internal-state``                 | Hidden AI Assistant settings and plugin state.                                    |
+-------------------------------------------+-----------------------------------------------------------------------------------+
| ``.wazuh-content-manager-jobs``           | Job Scheduler metadata of the synchronization and telemetry jobs.                 |
+-------------------------------------------+-----------------------------------------------------------------------------------+
| ``.wazuh-content-manager-resource-locks`` | Short-lived locks for the resource-limit check.                                   |
+-------------------------------------------+-----------------------------------------------------------------------------------+

.. _wazuh_indexer_indices_data_stream_lifecycle:

Data stream lifecycle
---------------------

Wazuh automatically manages data stream growth through rollover and retention policies. A rollover occurs when the active backing index reaches a configured size or document count threshold. After rollover, new documents are written to a new backing index while existing data remains searchable.

Each lifecycle policy also sets a minimum age for deletion. Wazuh deletes a backing index only after the data stream rolls over to a new one. The minimum age for deletion counts from that rollover, not from the creation of the index. The exception is the AI assistant sessions and security audit log policies, which also roll over by age and count it from the creation of the index.

The following table lists the default ISM policies, the data streams they manage, their rollover conditions, and their minimum ages for deletion.

+------------------------------------+---------------------------------+------------------------------------------+----------------------------+
| ISM policy                         | Data stream                     | Rollover                                 | Minimum age for deletion   |
+====================================+=================================+==========================================+============================+
| ``stream-raw-events-policy``       | ``wazuh-events-raw-v5``         | 20 GB or 200 million documents           | 4 hours after the rollover |
+------------------------------------+---------------------------------+------------------------------------------+----------------------------+
| ``stream-events-policy``           | ``wazuh-events-v5-*``           | 20 GB or 200 million documents           | 1 hour after the rollover  |
+------------------------------------+---------------------------------+------------------------------------------+----------------------------+
| ``stream-findings-policy``         | ``wazuh-findings-v5-*``         | 20 GB or 200 million documents           | 90 days after the rollover |
+------------------------------------+---------------------------------+------------------------------------------+----------------------------+
| ``stream-active-responses-policy`` | ``wazuh-active-responses``      | 20 GB or 200 million documents           | 3 days after the rollover  |
+------------------------------------+---------------------------------+------------------------------------------+----------------------------+
| ``stream-metrics-policy``          | ``wazuh-metrics-*``             | 20 GB or 200 million documents           | 30 days after the rollover |
+------------------------------------+---------------------------------+------------------------------------------+----------------------------+
| ``ai-assistant-sessions-policy``   | ``wazuh-ai-assistant-sessions`` | 1 day, 20 GB, or 200 million documents   | 7 days after the creation  |
+------------------------------------+---------------------------------+------------------------------------------+----------------------------+
| ``security-auditlogs-policy``      | ``security-auditlogs``          | 30 days, 20 GB, or 200 million documents | 90 days after the creation |
+------------------------------------+---------------------------------+------------------------------------------+----------------------------+

The minimum age for deletion is a floor, not a ceiling. The Wazuh indexer deletes a backing index only after the data stream rolls over, so an event is kept for the time its backing index takes to roll over, plus the minimum age for deletion. The time to roll over is at most the time the data stream takes to fill 20 GB per primary shard.

-  At high ingest rates, shards fill quickly and retention is about the minimum age for deletion. Plan disk space for this case: each active events category keeps about one hour of its ingest, plus up to 40 GB for the write index and the rounding up to whole indices, doubled when a replica is allocated.
-  At low ingest rates, the data stream may never reach a rollover limit. The write index then stays in the ``hot`` state and is never deleted, so the data is kept indefinitely.

For this reason, the minimum ages for deletion can't be used as privacy or compliance statements. To delete data after a fixed time, add an age condition to the rollover in a custom policy. See :ref:`Creating a custom retention policy <wazuh_indexer_indices_creating_custom_retention_policy>`. The AI assistant sessions and security audit log policies already include one.

To check whether a backing index has rolled over, run the following in **Dev Tools**:

.. code-block:: none

   GET _plugins/_ism/explain/<INDEX_NAME>

A response with ``"step": {"name": "attempt_rollover", "step_status": "condition_not_met"}`` and ``"rolled_over": false`` means the index hasn't met a rollover condition and isn't eligible for deletion yet.

The following diagram illustrates the lifecycle of a data stream.

.. thumbnail:: /images/manual/wazuh-indexer/data-stream-lifecycle.png
   :title: Data stream lifecycle
   :alt: Data stream lifecycle
   :align: center
   :width: 80%

.. note::

   Data stream rollover and retention are managed automatically through :ref:`Index State Management (ISM) <index_state_management>` policies. Don't edit the default policies. To change retention, see :ref:`Managing data retention <wazuh_indexer_indices_managing_data_retention>`.


.. _wazuh_indexer_indices_managing_data_retention:

Managing data retention
-----------------------

The Wazuh indexer ships default ISM policies that control the retention of its data streams. This section explains how to replace them with a custom policy, and how policy changes reach existing indices.

Default ISM policies
^^^^^^^^^^^^^^^^^^^^

The seven policies in the Data stream lifecycle table are Wazuh's default ISM policies. The Wazuh indexer writes them again every time it starts, including after an upgrade, so that each release can deliver updated policies. This replaces any change made to a default policy, whether through the Wazuh dashboard or the ISM API. The Wazuh indexer rewrites them a minute or two after it starts. Until then, an edit to a default policy survives the restart. To keep your own version of a default policy under the same ID instead, use a policy file, as described in :ref:`Customizing index templates and ISM policies <wazuh_indexer_setup_customizing_templates>`.

.. _wazuh_indexer_indices_creating_custom_retention_policy:

Creating a custom retention policy
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

ISM can't clone a policy, so a custom policy starts as a copy of the default one. Before you shorten retention, consider the following trade-offs:

-  Rolling over daily on a low-volume deployment creates many small backing indices. Each one adds its own shard overhead.
-  The Wazuh indexer deletes findings at the age you choose. This includes existing data, which a low-volume deployment might otherwise keep for months in a single shard, once you move existing indices to the new policy.

Follow the steps below to create a custom retention policy.

#. In the Wazuh dashboard, go to **Indexer management** > **Index Management** > **State management policies**.
#. Click the default policy that manages the indices you want to clone, click **Edit**, select **JSON editor**, and click **Continue**.
#. Copy the full JSON content, then click **Cancel** without saving.
#. On **State management policies**, click **Create policy**, select **JSON editor**, and click **Continue**.
#. Enter an ID for the custom policy in **Policy ID**.
#. Replace the content of the editor with the JSON you copied in step 3.
#. Inside the ``policy`` object, delete the ``policy_id``, ``last_updated_time``, ``schema_version``, and ``error_notification`` fields.
#. Make the following changes:

   -  Set ``description`` to a descriptive message for the policy. For example, ``Custom findings policy: deletes findings 30 days after their backing index is created.``
   -  In the ``rollover`` action of the first state, add ``"min_index_age": "<ROLLOVER_AGE>"``. Replace ``<ROLLOVER_AGE>`` with the age at which the write index rolls over, for example ``1d``. This makes the write index roll over daily, so it becomes eligible for deletion even if it never fills a shard. Keep this value shorter than the retention age.
   -  In the transition to the delete state, replace the ``min_rollover_age`` condition with ``"min_index_age": "<RETENTION_AGE>"`` inside ``conditions``. This is the deletion age. ISM measures it from the index creation date. A transition takes a single condition. Replace ``<RETENTION_AGE>`` with the age at which the Wazuh indexer deletes an index, for example ``30d``.
   -  In ``ism_template``, set ``"priority": 1``. This makes ISM attach new backing indices to this policy instead of the default policy, which uses priority ``0``.

#. Click **Create**. New findings matching the ISM policy now use the custom policy.

The ``ism_template`` applies only to indices created after you store the policy, so existing indices keep their current policy until you change it. Follow the steps below to move the existing indices to the new policy.

10. Go to **Indexer management** > **Index Management** > **Policy managed indexes** and click **Change policy**.
#. Under **Choose managed indices**, type the backing index pattern of the data streams, for example ``.ds-wazuh-findings-v5-*``. Select the wildcard entry that appears at the top of the list.
#. Under **Choose new policy**, select the custom policy and click **Change**.

Wait for the change to apply, then verify it. The change is asynchronous. It takes two ISM runs, which happen every 5 minutes by default. After the first run, the index shows the new policy and reports ``Attempting to change policy to <POLICY_ID>``. The switch completes on the following run. Allow 10 to 15 minutes for the change to complete. The following steps show how to verify the changes.

#. Go to **Indexer management** > **Index Management** > **Policy managed indexes**.
#. Turn on **Show data stream indexes** to list the ``.ds-`` backing indices.
#. Check that every targeted index shows the custom policy and no longer reports the pending change.

The ``index.plugins.index_state_management.policy_id`` setting of the indices still shows the default policy because the index template sets it. The policy shown on **Policy managed indexes** is the policy that ISM runs.

.. warning::

   Don't restart the Wazuh indexer until every index has switched to the new policy. If an ISM run is interrupted during the switch, the index can end in a failed state and stop being managed. See :ref:`Recovering indices in a failed state <wazuh_indexer_indices_recovering_failed_indices>`.

Restoring the default retention policy
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

To restore the default retention, perform the following steps:

#. Repeat steps 10-12 of :ref:`Creating a custom retention policy <wazuh_indexer_indices_creating_custom_retention_policy>`, selecting the default policy as the new policy.
#. Wait for the change to apply and verify it as described above.
#. Go to **Indexer management** > **Index Management** > **State management policies**, select the custom policy, and click **Delete**.

.. _wazuh_indexer_indices_recovering_failed_indices:

Recovering indices in a failed state
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

An index can end in a failed state if its ISM run is interrupted, for example by a Wazuh indexer restart while the index switches to a new policy. ISM stops managing an index in this state. To recover it, remove its policy and add the policy again. Follow the steps below to find the indices in a failed state and repair them.

#. Go to **Indexer management** > **Index Management** > **Policy managed indexes** and turn on **Show data stream indexes**.
#. Look for indices with a failed status. The info column shows the reason.
#. Remove the policy from each failed index. On **Policy managed indexes**, select the index and click **Remove policy**. Click **Remove** to confirm.
#. Go to **Indexer management** > **Index Management** > **Indexes** and turn on **Show data stream indexes**.
#. Select the index and click **Actions** > **Apply policy**.
#. Select the policy the index must run and click **Apply**.

.. _wazuh_indexer_indices_applying_new_policy_version:

Applying a new policy version to existing indices
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Each managed index runs its own copy of the policy, taken when ISM attached the index to the policy. Storing a new version of a policy, whether through an edit, a restart, or an upgrade, doesn't change the copy that existing indices run. Only backing indices created afterwards use the new version. To apply a new version to existing indices, change their policy to the same policy ID.

This also applies after an upgrade. If a release ships a new version of a default policy, existing backing indices keep running the previous version. On a low-volume deployment, the write index might never roll over, so it can run the previous version indefinitely.

Check which version each index runs. **Policy managed indexes** show the stored policy, not the copy each index runs.

#. Go to **Indexer management** > **Dev Tools**.
#. Run the following request and note the value of ``policy.last_updated_time``:

   .. code-block:: none

      GET _plugins/_ism/policies/<POLICY_ID>

#. Run the following request and check ``policy.last_updated_time`` for each index:

   .. code-block:: none

      GET _plugins/_ism/explain/<INDEX_PATTERN>?show_policy=true

   Where:

   -  ``<POLICY_ID>`` is the ID of the policy you want to apply again.
   -  ``<INDEX_PATTERN>`` is the pattern that matches the backing indices the policy manages. Backing indices of a data stream start with ``.ds-``.

   An index with an older value than the stored policy runs an older version.

   .. note::

      Don't compare ``_seq_no`` values. Every restart rewrites the default policies and increases their ``_seq_no``, even when their content doesn't change.

#. Move the existing indices to the current version. Follow steps 10-12 of :ref:`Creating a custom retention policy <wazuh_indexer_indices_creating_custom_retention_policy>`, selecting the same policy as the new policy.
#. Verify the switch as described in :ref:`Creating a custom retention policy <wazuh_indexer_indices_creating_custom_retention_policy>`.

.. _wazuh_indexer_indices_change_retention:

Change the minimum age for deletion
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. warning::

   Don't edit the default policies. Wazuh rewrites them when the Wazuh indexer cluster restarts or is upgraded.

Run the following steps on a Wazuh indexer node to create custom retention policies for events and findings. Replace ``<MINIMUM_AGE>`` with the minimum age for deletion, for example ``365d``. The commands use ``jq``. Install it first if the node doesn't have it, for example with ``apt install jq`` or ``yum install jq``.

#. Copy the default events policy. In the copy, set the minimum age for deletion to ``<MINIMUM_AGE>`` and the template priority to 1, so that new event indices use it:

   .. code-block:: bash
      :emphasize-lines: 1,5,6

      curl -sk -u <WAZUH_INDEXER_USERNAME>:<WAZUH_INDEXER_PASSWORD> \
        'https://localhost:9200/_plugins/_ism/policies/stream-events-policy' \
        | jq '{policy: (.policy
            | del(.policy_id, .last_updated_time, .schema_version, .error_notification)
            | .description = "Custom events policy: keeps events for at least <MINIMUM_AGE>."
            | .states[0].transitions[0].conditions.min_rollover_age = "<MINIMUM_AGE>"
            | .ism_template[].priority = 1)}' > custom-events-policy.json

#. Store the copy as ``custom-events-policy``:

   .. code-block:: console
      :emphasize-lines: 1

      # curl -sk -u <WAZUH_INDEXER_USERNAME>:<WAZUH_INDEXER_PASSWORD> -X PUT \
        'https://localhost:9200/_plugins/_ism/policies/custom-events-policy' \
        -H 'Content-Type: application/json' -d @custom-events-policy.json

#. Move the existing events indices to ``custom-events-policy``:

   .. code-block:: console
      :emphasize-lines: 1

      # curl -sk -u <WAZUH_INDEXER_USERNAME>:<WAZUH_INDEXER_PASSWORD> -X POST \
        'https://localhost:9200/_plugins/_ism/change_policy/.ds-wazuh-events-v5-*' \
        -H 'Content-Type: application/json' -d '{"policy_id": "custom-events-policy"}'

#. Check that every events index uses ``custom-events-policy``. The change applies at the next ISM run, every 5 minutes by default, and can take two runs or more. Don't restart the Wazuh indexer cluster until every index shows ``custom-events-policy`` and a step name:

   .. code-block:: console
      :emphasize-lines: 1

      # curl -sk -u <WAZUH_INDEXER_USERNAME>:<WAZUH_INDEXER_PASSWORD> \
        'https://localhost:9200/_plugins/_ism/explain/.ds-wazuh-events-v5-*' \
        | jq -r 'to_entries[] | select(.value | type == "object") | [.key, .value.policy_id, (.value.step.name // "pending")] | @tsv'

#. Repeat steps 1 to 4 for findings. In the commands, replace ``stream-events-policy`` with ``stream-findings-policy``, ``custom-events-policy`` with ``custom-findings-policy``, including the ``custom-events-policy.json`` file name, and ``.ds-wazuh-events-v5-*`` with ``.ds-wazuh-findings-v5-*``. You can also change the policy description to mention findings.

.. _wazuh_indexer_indices_enabling_unclassified_events_storage:

Enabling unclassified events storage
------------------------------------

Events that cannot be decoded or classified are stored in the ``wazuh-events-v5-unclassified`` index when unclassified event indexing is enabled for the relevant space.

Unclassified event indexing is configured per space, and it applies only to the events that the space processes. Agent events that no integration of the Wazuh ruleset classifies are processed by the Standard space, so enable the setting in the Standard space to store them. To store unclassified events that your own content processes, enable it in the Draft space and promote it to the Custom space. Follow the steps below to enable the storage of unclassified events:

#. Navigate to **Ruleset management** > **Overview**, select the space you want to enable unclassified events for, click the **Space actions** drop-down menu, and select **Edit**:

   .. thumbnail:: /images/manual/wazuh-indexer/security-analytics-edit-space.png
      :title: Edit a Security Analytics space
      :alt: Edit a Security Analytics space
      :align: center
      :width: 80%

#. Toggle on **Index unclassified events**, and click **Save**:

   .. thumbnail:: /images/manual/wazuh-indexer/enable-unclassified-events-toggle.png
      :title: Enable Index unclassified events
      :alt: Enable Index unclassified events
      :align: center
      :width: 80%

If you edited the Draft space, promote the change to apply it. Click **Space actions** > **Promote**, review the changes on the **Promote** page, and click **Promote**. In the confirmation dialog, type ``promote`` and click **Promote**. Then select the **Test** space and promote again the same way, so that the change reaches the **Custom** space. The **Standard** space can't be promoted, so changes to it are saved directly.
