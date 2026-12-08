.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to manage and monitor the Wazuh indexer cluster from the Wazuh dashboard console or the Wazuh indexer API, and how to interpret the outputs.

Cluster management
==================

You can manage and monitor the Wazuh indexer cluster in two ways: from the Wazuh dashboard console or with the Wazuh indexer API from the command line.

-  **Wazuh dashboard console:** In the Wazuh dashboard, open the menu and go to **Indexer management** > **Dev Tools**. Paste the request and click **Send request**, the play icon. The console uses your dashboard session, so you don't log in again.

-  **Wazuh indexer API:** Run the curl commands from any Wazuh indexer node or the Wazuh manager node. Replace ``<INDEXER_USERNAME>`` and ``<INDEXER_PASSWORD>`` with the Wazuh indexer credentials. Replace ``<WAZUH_INDEXER_IP>`` with the IP address or FQDN of any Wazuh indexer node, and ``<REMOVED_WAZUH_INDEXER_IP>`` with the IP address of the node you are decommissioning.

+-----------------------------------------------------------------+-------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Action                                                          | Wazuh dashboard console                                                       | Wazuh indexer API                                                                                                                                                                                                                              |
+=================================================================+===============================================================================+================================================================================================================================================================================================================================================+
| Verify the node and check the cluster name and version          | ``GET /``                                                                     | ``curl -k -u <INDEXER_USERNAME>:<INDEXER_PASSWORD> https://<WAZUH_INDEXER_IP>:9200``                                                                                                                                                           |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Check the cluster health                                        | ``GET _cluster/health?pretty``                                                | ``curl -k -u <INDEXER_USERNAME>:<INDEXER_PASSWORD> https://<WAZUH_INDEXER_IP>:9200/_cluster/health?pretty``                                                                                                                                    |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| List the cluster nodes and identify the elected cluster manager | ``GET _cat/nodes?v``                                                          | ``curl -k -u <INDEXER_USERNAME>:<INDEXER_PASSWORD> https://<WAZUH_INDEXER_IP>:9200/_cat/nodes?v``                                                                                                                                              |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| List the Wazuh indices                                          | ``GET _cat/indices/wazuh-*?v``                                                | ``curl -k -u <INDEXER_USERNAME>:<INDEXER_PASSWORD> https://<WAZUH_INDEXER_IP>:9200/_cat/indices/wazuh-*?v``                                                                                                                                    |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Check how shards are allocated across the nodes                 | ``GET _cat/shards/wazuh-*?v``                                                 | ``curl -k -u <INDEXER_USERNAME>:<INDEXER_PASSWORD> https://<WAZUH_INDEXER_IP>:9200/_cat/shards/wazuh-*?v``                                                                                                                                     |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| View the cluster statistics                                     | ``GET _cluster/stats?pretty``                                                 | ``curl -k -u <INDEXER_USERNAME>:<INDEXER_PASSWORD> https://<WAZUH_INDEXER_IP>:9200/_cluster/stats?pretty``                                                                                                                                     |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| View the persistent and transient cluster settings              | ``GET _cluster/settings?pretty``                                              | ``curl -k -u <INDEXER_USERNAME>:<INDEXER_PASSWORD> https://<WAZUH_INDEXER_IP>:9200/_cluster/settings?pretty``                                                                                                                                  |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| List the Wazuh data streams                                     | ``GET _data_stream/wazuh-*``                                                  | ``curl -k -u <INDEXER_USERNAME>:<INDEXER_PASSWORD> https://<WAZUH_INDEXER_IP>:9200/_data_stream/wazuh-*``                                                                                                                                      |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Verify the deployed Wazuh index templates                       | ``GET _index_template/wazuh*``                                                | ``curl -k -u <INDEXER_USERNAME>:<INDEXER_PASSWORD> https://<WAZUH_INDEXER_IP>:9200/_index_template/wazuh*``                                                                                                                                    |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| List the ISM policies                                           | ``GET _plugins/_ism/policies``                                                | ``curl -k -u <INDEXER_USERNAME>:<INDEXER_PASSWORD> https://<WAZUH_INDEXER_IP>:9200/_plugins/_ism/policies``                                                                                                                                    |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Check the ISM state of the Wazuh indices                        | ``GET _plugins/_ism/explain/wazuh-*``                                         | ``curl -k -u <INDEXER_USERNAME>:<INDEXER_PASSWORD> https://<WAZUH_INDEXER_IP>:9200/_plugins/_ism/explain/wazuh-*``                                                                                                                             |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Verify that memory locking is enabled on every node             | ``GET _nodes?filter_path=**.mlockall``                                        | ``curl -k -u <INDEXER_USERNAME>:<INDEXER_PASSWORD> "https://<WAZUH_INDEXER_IP>:9200/_nodes?filter_path=**.mlockall&pretty"``                                                                                                                   |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Exclude a node from shard allocation before decommissioning it  | .. code-block:: none                                                          | ``curl -k -u <INDEXER_USERNAME>:<INDEXER_PASSWORD> -XPUT https://<WAZUH_INDEXER_IP>:9200/_cluster/settings -H 'Content-Type: application/json' -d '{"persistent": {"cluster.routing.allocation.exclude._ip": "<REMOVED_WAZUH_INDEXER_IP>"}}'`` |
|                                                                 |                                                                               |                                                                                                                                                                                                                                                |
|                                                                 |    PUT _cluster/settings                                                      |                                                                                                                                                                                                                                                |
|                                                                 |    {                                                                          |                                                                                                                                                                                                                                                |
|                                                                 |      "persistent": {                                                          |                                                                                                                                                                                                                                                |
|                                                                 |        "cluster.routing.allocation.exclude._ip": "<REMOVED_WAZUH_INDEXER_IP>" |                                                                                                                                                                                                                                                |
|                                                                 |      }                                                                        |                                                                                                                                                                                                                                                |
|                                                                 |    }                                                                          |                                                                                                                                                                                                                                                |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Clear the allocation exclusion after the node is removed        | .. code-block:: none                                                          | ``curl -k -u <INDEXER_USERNAME>:<INDEXER_PASSWORD> -XPUT https://<WAZUH_INDEXER_IP>:9200/_cluster/settings -H 'Content-Type: application/json' -d '{"persistent": {"cluster.routing.allocation.exclude._ip": null}}'``                         |
|                                                                 |                                                                               |                                                                                                                                                                                                                                                |
|                                                                 |    PUT _cluster/settings                                                      |                                                                                                                                                                                                                                                |
|                                                                 |    {                                                                          |                                                                                                                                                                                                                                                |
|                                                                 |      "persistent": {                                                          |                                                                                                                                                                                                                                                |
|                                                                 |        "cluster.routing.allocation.exclude._ip": null                         |                                                                                                                                                                                                                                                |
|                                                                 |      }                                                                        |                                                                                                                                                                                                                                                |
|                                                                 |    }                                                                          |                                                                                                                                                                                                                                                |
+-----------------------------------------------------------------+-------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

