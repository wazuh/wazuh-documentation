.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: The Setup module prepares and maintains the storage resources required by the Wazuh indexer. Find more information in this section of the documentation.

Setup module
============

The Setup module prepares and maintains the storage resources required by the Wazuh indexer.

During startup, the module on the elected cluster manager node creates or updates the index templates, data streams, ISM policies, and internal indices that Wazuh requires.

The Setup module is installed by default with the Wazuh indexer packages as ``wazuh-indexer-setup``. You can verify that the module is installed by running the following command:

.. code-block:: console

   # /usr/share/wazuh-indexer/bin/opensearch-plugin list | grep "wazuh-indexer-setup"

**Output**

.. code-block:: none
   :class: output

   wazuh-indexer-setup

Initialization process
----------------------

When the Wazuh indexer starts, the Setup module on the elected cluster manager node verifies that all required Wazuh storage resources are available. It creates any missing resources and updates Wazuh-managed index templates to match the version included with the installed Wazuh release.

.. note::

   Manual changes to Wazuh-managed index templates can be overwritten when the Wazuh indexer restarts.

Initialization retry mechanism
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The Setup module retries initialization tasks when temporary failures occur during startup. After an operation fails, the module waits for the configured backoff interval before retrying.

By default, the module retries a failed initialization task once. If the retry also fails, the module stops the initialization process, logs ``Setup initialization failed``, and marks the setup status as ``failed``. The node keeps running with incomplete storage resources. Fix the cause shown in ``/var/log/wazuh-indexer/wazuh-cluster.log`` and restart the Wazuh indexer. You can set the number of retries with the ``plugins.setup.max_retries`` setting and the interval between them with the ``plugins.setup.backoff`` setting, in the ``/etc/wazuh-indexer/opensearch.yml`` file.

Replica configuration
^^^^^^^^^^^^^^^^^^^^^

If ``cluster.default_number_of_replicas`` is set in ``/etc/wazuh-indexer/opensearch.yml``, the Setup module copies it into the persistent cluster settings when the node becomes the cluster manager. It affects only indices that don't set their own replica count. Wazuh indices use ``auto_expand_replicas: 0-1`` instead.

Configuration
-------------

The Setup module settings are configured in the ``/etc/wazuh-indexer/opensearch.yml`` file using the ``plugins.setup`` prefix. Changes take effect after you restart the Wazuh indexer.

+-------------------------------------------+----------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| Setting                                   | Default  | Description                                                                                                                                               |
+===========================================+==========+===========================================================================================================================================================+
| ``plugins.setup.timeout``                 | ``30``   | Timeout, in seconds, for index and search operations. Valid range: 5-120.                                                                                 |
+-------------------------------------------+----------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``plugins.setup.backoff``                 | ``15``   | Delay, in seconds, between initialization retry attempts. Valid range: 5-60.                                                                              |
+-------------------------------------------+----------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``plugins.setup.max_retries``             | ``1``    | Number of times the module retries a failed initialization task before it stops the initialization. ``0`` disables retries. Valid range: 0-10.            |
+-------------------------------------------+----------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``plugins.setup.settings_update.enabled`` | ``true`` | Allows changes through the ``PUT /_plugins/_setup/settings`` endpoint. When ``false``, the endpoint returns ``403`` for every caller, regardless of role. |
+-------------------------------------------+----------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+

.. _wazuh_indexer_setup_customizing_templates:

Customizing index templates and ISM policies
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The ``/etc/wazuh-indexer/wazuh-indexer-setup/setup.yml`` file changes the settings of the Wazuh index templates and replaces default ISM policies. The Setup module reads it each time it initializes the cluster, so its values survive a restart and an upgrade, unlike changes made directly to the templates or policies.

The same directory holds a ``README.md`` file and an editable copy of each default ISM policy, named ``<POLICY_ID>.json``. As installed, ``setup.yml`` changes nothing: every key is commented out, followed by its default value and its valid values.

Each template setting has a key in the format ``templates.<GROUP>.<TEMPLATE>.settings.<SETTING>``, where ``<GROUP>`` is ``streams``, ``states``, or ``content``. The supported settings are ``index.number_of_shards``, ``index.number_of_replicas``, ``index.auto_expand_replicas``, ``index.refresh_interval``, ``index.codec``, and ``index.translog.durability``. ``index.number_of_replicas`` takes effect only when ``index.auto_expand_replicas`` is ``false``. For example, the following keys give every events data stream three primary shards and up to two replicas:

.. code-block:: yaml

   templates.streams.events.settings.index.number_of_shards: 3
   templates.streams.events.settings.index.auto_expand_replicas: "0-2"

A new value applies to indices created after the change. A data stream takes it at its next rollover. To change the number of primary shards on a cluster, see :doc:`Shards and replicas </user-manual/wazuh-indexer-cluster/cluster-management>` in the Wazuh indexer cluster documentation.

To replace a default ISM policy, edit its ``<POLICY_ID>.json`` file, set ``last_updated_time`` to the current time in milliseconds, and set ``policies.<POLICY_ID>.custom: true`` in ``setup.yml``. The policy keeps its ID, and indices created after the change, including the backing indices of the next rollover, run the edited policy. Existing indices keep the policy version they run. To move them to the new version, see :ref:`Applying a new policy version to existing indices <wazuh_indexer_indices_applying_new_policy_version>`. To restore the default policy, set the switch back to ``false``.

To apply a change, perform the following steps:

#. Remove the ``#`` in front of each key you change and set its value. Set each key only once. A key that appears twice stops the initialization.

#. On a multi-node cluster, copy the same ``setup.yml`` and policy files to every cluster manager-eligible Wazuh indexer node.

#. Restart the Wazuh indexer. On a multi-node cluster, restart the cluster manager-eligible nodes one at a time, and restart the elected cluster manager last.

   .. code-block:: console

      # systemctl restart wazuh-indexer

#. Check that the Setup module applied the file. The Wazuh indexer log shows one line for each overridden setting and each replaced policy:

   .. code-block:: console

      # grep -E "Setup configuration file|Index template setting override|is replaced by the policy" /var/log/wazuh-indexer/wazuh-cluster.log

If the file has an error, such as invalid YAML, an unknown key, or a value out of range, the Setup module stops the initialization, marks the setup status as failed, and logs the key or the file in ``/var/log/wazuh-indexer/wazuh-cluster.log``. Fix the file and restart the Wazuh indexer.

API reference
-------------

The Setup module exposes REST API endpoints under ``/_plugins/_setup/``.

.. note::

   All API requests require authentication.

.. _wazuh_indexer_setup_update_settings:

Update settings
^^^^^^^^^^^^^^^

The Wazuh indexer stores the values set with this API in the ``.wazuh-settings`` index. Currently, the Wazuh indexer API supports the ``engine.index_raw_events`` setting, which controls whether raw events are indexed into the ``wazuh-events-raw-v5`` data stream. The default value is ``false``, so Wazuh does not index raw events until you enable the setting. The Wazuh manager applies a new value at its next synchronization of remote settings, up to 2 minutes later by default. Raw event indexing starts with the events received after that synchronization. Indexed raw events are deleted as described in :doc:`Event template retention </user-manual/wazuh-indexer/index-templates-reference>`. To read the current value, query the ``.wazuh-settings`` index:

**Request**

.. code-block:: none

   GET /.wazuh-settings/_search?filter_path=hits.hits._source&pretty

**Response**

.. code-block:: json
   :class: output
   :emphasize-lines: 7

   {
     "hits": {
       "hits": [
         {
           "_source": {
             "engine": {
               "index_raw_events": false
             }
           }
         }
       ]
     }
   }

Update the setting using the following request.

**Request**

.. code-block:: none

   PUT /_plugins/_setup/settings

**Request body:**

.. code-block:: json

   {
     "engine": {
       "index_raw_events": true
     }
   }

Where:

+-----------------------------+----------+--------------------------------------------------------------------------------------------------+
| Field                       | Required | Description                                                                                      |
+=============================+==========+==================================================================================================+
| ``engine``                  | Yes      | Engine configuration object.                                                                     |
+-----------------------------+----------+--------------------------------------------------------------------------------------------------+
| ``engine.index_raw_events`` | Yes      | Enables (``true``) or disables (``false``) the indexing of raw events. The default is ``false``. |
+-----------------------------+----------+--------------------------------------------------------------------------------------------------+

**Example**

Replace ``<WAZUH_INDEXER_IP>`` with the IP address of the Wazuh indexer node and ``<WAZUH_INDEXER_USERNAME>:<WAZUH_INDEXER_PASSWORD>`` with your Wazuh indexer username and password.

.. code-block:: console
   :emphasize-lines: 1,2

   curl -sk -u <WAZUH_INDEXER_USERNAME>:<WAZUH_INDEXER_PASSWORD>  -X PUT \
   "https://<WAZUH_INDEXER_IP>:9200/_plugins/_setup/settings" \
   -H 'Content-Type: application/json' \
   -d '{
     "engine": {
       "index_raw_events": true
     }
   }'

**Responses**

.. code-block:: json
   :class: output

   // Success
   { "message": "Settings updated successfully.", "status": 200 }

   // Missing field
   { "message": "Missing required field: 'engine.index_raw_events'.", "status": 400 }

   // Invalid type
   { "message": "Field 'engine.index_raw_events' must be of type boolean.", "status": 400 }

   // Settings updates disabled
   { "message": "Setup settings updates are disabled on this deployment.", "status": 403 }

The status codes in the responses have the following meanings:

+---------+-------------------------------------------------------------------------------------------------------------+
| Code    | Description                                                                                                 |
+=========+=============================================================================================================+
| ``200`` | Settings updated successfully.                                                                              |
+---------+-------------------------------------------------------------------------------------------------------------+
| ``400`` | Invalid request body, missing required fields, or invalid field type.                                       |
+---------+-------------------------------------------------------------------------------------------------------------+
| ``403`` | Settings updates are disabled on this node, because ``plugins.setup.settings_update.enabled`` is ``false``. |
+---------+-------------------------------------------------------------------------------------------------------------+
| ``500`` | Internal server error.                                                                                      |
+---------+-------------------------------------------------------------------------------------------------------------+

.. _wazuh_indexer_setup_ai_assistant_sessions:

AI assistant sessions
^^^^^^^^^^^^^^^^^^^^^

The Wazuh dashboard stores AI assistant conversations in the ``wazuh-ai-assistant-sessions`` data stream. It requires the ``plugin:wazuh/ai_assistant/session/write`` cluster permission, which the ``wazuh_ai_assistant`` role grants to every user. The Wazuh indexer sets the session owner from the authenticated user and ignores a ``user`` value in the request body.

.. _wazuh_indexer_setup_ai_assistant_admin_api:

AI assistant administrative API
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The AI assistant providers configuration, assistant-wide settings, and field policy are stored in the hidden ``.wazuh-internal-state``. Reading them requires the ``plugin:wazuh/ai_assistant/settings/read`` cluster permission, and changing them requires ``plugin:wazuh/ai_assistant/settings/write``. Only the ``all_access`` role holds these permissions by default.