Interpreting the outputs
------------------------

Verifying the node with ``GET /`` returns the node name, the cluster name, and the version information:

+----------------------------+---------------+-----------------------------------------------------------+
| Field                      | Example value | Description                                               |
+============================+===============+===========================================================+
| ``name``                   | indexer-1     | Name of the Wazuh indexer node that answered the request. |
+----------------------------+---------------+-----------------------------------------------------------+
| ``cluster_name``           | wazuh-cluster | Name of the Wazuh indexer cluster.                        |
+----------------------------+---------------+-----------------------------------------------------------+
| ``version.number``         | 3.6.0         | Version of the Wazuh indexer engine.                      |
+----------------------------+---------------+-----------------------------------------------------------+
| ``version.lucene_version`` | 10.4.0        | Apache Lucene version in use.                             |
+----------------------------+---------------+-----------------------------------------------------------+

Listing the nodes with ``GET _cat/nodes?v`` in a healthy three-node cluster produces an output similar to the following. The asterisk in the cluster_manager column marks the elected cluster manager node:

+-----------+--------------+-------------+-----+---------+---------+----------+-----------+---------------------------------------------------+-----------------+-----------+
| ip        | heap.percent | ram.percent | cpu | load_1m | load_5m | load_15m | node.role | node.roles                                        | cluster_manager | name      |
+===========+==============+=============+=====+=========+=========+==========+===========+===================================================+=================+===========+
| 10.0.0.10 | 34           | 68          | 12  | 0.42    | 0.38    | 0.35     | dimr      | cluster_manager,data,ingest,remote_cluster_client | *               | indexer-1 |
+-----------+--------------+-------------+-----+---------+---------+----------+-----------+---------------------------------------------------+-----------------+-----------+
| 10.0.0.11 | 29           | 64          | 9   | 0.31    | 0.29    | 0.27     | dimr      | cluster_manager,data,ingest,remote_cluster_client | -               | indexer-2 |
+-----------+--------------+-------------+-----+---------+---------+----------+-----------+---------------------------------------------------+-----------------+-----------+
| 10.0.0.12 | 31           | 66          | 10  | 0.36    | 0.33    | 0.30     | dimr      | cluster_manager,data,ingest,remote_cluster_client | -               | indexer-3 |
+-----------+--------------+-------------+-----+---------+---------+----------+-----------+---------------------------------------------------+-----------------+-----------+

Checking the cluster health with ``GET _cluster/health?pretty`` returns the overall state of the cluster:

+-------------------------------------+---------------+------------------------------------------------------------+
| Field                               | Example value | Description                                                |
+=====================================+===============+============================================================+
| ``cluster_name``                    | wazuh-cluster | Name of the Wazuh indexer cluster.                         |
+-------------------------------------+---------------+------------------------------------------------------------+
| ``status``                          | green         | Overall health of the cluster. See the status table below. |
+-------------------------------------+---------------+------------------------------------------------------------+
| ``number_of_nodes``                 | 3             | Total number of nodes in the cluster.                      |
+-------------------------------------+---------------+------------------------------------------------------------+
| ``number_of_data_nodes``            | 3             | Number of nodes that store data.                           |
+-------------------------------------+---------------+------------------------------------------------------------+
| ``discovered_cluster_manager``      | true          | Indicates that a cluster manager node has been elected.    |
+-------------------------------------+---------------+------------------------------------------------------------+
| ``active_primary_shards``           | 107           | Number of active primary shards.                           |
+-------------------------------------+---------------+------------------------------------------------------------+
| ``active_shards``                   | 214           | Number of active primary and replica shards.               |
+-------------------------------------+---------------+------------------------------------------------------------+
| ``relocating_shards``               | 0             | Shards currently moving between nodes.                     |
+-------------------------------------+---------------+------------------------------------------------------------+
| ``initializing_shards``             | 0             | Shards currently being created.                            |
+-------------------------------------+---------------+------------------------------------------------------------+
| ``unassigned_shards``               | 0             | Shards that could not be allocated to any node.            |
+-------------------------------------+---------------+------------------------------------------------------------+
| ``active_shards_percent_as_number`` | 100.0         | Percentage of active shards.                               |
+-------------------------------------+---------------+------------------------------------------------------------+

The status field takes one of the following values:

+--------+--------------------------------------------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Status | Meaning                                                                                                                        | Recommended action                                                                                                                                                |
+========+================================================================================================================================+===================================================================================================================================================================+
| green  | All primary and replica shards are allocated.                                                                                  | None. The cluster is fully operational.                                                                                                                           |
+--------+--------------------------------------------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| yellow | All primary shards are allocated, but one or more replica shards are unassigned. Data is available, but redundancy is reduced. | Check shard allocation with ``GET _cat/shards/wazuh-*?v``, and check the disk usage watermarks. On a multi-node cluster, also confirm that every node is running. |
+--------+--------------------------------------------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| red    | One or more primary shards are unassigned. Part of the data is unavailable.                                                    | Check for stopped nodes, disk space, and allocation settings immediately.                                                                                         |
+--------+--------------------------------------------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------+

.. _shards_and_replicas:

Shards and replicas
-------------------

Every Wazuh index template sets one primary shard (``number_of_shards: 1``), ``number_of_replicas: 0``, and ``auto_expand_replicas: 0-1``. Each index and data stream backing index therefore has one primary shard, and it gets one replica when the cluster has two or more Wazuh indexer nodes. The Wazuh data streams roll over when the primary shard reaches 20 GB or the backing index holds 200 million documents, as described in :ref:`Data stream lifecycle <wazuh_indexer_indices_data_stream_lifecycle>` in the Wazuh indexer documentation.

The Setup module writes the Wazuh index templates and the default ISM policies again each time a node becomes the cluster manager. Changes made directly to them are lost after a restart or an upgrade.

These defaults suit a single-node deployment. On a cluster, the replica keeps a copy of every shard on another node, and the Wazuh indices and data streams are spread over the nodes. Each data stream still writes to its single primary shard, so the writes to one data stream stay on one node. Wazuh 5.0 doesn't apply the Wazuh 4.x guideline of one primary shard per node. To spread the writes of the events data streams over the data nodes, give them one primary shard per data node, as described in :ref:`Changing the number of primary shards <changing_primary_shards>`.

A single-node deployment gets no replica and reports green. A cluster gets one replica as soon as a second Wazuh indexer node joins. The Wazuh data streams that hold event and state data need no change.

Verify the replica configuration after you build a multi-node cluster, after you enable new detection content, and after an upgrade. Replace ``<INDEXER_USERNAME>``, ``<INDEXER_PASSWORD>``, and ``<WAZUH_INDEXER_IP>`` with the Wazuh indexer credentials and the IP address of any Wazuh indexer node.

#. Confirm that the Wazuh indices carry the automatic replica setting. Every Wazuh index returns ``0-1``. The ``number_of_replicas`` value is 0 on a single node and 1 on a cluster of two or more nodes.

   +----------------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | Wazuh dashboard console                                                                                  | Wazuh indexer API                                                                                                                                                                       |
   +==========================================================================================================+=========================================================================================================================================================================================+
   | ``GET wazuh-*/_settings?filter_path=**.auto_expand_replicas,**.number_of_replicas&expand_wildcards=all`` | ``curl -k -u <INDEXER_USERNAME>:<INDEXER_PASSWORD> "https://<WAZUH_INDEXER_IP>:9200/wazuh-*/_settings?filter_path=**.auto_expand_replicas,**.number_of_replicas&expand_wildcards=all"`` |
   +----------------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

   The command output looks similar to this:

   .. code-block:: none
      :class: output

      {
        ".ds-wazuh-events-v5-system-activity-000001": {
          "settings": {
            "index": {
              "auto_expand_replicas": "0-1",
              "number_of_replicas": "1"
            }
          }
        },
        ".ds-wazuh-active-responses-000001": {
          "settings": {
            "index": {
              "auto_expand_replicas": "0-1",
              "number_of_replicas": "1"
            }
          }
        },
        ...
      }

   An index that returns ``number_of_replicas`` without ``auto_expand_replicas`` has a fixed replica count. Apply the setting to it with the command in step 3.

#. Confirm that no Wazuh index is left without a replica. On a cluster with two or more nodes, this command returns no rows.

   +----------------------------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | Wazuh dashboard console                                                                | Wazuh indexer API                                                                                                                                                                     |
   +========================================================================================+=======================================================================================================================================================================================+
   | ``GET _cat/indices/wazuh-*?v&h=index,pri,rep,health&s=rep,index&expand_wildcards=all`` | ``curl -k -u <INDEXER_USERNAME>:<INDEXER_PASSWORD> "https://<WAZUH_INDEXER_IP>:9200/_cat/indices/wazuh-*?v&h=index,pri,rep,health&s=rep,index&expand_wildcards=all" | awk '$3 == 0'`` |
   +----------------------------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

   The command output looks similar to this:

   .. code-block:: none
      :class: output

      index                                          pri rep health
      .ds-wazuh-events-v5-system-activity-000001       1   1 green
      .ds-wazuh-active-responses-000001                1   1 green
      .ds-wazuh-events-raw-v5-000001                   1   1 green
      ...

   The Wazuh dashboard console command lists every index sorted by replica count, so read the rows at the top of the output. Every row shows ``1`` in the rep column. The Wazuh indexer API command filters the list down to the indices with a replica count of ``0`` and prints nothing when the configuration is correct. A Wazuh index with ``0`` in the ``rep`` column on a multi-node cluster has a fixed replica count. Apply the setting to it with the command in step 3.

#. Apply the automatic replica setting to a Wazuh index that failed step 1 or step 2. Replace ``<INDEX_NAME>`` with the name of that index and repeat for each one.

   +----------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | Wazuh dashboard console          | Wazuh indexer API                                                                                                                                                                                       |
   +==================================+=========================================================================================================================================================================================================+
   | .. code-block:: none             | ``curl -k -u <INDEXER_USERNAME>:<INDEXER_PASSWORD> -XPUT "https://<WAZUH_INDEXER_IP>:9200/<INDEX_NAME>/_settings" -H 'Content-Type: application/json' -d '{"index": {"auto_expand_replicas": "0-1"}}'`` |
   |                                  |                                                                                                                                                                                                         |
   |    PUT <INDEX_NAME>/_settings    |                                                                                                                                                                                                         |
   |    {                             |                                                                                                                                                                                                         |
   |    "index": {                    |                                                                                                                                                                                                         |
   |    "auto_expand_replicas": "0-1" |                                                                                                                                                                                                         |
   |    }                             |                                                                                                                                                                                                         |
   |    }                             |                                                                                                                                                                                                         |
   +----------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

   The command output looks similar to this:

   .. code-block:: none
      :class: output

      {"acknowledged":true}

   .. note::

      Do not send one request that covers several indices with a wildcard. The Wazuh indexer applies a settings request to all of its targets or to none of them. A single rejected index makes the whole request fail and nothing is changed. ``curl`` exits with code ``0`` in that case, so confirm that each response contains ``"acknowledged": true``.

.. _changing_primary_shards:

Changing the number of primary shards
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The Setup module reads ``/etc/wazuh-indexer/wazuh-indexer-setup/setup.yml`` each time it writes the index templates, so a number of primary shards set in this file survives a restart and an upgrade. The file lists every setting it accepts, commented out, with its default value. One key covers every data stream that a template serves. For example, ``templates.streams.events.settings.index.number_of_shards`` applies to every ``wazuh-events-v5-<CATEGORY>`` data stream.

#. Edit ``/etc/wazuh-indexer/wazuh-indexer-setup/setup.yml`` on every cluster manager-eligible Wazuh indexer node. Uncomment the key and set the number of primary shards. Use the same file on every node. For example, on a cluster with three data nodes:

   .. code-block:: yaml

      templates.streams.events.settings.index.number_of_shards: 3

#. Restart the Wazuh indexer on these nodes one at a time, and restart the elected cluster manager last. ``GET _cat/cluster_manager?v`` shows the elected cluster manager. Wait for the cluster status to return to green before you restart the next node.

   .. code-block:: console

      # systemctl restart wazuh-indexer

#. Roll each data stream over so that it creates a backing index with the new number of primary shards. Replace ``<DATA_STREAM>`` with the name of the data stream, for example, ``wazuh-events-v5-security``, and repeat for each data stream.

   +----------------------------------+-----------------------------------------------------------------------------------------------------------------------+
   | Wazuh dashboard console          | Wazuh indexer API                                                                                                     |
   +==================================+=======================================================================================================================+
   | ``POST <DATA_STREAM>/_rollover`` | ``curl -k -u <INDEXER_USERNAME>:<INDEXER_PASSWORD> -XPOST "https://<WAZUH_INDEXER_IP>:9200/<DATA_STREAM>/_rollover"`` |
   +----------------------------------+-----------------------------------------------------------------------------------------------------------------------+

The existing backing indices keep their number of primary shards until their ISM policy deletes them. A stateful index, such as ``wazuh-states-vulnerabilities``, takes a new number of primary shards only when it is reindexed.

The default ISM policies roll a data stream over when one primary shard reaches 20 GB or the backing index holds 200 million documents. More primary shards make each backing index larger before it rolls over. With three primary shards, a backing index rolls over at about 60 GB, and its replica doubles the disk space it uses. The 200 million document limit applies to the whole backing index and doesn't change. Size the disks of the Wazuh indexer nodes for the larger backing indices.

Every shard, primary or replica, counts against the ``cluster.max_shards_per_node`` limit, which is 1000 shards per data node by default, and uses memory on every node. If the cluster refuses a value, the Setup module stops, and ``/var/log/wazuh-indexer/wazuh-cluster.log`` shows the error.
