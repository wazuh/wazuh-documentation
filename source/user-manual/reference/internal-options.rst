.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
  :description: In this section of the Wazuh documentation, you will find all the information related to the internal configuration of Wazuh managers and agents.

.. collapsible-tables:: settings

.. _reference_internal_options:

Internal configuration
=======================

The Wazuh internal configuration files contain advanced settings that control the behavior of Wazuh components. These settings are intended for advanced tuning, debugging, performance optimization, and troubleshooting.

Most Wazuh deployments do not require changes to the internal configuration. Before modifying any internal option, review the corresponding component documentation and change only the settings that are necessary for your environment.

Wazuh 5.0 uses separate internal configuration files for the manager and the agent.

+---------------------------------+--------------------------------------------------------------+
| Component                       | Configuration file                                           |
+=================================+==============================================================+
| Wazuh manager                   | /etc/wazuh-manager/wazuh-manager-internal-options.conf       |
+---------------------------------+--------------------------------------------------------------+
| Wazuh agent                     | /var/ossec/etc/internal_options.conf                         |
+---------------------------------+--------------------------------------------------------------+
| Wazuh agent (local overrides)   | /var/ossec/etc/local_internal_options.conf                   |
+---------------------------------+--------------------------------------------------------------+

-  `Wazuh manager internal configuration`_
-  `Wazuh agent internal configuration`_

Wazuh manager internal configuration
-------------------------------------

The ``/etc/wazuh-manager/wazuh-manager-internal-options.conf`` file allows you to override the default internal settings used by Wazuh manager components.

In Wazuh 5.0, the default values for manager internal options are compiled into the manager binaries. The ``wazuh-manager-internal-options.conf`` file ships with comments only and should contain only the options that you want to override.

To change a setting, add it to ``/etc/wazuh-manager/wazuh-manager-internal-options.conf`` as ``<MODULE>.<OPTION>=<VALUE>``, one per line, then restart the Wazuh manager. For example, ``wazuh_modules.debug=1`` turns on debug messages of wazuh-manager-modulesd.

-  :ref:`Analysisd <internal_options_manager_analysisd>`
-  :ref:`Remoted <internal_options_manager_remoted>`
-  :ref:`Agent module limits <internal_options_manager_agent_module_limits>`
-  :ref:`Authd <internal_options_manager_authd>`
-  :ref:`Wazuh clusterd <internal_options_manager_wazuh_clusterd>`
-  :ref:`Database sync <internal_options_manager_database_sync>`
-  :ref:`Wazuh modules <internal_options_manager_wazuh_modules>`
-  :ref:`Inventory sync server <internal_options_manager_inventory_sync_server>`
-  :ref:`Vulnerability scanner <internal_options_manager_vulnerability_scanner>`
-  :ref:`Recurring manager tasks (wazuh_modules.manager_task_*) <internal_options_manager_recurring_manager_tasks_wazuh_modules_manager_task>`
-  :ref:`Wazuh DB <internal_options_manager_wazuh_db>`

.. _internal_options_manager_analysisd:

Analysisd
^^^^^^^^^^

The ``analysisd.*`` internal options configure the Wazuh normalization engine (``wazuh-manager-analysisd``), which processes, enriches, and evaluates events before forwarding them to configured outputs.

+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| Setting                                                      | Description                                                                                  | Default value                                              |
+==============================================================+==============================================================================================+============================================================+
| **analysisd.debug**                                          | Controls the Engine log verbosity level.                                                     | 0                                                          |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.event_queue_size**                               | Maximum number of events waiting in the router input queue. Events can be dropped when this  | 131072                                                     |
|                                                              | queue is full. Minimum: 8192.                                                                |                                                            |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.event_queue_eps**                                | Maximum event ingestion rate. A value of 0 means unlimited.                                  | 0                                                          |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.event_queue_max_bytes**                          | Maximum total byte size of events waiting in the router input queue. Events are dropped when | 32MB                                                       |
|                                                              | this quota is full. A value of 0 means unlimited.                                            |                                                            |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.agent_metadata_cache_ttl**                       | Time-to-live, in seconds, for cached agent metadata. Allowed range: 1 to 86400.              | 300                                                        |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.agent_metadata_cache_clean_interval**            | Interval, in seconds, between best-effort evictions of stale agent metadata cache entries.   | 60                                                         |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.indexer_queue_max_bytes**                        | Maximum number of bytes of events waiting in the indexer output queue. Events can be dropped | 64MB                                                       |
|                                                              | when this queue is full.                                                                     |                                                            |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.indexer_bulk_max_bytes**                         | Maximum byte size of the bulk payload accumulated before a _bulk request is dispatched to    | 8MB                                                        |
|                                                              | the Wazuh indexer. When the buffered data reaches this threshold, a batch is flushed.        |                                                            |
|                                                              | Allowed range: 64KB to 100MB.                                                                |                                                            |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.indexer_flush_interval**                         | Interval, in seconds, between periodic flushes of the asynchronous indexer bulk buffer.      | 20                                                         |
|                                                              | Allowed range: 1 to 3600.                                                                    |                                                            |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.indexer_logger_queue_size**                      | Maximum number of _bulk responses and their payloads that can wait in the indexer            | 8                                                          |
|                                                              | error-logger queue. When the queue is full, error details are dropped and a warning is       |                                                            |
|                                                              | logged. Allowed range: 1 to 1024.                                                            |                                                            |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.indexer_logger_threads**                         | Number of worker threads that parse _bulk error responses to log per-item failures. Allowed  | 1                                                          |
|                                                              | range: 1 to 16.                                                                              |                                                            |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.indexer_max_retry_delay**                        | Maximum exponential-backoff delay, in seconds, between retries of a failed _bulk request.    | 15                                                         |
|                                                              | Allowed range: 1 to 3600.                                                                    |                                                            |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.remote_conf_sync_interval**                      | Interval, in seconds, between remote Engine configuration synchronization cycles.            | 120                                                        |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.remote_conf_indexer_connector_max_retries**      | Maximum retry attempts for remote configuration requests to the Wazuh indexer.               | 3                                                          |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.remote_conf_indexer_connector_retry_interval**   | Interval, in seconds, between retry attempts for remote configuration synchronization.       | 5                                                          |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.cm_sync_interval**                               | Interval, in seconds, between content synchronization cycles from the Wazuh indexer.         | 120                                                        |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.cmsync_indexer_connector_sync_batch_size**       | Maximum number of content documents requested per Wazuh indexer page during content          | 100                                                        |
|                                                              | synchronization.                                                                             |                                                            |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.cmsync_indexer_connector_max_retries**           | Maximum retry attempts for content synchronization requests to the Wazuh indexer.            | 3                                                          |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.cmsync_indexer_connector_retry_interval**        | Interval, in seconds, between retry attempts for content synchronization.                    | 5                                                          |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.ioc_sync_interval**                              | Interval, in seconds, between IoC database synchronization cycles. A value of 0 disables IoC | 360                                                        |
|                                                              | synchronization.                                                                             |                                                            |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.ioc_indexer_connector_max_retries**              | Maximum retry attempts for IoC synchronization requests to the Wazuh indexer.                | 3                                                          |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.ioc_indexer_connector_retry_interval**           | Interval, in seconds, between retry attempts for IoC synchronization.                        | 5                                                          |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.ioc_indexer_connector_sync_batch_size**          | Maximum number of IoC documents streamed per Wazuh indexer page while synchronizing IoC      | 1000                                                       |
|                                                              | databases.                                                                                   |                                                            |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.geo_sync_interval**                              | Interval, in seconds, between GeoIP database synchronization cycles. A value of 0 disables   | 360                                                        |
|                                                              | GeoIP synchronization.                                                                       |                                                            |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+

.. note::
   The ``analysisd.*`` values must match their type: ``true`` or ``false`` for a boolean, and decimal digits for an integer. A value of the wrong type, or outside its allowed range, stops ``wazuh-manager-analysisd``. ``wazuh-manager-analysisd -t``, which ``wazuh-manager-control`` runs before every ``start``, ``restart``, ``reload`` and ``check``, applies the same checks, so the Wazuh manager refuses the change before it stops any daemon. An unknown ``analysisd.*`` key has no effect.

.. _internal_options_manager_remoted:

Remoted
^^^^^^^^

The ``remoted.*`` internal options configure the agent connection service (``wazuh-manager-remoted``).

+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| Setting                                          | Description                                                                                    | Default value            | Allowed values                       |
+==================================================+================================================================================================+==========================+======================================+
| **remoted.debug**                                | Debug logging level for the remoted module.                                                    | 0                        | 0 (disabled), 1 (basic), 2 (verbose) |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.receive_chunk**                        | Network receive buffer size in bytes.                                                          | 4096                     | Integer from 1024 to 16384           |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.send_timeout_to_retry**                | Timeout, in seconds, before retrying a failed send operation.                                  | 1                        | Integer from 1 to 60                 |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.worker_pool**                          | Number of worker threads used to process agent messages.                                       | 4                        | Integer from 1 to 16                 |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.sender_pool**                          | Number of threads that deliver ``merged.mg`` to legacy (Wazuh 4.x) agents by push. Wazuh 5.x   | 8                        | Integer from 1 to 64                 |
|                                                  | agents download it themselves.                                                                 |                          |                                      |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.control_msg_queue_size**               | Queue capacity for agent keepalive and control messages.                                       | 16384                    | Integer from 4096 to 1048576         |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.batch_events_capacity**                | Queue capacity for batching events before forwarding them to the Engine.                       | 131072                   | Integer from 0 to 1048576            |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.queue_max_bytes**                      | Maximum number of bytes held in the input message queue. A value of 0 disables the byte limit. | 67108864                 | 0, or integer from 1024 to           |
|                                                  |                                                                                                |                          | 2147483647                           |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.batch_events_max_bytes**               | Maximum number of bytes held in the events queue before events are forwarded to the Engine. A  | 33554432                 | 0, or integer from 1024 to           |
|                                                  | value of 0 disables the byte limit.                                                            |                          | 2147483647                           |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.enrich_cache_expire_time**             | Agent metadata cache expiration time, in seconds.                                              | 300                      | Integer from 60 to 86400             |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.keyupdate_interval**                   | Interval, in seconds, for reloading agent key files.                                           | 10                       | Integer from 1 to 3600               |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.rlimit_nofile**                        | Maximum number of file descriptors that the Remoted process can open.                          | 65536                    | Integer from 1024 to 1048576         |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.send_chunk**                           | Maximum number of bytes sent in a single write operation to an agent.                          | 4096                     | Integer from 512 to 16384            |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.buffer_relax**                         | Send-buffer flushing mode.                                                                     | 1                        | 0 (strict), 1 (relaxed), 2 (lazy)    |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.send_buffer_size**                     | Size, in bytes, of the send buffer for each agent connection.                                  | 131072                   | Integer from 65536 to 1048576        |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.recv_timeout**                         | Timeout, in seconds, for receiving data from agents.                                           | 1                        | Integer from 1 to 60                 |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.tcp_keepidle**                         | Time, in seconds, that a TCP connection remains idle before keepalive probes begin.            | 30                       | Integer from 1 to 7200               |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.tcp_keepintvl**                        | Interval, in seconds, between TCP keepalive probes.                                            | 10                       | Integer from 1 to 100                |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.tcp_keepcnt**                          | Number of unacknowledged TCP keepalive probes before the connection is considered unavailable. | 3                        | Integer from 1 to 50                 |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.merge_shared**                         | Controls whether Remoted merges shared configuration files for agents.                         | 1                        | 0, 1                                 |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.pass_empty_keyfile**                   | Controls whether Remoted starts when the client.keys file is empty.                            | 1                        | 0, 1                                 |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.request_pool**                         | Size of the request pool used to handle agent communications.                                  | 1024                     | Integer from 1 to 4096               |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.request_timeout**                      | Timeout, in seconds, for agent request operations.                                             | 10                       | Integer from 1 to 600                |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.response_timeout**                     | Timeout, in seconds, for manager responses to agent requests.                                  | 60                       | Integer from 1 to 3600               |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.request_rto_sec**                      | Seconds component of the retransmission timeout for agent requests.                            | 1                        | Integer from 0 to 60                 |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.request_rto_msec**                     | Milliseconds component of the retransmission timeout for agent requests.                       | 0                        | Integer from 0 to 999                |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.max_attempts**                         | Maximum number of attempts for failed agent communications.                                    | 4                        | Integer from 1 to 16                 |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.shared_reload**                        | Interval, in seconds, for reloading shared configuration files.                                | 10                       | Integer from 1 to 18000              |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.disk_storage**                         | Controls whether temporary shared configuration data is stored on disk.                        | 0                        | 0, 1                                 |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.verify_msg_id**                        | Controls whether Remoted verifies agent message identifier sequences.                          | 0                        | 0, 1                                 |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.batch_events_per_agent_capacity**      | Maximum number of events batched per agent before forwarding them to the Engine.               | 131072                   | Integer from 0 to 1048576            |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.recv_counter_flush**                   | Number of received messages after which receive counters are flushed to statistics.            | 128                      | Integer from 10 to 999999            |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.comp_average_printout**                | Number of processed events after which compression statistics are logged.                      | 19999                    | Integer from 10 to 999999            |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.http_io_threads**                      | I/O threads (accept + read/write) for the HTTPS agent server.                                  | 0 (auto: CPU count)      | Integer from 0 to 64                 |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.http_worker_threads**                  | Worker threads running endpoint handlers.                                                      | 0 (auto: 2x CPU count)   | Integer from 0 to 256                |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.http_read_timeout**                    | Seconds to wait for a full request to arrive.                                                  | 10                       | Integer from 1 to 300                |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.http_write_timeout**                   | Seconds to wait for a response write to complete (rearmed per chunk on streamed downloads).    | 10                       | Integer from 1 to 300                |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.http_request_timeout**                 | Seconds a request may take end-to-end.                                                         | 30                       | Integer from 1 to 600                |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.http_max_url_size**                    | Maximum accepted URL size, in bytes.                                                           | 2048                     | Integer from 1 to 65536              |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.http_max_header_name_size**            | Maximum accepted HTTP header name size, in bytes.                                              | 256                      | Integer from 1 to 8192               |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.http_max_header_value_size**           | Maximum accepted HTTP header value size, in bytes.                                             | 8192                     | Integer from 1 to 65536              |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.http_max_header_count**                | Maximum number of HTTP headers accepted per request.                                           | 64                       | Integer from 1 to 1024               |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.http_max_pipelined_requests**          | Max in-flight unanswered requests per connection.                                              | 4                        | Integer from 1 to 64                 |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.http_concurrent_accepts**              | Max concurrent in-progress TCP accepts.                                                        | 0 (auto, floored at 2)   | Integer from 0 to 64                 |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.http_buffer_size**                     | Socket read buffer size, in bytes.                                                             | 8192                     | Integer from 1 to 1048576            |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.max_inflight_bytes**                   | Max in-flight request payload bytes before shedding load with HTTP 503.                        | 268435456 (256 MiB)      | Integer from 1048576 to 1073741824   |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.max_parallel_connections**             | Max simultaneous HTTPS connections.                                                            | 256                      | Integer from 1 to 65536              |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.max_deferred_requests**                | Max requests parked awaiting a downstream service before 503.                                  | 128                      | Integer from 1 to 65536              |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.http_stream_chunk_size**               | Bytes per chunk when streaming POST /download.                                                 | 65536                    | Integer from 4096 to 1048576         |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.http_content_encoding_enabled**        | Accept Content-Encoding: zstd request bodies.                                                  | 1 (enabled)              | 0 or 1                               |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.downstream_connect_timeout**           | Seconds to wait for the downstream UDS connect to complete.                                    | 2                        | Integer from 1 to 60                 |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.downstream_write_timeout**             | Seconds to wait for the request body write to the downstream service.                          | 5                        | Integer from 1 to 300                |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.downstream_response_timeout**          | Seconds to wait for the downstream service's response after the write completes.               | 5                        | Integer from 1 to 300                |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.downstream_stateful_response_timeout** | Seconds to wait for the inventory sync server's answer to POST /stateful.                      | 20                       | Integer from 1 to 3600               |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.jwt_max_age**                          | Max age of an agent's bearer token the auth middleware accepts.                                | 60                       | Integer from 1 to 43200              |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.jwt_clock_skew**                       | Tolerated clock difference between agent and manager.                                          | 30                       | Integer from 0 to 43200              |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.auth_max_body_size**                   | Hard cap on authenticated request body size.                                                   | 5242880 (5 MiB)          | Integer from 1048576 to 67108864     |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.enroll_password_refresh_interval**     | Seconds between polls of /etc/wazuh-manager/authd.pass for Password-mode POST /enroll.         | 10                       | Integer from 1 to 3600               |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.authd_connect_timeout**                | Seconds remoted waits to connect to authd's local enrollment socket.                           | 2                        | Integer from 1 to 60                 |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.authd_response_timeout**               | Seconds remoted waits for authd's answer once connected.                                       | 0 (worker-aware default) | Integer from 0 to 120                |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.authd_max_queue_size**                 | Enrollment requests that may wait for an authd worker before further ones are refused.         | 256                      | Integer from 1 to 65536              |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.authd_worker_threads**                 | Concurrent connections remoted keeps to authd for enrollment.                                  | 8                        | Integer from 1 to 32                 |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+

.. _internal_options_manager_agent_module_limits:

Agent module limits
^^^^^^^^^^^^^^^^^^^^

Remoted also reads the fim.*_limit, syscollector.*_limit and sca.checks_limit internal options. They are the inventory limits the Wazuh manager sends to every Wazuh 5.x agent, which applies them. Remoted reads them when it starts. Set the same values on every cluster node.

+----------------------------------------------+-----------------+--------------------------------+
| Setting                                      | Default value   | Allowed values                 |
+==============================================+=================+================================+
| fim.file_limit                               | 30000           | Integer from 0 to 2147483647   |
+----------------------------------------------+-----------------+--------------------------------+
| fim.registry_key_limit                       | 30000           | Integer from 0 to 2147483647   |
+----------------------------------------------+-----------------+--------------------------------+
| fim.registry_value_limit                     | 30000           | Integer from 0 to 2147483647   |
+----------------------------------------------+-----------------+--------------------------------+
| syscollector.hotfixes_limit                  | 30000           | Integer from 0 to 2147483647   |
+----------------------------------------------+-----------------+--------------------------------+
| syscollector.packages_limit                  | 30000           | Integer from 0 to 2147483647   |
+----------------------------------------------+-----------------+--------------------------------+
| syscollector.processes_limit                 | 30000           | Integer from 0 to 2147483647   |
+----------------------------------------------+-----------------+--------------------------------+
| syscollector.ports_limit                     | 30000           | Integer from 0 to 2147483647   |
+----------------------------------------------+-----------------+--------------------------------+
| syscollector.network_iface_limit             | 30000           | Integer from 0 to 2147483647   |
+----------------------------------------------+-----------------+--------------------------------+
| syscollector.network_protocol_limit          | 30000           | Integer from 0 to 2147483647   |
+----------------------------------------------+-----------------+--------------------------------+
| syscollector.network_address_limit           | 30000           | Integer from 0 to 2147483647   |
+----------------------------------------------+-----------------+--------------------------------+
| syscollector.hardware_limit                  | 30000           | Integer from 0 to 2147483647   |
+----------------------------------------------+-----------------+--------------------------------+
| syscollector.os_info_limit                   | 30000           | Integer from 0 to 2147483647   |
+----------------------------------------------+-----------------+--------------------------------+
| syscollector.users_limit                     | 30000           | Integer from 0 to 2147483647   |
+----------------------------------------------+-----------------+--------------------------------+
| syscollector.groups_limit                    | 30000           | Integer from 0 to 2147483647   |
+----------------------------------------------+-----------------+--------------------------------+
| syscollector.services_limit                  | 30000           | Integer from 0 to 2147483647   |
+----------------------------------------------+-----------------+--------------------------------+
| syscollector.browser_extensions_limit        | 30000           | Integer from 0 to 2147483647   |
+----------------------------------------------+-----------------+--------------------------------+
| sca.checks_limit                             | 30000           | Integer from 0 to 2147483647   |
+----------------------------------------------+-----------------+--------------------------------+

.. _internal_options_manager_authd:

Authd
^^^^^^

The ``authd.*`` and ``auth.*`` internal options configure the Wazuh enrollment service.

+----------------------------------------------------+------------------------------------------------------------------------------------------------+---------------+--------------------------------------+
| Setting                                            | Description                                                                                    | Default value | Allowed values                       |
+====================================================+================================================================================================+===============+======================================+
| **authd.debug**                                    | Debug logging level for the authd daemon.                                                      | 0             | 0 (disabled), 1 (basic), 2 (verbose) |
+----------------------------------------------------+------------------------------------------------------------------------------------------------+---------------+--------------------------------------+
| **auth.timeout_seconds**                           | Seconds component of the timeout for agent enrollment requests.                                | 1             | Integer from 0 to 2147483647         |
+----------------------------------------------------+------------------------------------------------------------------------------------------------+---------------+--------------------------------------+
| **auth.timeout_microseconds**                      | Microseconds component of the timeout for agent enrollment requests.                           | 0             | Integer from 0 to 999999             |
+----------------------------------------------------+------------------------------------------------------------------------------------------------+---------------+--------------------------------------+
| **authd.max_agents**                               | Maximum number of agents that can be registered. A value of 0 means unlimited.                 | 0             | Non-negative integer                 |
+----------------------------------------------------+------------------------------------------------------------------------------------------------+---------------+--------------------------------------+
| **authd.purge_delay**                              | Seconds an agent deletion waits before its indexer purge may run (0 = immediate). The deletion | 120           | 0 to 3600 (seconds)                  |
|                                                    | itself - client.keys and wazuh-manager-db - is never delayed, only the indexer purge.          |               |                                      |
+----------------------------------------------------+------------------------------------------------------------------------------------------------+---------------+--------------------------------------+
| **authd.wdb_timeout**                              | Seconds wazuh-manager-authd allows for one wazuh-manager-db round trip.                        | 10            | 1 to 300 (seconds)                   |
+----------------------------------------------------+------------------------------------------------------------------------------------------------+---------------+--------------------------------------+
| **wazuh_modules.manager_task_max_pending_deletes** | Deletions still waiting to reach the indexer before new ones are refused (0 = unlimited).      | 20000         | 0 (unlimited) to 1000000             |
+----------------------------------------------------+------------------------------------------------------------------------------------------------+---------------+--------------------------------------+

.. _internal_options_manager_wazuh_clusterd:

Wazuh clusterd
^^^^^^^^^^^^^^^

The ``wazuh_clusterd.*`` internal options configure the Wazuh cluster daemon.

+----------------------------+-----------------------------------------------------+-----------------+----------------------------------------+
| Setting                    | Description                                         | Default value   | Allowed values                         |
+============================+=====================================================+=================+========================================+
| **wazuh_clusterd.debug**   | Debug logging level for the Wazuh cluster daemon.   | 0               | 0 (disabled), 1 (basic), 2 (verbose)   |
+----------------------------+-----------------------------------------------------+-----------------+----------------------------------------+

.. _internal_options_manager_database_sync:

Database sync
^^^^^^^^^^^^^^

The ``wazuh_database.*`` internal options configure the database sync module of ``wazuh-manager-modulesd``. They don't configure the Wazuh database daemon, ``wazuh-manager-db``, which uses the ``wazuh_db.*`` options described in :ref:`Wazuh DB <internal_options_manager_wazuh_db>`.

+------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------+
| Setting                            | Description                                                                                  | Default value   | Allowed values                |
+====================================+==============================================================================================+=================+===============================+
| wazuh_database.sync_agents         | Controls whether agent database synchronization is enabled.                                  | 1               | 0 (disabled), 1 (enabled)     |
+------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------+
| wazuh_database.real_time           | Controls whether agent updates are synchronized immediately. When disabled, updates are      | 1               | 0 (disabled), 1 (enabled)     |
|                                    | synchronized according to wazuh_database.interval.                                           |                 |                               |
+------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------+
| wazuh_database.interval            | Synchronization interval, in seconds, when real-time synchronization is disabled.            | 60              | Integer from 0 to 86400       |
+------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------+
| wazuh_database.max_queued_events   | Maximum number of agent events queued before synchronization is triggered.                   | 0               | Integer from 0 to 2147483647  |
+------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------+

.. _internal_options_manager_wazuh_modules:

Wazuh modules
^^^^^^^^^^^^^^

These internal options apply to every module of wazuh-manager-modulesd. wazuh.thread_stack_size also applies to wazuh-manager-remoted. A value out of range stops the daemon at start.

+------------------------------------+----------------------------------------------------------------------+---------------+------------------+
| Setting                            | Description                                                          | Default value | Allowed values   |
+====================================+======================================================================+===============+==================+
| wazuh_modules.debug                | Debug level of wazuh-manager-modulesd. The -d option overrides it.   | 0             | 0 to 2           |
+------------------------------------+----------------------------------------------------------------------+---------------+------------------+
| wazuh_modules.rlimit_nofile        | File descriptor limit of wazuh-manager-modulesd.                     | 65536         | 8192 to 1048576  |
+------------------------------------+----------------------------------------------------------------------+---------------+------------------+
| wazuh_modules.socket_timeout       | Maximum time, in seconds, a local client of the                      | 1             | 1 to 60          |
|                                    | wazuh-manager-modulesd socket can wait between two parts of its      |               |                  |
|                                    | request, or before reading the reply.                                |               |                  |
+------------------------------------+----------------------------------------------------------------------+---------------+------------------+
| wazuh_modules.max_eps              | Events per second of the agent modules. The manager reads and checks | 100           | 1 to 1000        |
|                                    | it, but no manager module uses it.                                   |               |                  |
+------------------------------------+----------------------------------------------------------------------+---------------+------------------+
| wazuh_modules.task_nice            | Nice value of the programs a module runs. No manager module runs     | 10            | -20 to 19        |
|                                    | one.                                                                 |               |                  |
+------------------------------------+----------------------------------------------------------------------+---------------+------------------+
| wazuh_modules.kill_timeout         | Seconds a child process of a module has to exit at shutdown. No      | 10            | 0 to 3600        |
|                                    | manager module starts one.                                           |               |                  |
+------------------------------------+----------------------------------------------------------------------+---------------+------------------+
| wazuh.thread_stack_size            | Stack size, in KiB, of the threads of wazuh-manager-remoted and      | 8192          | 2048 to 65536    |
|                                    | wazuh-manager-modulesd. The daemons read it when they create a       |               |                  |
|                                    | thread, so wazuh-manager-control check doesn't catch a value out of  |               |                  |
|                                    | range. That value stops the daemon at start.                         |               |                  |
+------------------------------------+----------------------------------------------------------------------+---------------+------------------+

.. _internal_options_manager_inventory_sync_server:

Inventory sync server
^^^^^^^^^^^^^^^^^^^^^^

The inventory sync server receives the Wazuh agents' inventory synchronization (POST /stateful) and writes it to the Wazuh indexer. Its options use the wazuh_modules.inventory_sync_server\_ prefix. Where the default value is 0, the module picks the value shown in the description. A value outside the allowed range stops wazuh-manager-modulesd at start.

+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| Setting                                                                          | Description                                                | Default value        | Allowed values           |
+==================================================================================+============================================================+======================+==========================+
| wazuh_modules.inventory_sync_server_io_threads                                   | Threads that run the server's network I/O. 0 uses one per  | 0                    | Integer from 0 to 128    |
|                                                                                  | CPU.                                                       |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| wazuh_modules.inventory_sync_server_concurrent_accepts                           | Connection accept operations kept in flight. 0 means 2.    | 0                    | Integer from 0 to 64     |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| wazuh_modules.inventory_sync_server_buffer_size                                  | Read buffer per connection, in bytes. 0 means 8192.        | 0                    | Integer from 0 to        |
|                                                                                  |                                                            |                      | 1048576                  |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| wazuh_modules.inventory_sync_server_max_body_size                                | Largest request body, in bytes. Larger requests get HTTP   | 0                    | Integer from 0 to        |
|                                                                                  | 413. 0 sets no limit of its own;                           |                      | 536870912                |
|                                                                                  | inventory_sync_server_max_inflight_bytes still applies.    |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| wazuh_modules.inventory_sync_server_max_url_size                                 | Largest request URL, in bytes. Larger requests get HTTP    | 0                    | Integer from 0 to 65536  |
|                                                                                  | 414. 0 means 2048.                                         |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| wazuh_modules.inventory_sync_server_max_header_name_size                         | Largest header name, in bytes. Larger requests get HTTP    | 0                    | Integer from 0 to 65536  |
|                                                                                  | 431. 0 means 256.                                          |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| wazuh_modules.inventory_sync_server_max_header_value_size                        | Largest header value, in bytes. Larger requests get HTTP   | 0                    | Integer from 0 to        |
|                                                                                  | 431. 0 means 8192.                                         |                      | 1048576                  |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| wazuh_modules.inventory_sync_server_header_timeout                               | Seconds to receive the request headers. 0 means 10.        | 0                    | Integer from 0 to 3600   |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| wazuh_modules.inventory_sync_server_body_timeout                                 | Seconds to receive the request body after the headers. 0   | 0                    | Integer from 0 to 3600   |
|                                                                                  | means 30.                                                  |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| wazuh_modules.inventory_sync_server_response_timeout                             | Seconds to answer a request before the connection is       | 0                    | Integer from 0 to 3600   |
|                                                                                  | closed. 0 means 300.                                       |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| wazuh_modules.inventory_sync_server_write_timeout                                | Seconds to send one response. 0 means 10.                  | 0                    | Integer from 0 to 3600   |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| wazuh_modules.inventory_sync_server_drain_timeout                                | Seconds to wait for requests in progress when the module   | 0                    | Integer from 0 to 10     |
|                                                                                  | stops. 0 means 2.                                          |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| wazuh_modules.inventory_sync_server_max_inflight_bytes                           | Total bytes of requests being processed at once. Requests  | 268435456            | Integer from 0 to        |
|                                                                                  | over it get HTTP 503. If not set, 268435456 (256 MiB). 0   |                      | 2147483647               |
|                                                                                  | means no limit.                                            |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| wazuh_modules.inventory_sync_server_max_parallel_connections                     | Simultaneous connections. Connections over it get HTTP     | 0                    | Integer from 0 to 65536  |
|                                                                                  | 503. 0 means 1024. Keep it under                           |                      |                          |
|                                                                                  | wazuh_modules.rlimit_nofile.                               |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| wazuh_modules.inventory_sync_server_reserved_control_connections                 | Connections kept free for agent removal requests, so       | 0                    | Integer from 0 to 256    |
|                                                                                  | synchronization can't use them all. At most a quarter of   |                      |                          |
|                                                                                  | inventory_sync_server_max_parallel_connections. 0 means    |                      |                          |
|                                                                                  | 64.                                                        |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| wazuh_modules.inventory_sync_server_control_max_body_bytes                       | Largest body of an agent removal request, in bytes. Larger | 0                    | Integer from 0 to        |
|                                                                                  | requests get HTTP 413. 0 means 65536.                      |                      | 1048576                  |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| wazuh_modules.inventory_sync_server_control_max_sessions                         | Simultaneous agent removal requests. Requests over it get  | 0                    | Integer from 0 to 1024   |
|                                                                                  | HTTP 503. 0 means 256.                                     |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| wazuh_modules.inventory_sync_server_sync_workers                                 | Threads that write synchronization sessions to the Wazuh   | 0                    | Integer from 0 to 64     |
|                                                                                  | indexer. 0 uses half the CPUs, at least 1.                 |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| wazuh_modules.inventory_sync_server_sync_queue_bytes                             | Bytes of synchronization data waiting to be written.       | 67108864             | Integer from 1048576 to  |
|                                                                                  | Requests over it get HTTP 503.                             |                      | 1073741824               |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| wazuh_modules.inventory_sync_server_max_sessions_per_agent                       | Sessions one agent can have waiting for an answer.         | 2                    | Integer from 1 to 1024   |
|                                                                                  | Requests over it get HTTP 503.                             |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| wazuh_modules.inventory_sync_server_session_query_batch_size                     | Documents read from the Wazuh indexer per query while      | 0                    | Integer from 0 to 10000  |
|                                                                                  | processing a session. 0 means 1000.                        |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| wazuh_modules.inventory_sync_server_vd_workers                                   | Threads that run vulnerability detection scans. 0 uses     | 0                    | Integer from 0 to 64     |
|                                                                                  | half the CPUs, at least 1.                                 |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| wazuh_modules.inventory_sync_server_vd_scan_queue_slots                          | Scans that can wait for a thread. Requests over it get     | 0                    | Integer from 0 to 256    |
|                                                                                  | HTTP 503. 0 means twice inventory_sync_server_vd_workers.  |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| wazuh_modules.inventory_sync_server_vd_feed_retry_after_seconds                  | Retry-After value, in seconds, sent to agents while the    | 10                   | Integer from 10 to 1800  |
|                                                                                  | vulnerability feed is still downloading.                   |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| wazuh_modules.inventory_sync_server_indexer_sync_max_bulk_size                   | Bytes of synchronization data collected before they are    | 10485760             | Integer from 4096 to     |
|                                                                                  | written to the Wazuh indexer.                              |                      | 104857600                |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| wazuh_modules.inventory_sync_server_indexer_sync_connector_max_bulk_size         | Largest _bulk request sent to the Wazuh indexer, in bytes. | 10485760             | Integer from 4096 to     |
|                                                                                  | Keep it under the indexer's http.max_content_length.       |                      | 104857600                |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| wazuh_modules.inventory_sync_server_indexer_sync_flush_interval_seconds          | Seconds between writes to the Wazuh indexer, even if       | 20                   | Integer from 1 to 3600   |
|                                                                                  | inventory_sync_server_indexer_sync_max_bulk_size is not    |                      |                          |
|                                                                                  | reached.                                                   |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| wazuh_modules.inventory_sync_server_indexer_sync_max_retry_delay_seconds         | Longest wait between retries to the Wazuh indexer, in      | 15                   | Integer from 1 to 3600   |
|                                                                                  | seconds.                                                   |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| wazuh_modules.inventory_sync_server_indexer_sync_max_retry_attempts              | Failed attempts before a write to the Wazuh indexer is     | 5                    | Integer from 0 to 1000   |
|                                                                                  | given up. 0 means no limit.                                |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| wazuh_modules.inventory_sync_server_indexer_sync_max_retry_duration_seconds      | Seconds spent retrying one write before it is given up. 0  | 15                   | Integer from 0 to 3600   |
|                                                                                  | means no limit.                                            |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| wazuh_modules.inventory_sync_server_indexer_sync_request_timeout_seconds         | Seconds to wait for one request to the Wazuh indexer.      | 60                   | Integer from 1 to 3600   |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| wazuh_modules.inventory_sync_server_indexer_async_bulk_max_bytes                 | Bytes collected before a background write to the Wazuh     | 4194304              | Integer from 4096 to     |
|                                                                                  | indexer.                                                   |                      | 104857600                |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| wazuh_modules.inventory_sync_server_indexer_async_flush_interval_seconds         | Seconds between background writes to the Wazuh indexer.    | 20                   | Integer from 1 to 3600   |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| wazuh_modules.inventory_sync_server_indexer_async_max_retry_delay_seconds        | Longest wait between background write retries, in seconds. | 15                   | Integer from 1 to 3600   |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| wazuh_modules.inventory_sync_server_indexer_async_request_timeout_seconds        | Seconds to wait for one background request to the Wazuh    | 60                   | Integer from 1 to 3600   |
|                                                                                  | indexer.                                                   |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| wazuh_modules.inventory_sync_server_indexer_async_max_queue_bytes                | Bytes of background writes waiting in memory. 0 means no   | 67108864             | Integer from 0 to        |
|                                                                                  | limit.                                                     |                      | 2147483647               |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| wazuh_modules.inventory_sync_server_indexer_async_logger_queue_size              | Errors from background writes waiting to be logged.        | 8                    | Integer from 1 to 65536  |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| wazuh_modules.inventory_sync_server_indexer_async_logger_threads                 | Threads that log errors from background writes.            | 1                    | Integer from 1 to 64     |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| wazuh_modules.inventory_sync_server_indexer_monitoring_interval_seconds          | Seconds between health checks of the Wazuh indexer.        | 10                   | Integer from 1 to 3600   |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+

.. _internal_options_manager_vulnerability_scanner:

Vulnerability scanner
^^^^^^^^^^^^^^^^^^^^^^

The ``wazuh_modules.*`` and ``vulnerability-detection.*`` internal options configure the Vulnerability Scanner module.

+--------------------------------------------------------+------------------------------------------------------------------------------------+---------------+--------------------------------------+
| Setting                                                | Description                                                                        | Default value | Allowed values                       |
+========================================================+====================================================================================+===============+======================================+
| **wazuh_modules.indexer_bulk_size_bytes**              | Indexer bulk-size threshold, in bytes, that triggers a synchronous flush.          | 10485760      | Integer from 4096 to 104857600       |
+--------------------------------------------------------+------------------------------------------------------------------------------------+---------------+--------------------------------------+
| **wazuh_modules.indexer_flush_interval**               | Interval, in seconds, between periodic Indexer Connector flushes.                  | 20            | Integer from 1 to 3600               |
+--------------------------------------------------------+------------------------------------------------------------------------------------+---------------+--------------------------------------+
| **vulnerability-detection.translation_lru_size**       | LRU cache size for OS/package to CPE translation lookups.                          | 2048          | 1 to 100000                          |
+--------------------------------------------------------+------------------------------------------------------------------------------------+---------------+--------------------------------------+
| **vulnerability-detection.osdata_lru_size**            | LRU cache size for OS data lookups.                                                | 1000          | 1 to 100000                          |
+--------------------------------------------------------+------------------------------------------------------------------------------------+---------------+--------------------------------------+
| **vulnerability-detection.remediation_lru_size**       | LRU cache size for remediation lookups.                                            | 2048          | 1 to 100000                          |
+--------------------------------------------------------+------------------------------------------------------------------------------------+---------------+--------------------------------------+
| **vulnerability-detection.scan_workers**               | Concurrent vulnerability scan slots (0 = half the host's cores, minimum 1).        | 0             | 0 to 64                              |
+--------------------------------------------------------+------------------------------------------------------------------------------------+---------------+--------------------------------------+
| **vulnerability-detection.disable_scan_manager**       | Disable vulnerability scanning of the manager node itself.                         | 1 (disabled)  | 0 (enabled) or 1 (disabled)          |
+--------------------------------------------------------+------------------------------------------------------------------------------------+---------------+--------------------------------------+
| **vulnerability-detection.report_queue_size**          | Capacity of the internal report queue, in reports.                                 | 262144        | 0 to 2147483647                      |
+--------------------------------------------------------+------------------------------------------------------------------------------------+---------------+--------------------------------------+
| **wazuh_modules.manager_task_max_pending_scans**       | Pending on-demand (POST /scan/vd) scan tasks allowed before admission answers 503. | 64            |                                      |
+--------------------------------------------------------+------------------------------------------------------------------------------------+---------------+--------------------------------------+
| **wazuh_modules.manager_task_vd_scan_timeout**         | Seconds the dispatcher allows one scan before abandoning and re-queueing it.       | 300           |                                      |
+--------------------------------------------------------+------------------------------------------------------------------------------------+---------------+--------------------------------------+
| **wazuh_modules.manager_task_create_timeout**          | Seconds admission allows for recording the scan task.                              | 2             |                                      |
+--------------------------------------------------------+------------------------------------------------------------------------------------+---------------+--------------------------------------+

.. _internal_options_manager_recurring_manager_tasks_wazuh_modules_manager_task:

Recurring manager tasks (wazuh_modules.manager_task_*)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The manager's recurring jobs - log rotation and agent-disconnection/retention monitoring - are configured through the ``wazuh_modules.manager_task_*`` namespace.

+----------------------------------------------------+--------------------------------------------------------------------------+---------------+
| Setting                                            | Description                                                              | Default value |
+====================================================+==========================================================================+===============+
| **wazuh_modules.manager_task_monitor_agents**      | Whether the retention sweep runs and disconnections are logged.          | 1             |
+----------------------------------------------------+--------------------------------------------------------------------------+---------------+
| **wazuh_modules.manager_task_log_rotate**          | Whether either kind of log rotation happens.                             | 1             |
+----------------------------------------------------+--------------------------------------------------------------------------+---------------+
| **wazuh_modules.manager_task_log_day_wait**        | Offset from local midnight for daily rotation, in seconds.               | 10            |
+----------------------------------------------------+--------------------------------------------------------------------------+---------------+
| **wazuh_modules.manager_task_log_compress**        | Whether rotated logs are gzipped.                                        | 1             |
+----------------------------------------------------+--------------------------------------------------------------------------+---------------+
| **wazuh_modules.manager_task_log_keep_days**       | How long rotated logs are kept.                                          | 31            |
+----------------------------------------------------+--------------------------------------------------------------------------+---------------+
| **wazuh_modules.manager_task_log_size_rotate**     | Threshold for size-based rotation.                                       | 512 MB        |
+----------------------------------------------------+--------------------------------------------------------------------------+---------------+
| **wazuh_modules.manager_task_log_daily_rotations** | Rotated slots per day per file.                                          | 12            |
+----------------------------------------------------+--------------------------------------------------------------------------+---------------+
| **wazuh_modules.manager_task_delete_old_agents**   | Retention window in minutes for long-disconnected agents (0 = disabled). | 0             |
+----------------------------------------------------+--------------------------------------------------------------------------+---------------+

.. note::
   ``agents_disconnection_time`` (in ``<global>``) is shared with remoted and still governs how often the disconnection sweep runs and how long an agent must be silent - it is not a ``monitord.*``/``wazuh_modules.*`` internal option. Renamed-key warning: if you had any of these set under the old ``monitord.*`` names in ``wazuh-manager-internal-options.conf`` from an earlier build, rename them - an override under the old name is silently ignored rather than erroring.

.. _internal_options_manager_wazuh_db:

Wazuh DB
^^^^^^^^^

The ``wazuh_db.*`` internal options configure the Wazuh database daemon (``wazuh-manager-db``).

+---------------------------------------------+----------------------------------------------------------------------------------------+-----------------+----------------------------------------+
| Setting                                     | Description                                                                            | Default value   | Allowed values                         |
+=============================================+========================================================================================+=================+========================================+
| **wazuh_db.debug**                          | Debug logging level for Wazuh DB.                                                      | 0               | 0 (disabled), 1 (basic), 2 (verbose)   |
+---------------------------------------------+----------------------------------------------------------------------------------------+-----------------+----------------------------------------+
| **wazuh_db.worker_pool_size**               | Number of worker threads used by Wazuh DB.                                             | 8               | Integer from 1 to 32                   |
+---------------------------------------------+----------------------------------------------------------------------------------------+-----------------+----------------------------------------+
| **wazuh_db.commit_time_min**                | Minimum interval, in seconds, between database transaction commits.                    | 10              | Integer from 1 to 3600                 |
+---------------------------------------------+----------------------------------------------------------------------------------------+-----------------+----------------------------------------+
| **wazuh_db.commit_time_max**                | Maximum interval, in seconds, between database transaction commits.                    | 60              | Integer from 1 to 3600                 |
+---------------------------------------------+----------------------------------------------------------------------------------------+-----------------+----------------------------------------+
| **wazuh_db.open_db_limit**                  | Maximum number of database connections that can remain open.                           | 64              | Integer from 1 to 4096                 |
+---------------------------------------------+----------------------------------------------------------------------------------------+-----------------+----------------------------------------+
| **wazuh_db.rlimit_nofile**                  | Maximum number of file descriptors available to the Wazuh DB process.                  | 65536           | Integer from 1024 to 1048576           |
+---------------------------------------------+----------------------------------------------------------------------------------------+-----------------+----------------------------------------+
| **wazuh_db.fragmentation_threshold**        | Database fragmentation percentage at which maintenance is considered.                  | 75              | Integer from 0 to 100                  |
+---------------------------------------------+----------------------------------------------------------------------------------------+-----------------+----------------------------------------+
| **wazuh_db.fragmentation_delta**            | Additional fragmentation percentage required before a vacuum operation is triggered.   | 5               | Integer from 0 to 100                  |
+---------------------------------------------+----------------------------------------------------------------------------------------+-----------------+----------------------------------------+
| **wazuh_db.free_pages_percentage**          | Percentage of free database pages to maintain.                                         | 0               | Integer from 0 to 99                   |
+---------------------------------------------+----------------------------------------------------------------------------------------+-----------------+----------------------------------------+
| **wazuh_db.max_fragmentation**              | Maximum allowed database fragmentation percentage.                                     | 90              | Integer from 0 to 100                  |
+---------------------------------------------+----------------------------------------------------------------------------------------+-----------------+----------------------------------------+
| **wazuh_db.check_fragmentation_interval**   | Interval, in seconds, between database fragmentation checks.                           | 7200            | Integer from 1 to 30758400             |
+---------------------------------------------+----------------------------------------------------------------------------------------+-----------------+----------------------------------------+

Wazuh agent internal configuration
-----------------------------------

The Wazuh agent uses the ``/var/ossec/etc/internal_options.conf`` file for its default internal settings.

To change a setting, add it to ``/var/ossec/etc/local_internal_options.conf`` and restart the Wazuh agent. The file keeps your settings when the Wazuh agent is upgraded. The default values in the following tables come from ``/var/ossec/etc/internal_options.conf``.

-  :ref:`Agent <internal_options_agent_agent>`
-  :ref:`Execd <internal_options_agent_execd>`
-  :ref:`Wazuh command <internal_options_wazuh_command>`
-  :ref:`Syscheck <internal_options_agent_syscheck>`
-  :ref:`Logcollector <internal_options_agent_logcollector>`
-  :ref:`Rootcheck <internal_options_agent_rootcheck>`
-  :ref:`Security configuration assessment <internal_options_sca>`
-  :ref:`Wazuh modules <internal_options_agent_wazuh_modules>`

.. _internal_options_agent_agent:

Agent
^^^^^^

The ``agent.*`` internal options configure the Wazuh agent daemon. The ``monitord.*`` options control agent log rotation. The ``agent_info.*`` options bound the task registry of the agent-info module, ``wazuh.thread_stack_size`` sets the stack size of the agent's child threads, and ``windows.debug`` sets the debug level of the Windows agent.

+------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------------------------------------------+
| Setting                                  | Description                                                                                  | Default value   | Allowed values                                                    |
+==========================================+==============================================================================================+=================+===================================================================+
| **agent.debug**                          | Debug logging level for the Wazuh agent daemon.                                              | 0               | 0 (disabled), 1 (basic), 2 (verbose)                              |
+------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------------------------------------------+
| **agent.https_compression_enabled**      | Compresses HTTPS request bodies with zstd.                                                   | 1               | 0 (disabled), 1 (enabled)                                         |
+------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------------------------------------------+
| **agent.https_request_timeout**          | Time budget, in milliseconds, for each /control, /stateless, /stats and /config request,     | 10000           | 1000 to 600000                                                    |
|                                          | including DNS, TCP, TLS and transfer. Change it together with the Wazuh manager timeouts.    |                 |                                                                   |
+------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------------------------------------------+
| **agent.https_stateful_timeout**         | Time budget, in milliseconds, for each /stateful request and each POST /download of shared   | 90000           | 1000 to 3600000                                                   |
|                                          | configuration or a WPK file.                                                                 |                 |                                                                   |
+------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------------------------------------------+
| **agent.https_backoff_base**             | Base of the retry backoff, in milliseconds. The delay before attempt n is random between 0   | 1000            | 100 to 60000                                                      |
|                                          | and the smaller of the cap and base x 2^n.                                                   |                 |                                                                   |
+------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------------------------------------------+
| **agent.https_backoff_cap**              | Cap of the retry backoff, in milliseconds.                                                   | 60000           | 1000 to 3600000                                                   |
+------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------------------------------------------+
| **agent.https_rejected_retry_interval**  | Time, in seconds, between Startup retries after the Wazuh manager rejects the Wazuh agent    | 60              | 1 to 86400                                                        |
|                                          | version.                                                                                     |                 |                                                                   |
+------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------------------------------------------+
| **agent.https_wpk_max_download_bytes**   | Largest WPK file, in bytes, that a remote upgrade download accepts.                          | 209715200       | 1048576 to 2147483647                                             |
+------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------------------------------------------+
| **agent.https_control_attempts**         | Total tries for a /control request, including the first one.                                 | 4               | 1 to 64                                                           |
+------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------------------------------------------+
| **agent.https_stateless_attempts**       | Total tries for a /stateless request, including the first one.                               | 5               | 1 to 64                                                           |
+------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------------------------------------------+
| **agent.https_stateful_attempts**        | Total tries for a /stateful request, including the first one.                                | 5               | 1 to 64                                                           |
+------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------------------------------------------+
| **agent.https_download_attempts**        | Total tries for a POST /download request, for configuration and WPK files, including the     | 2               | 1 to 64                                                           |
|                                          | first one.                                                                                   |                 |                                                                   |
+------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------------------------------------------+
| **agent.https_producer_pause_threshold** | Consecutive undeliverable /control steps before the event producers pause. One deliverable   | 2               | 1 to 1000                                                         |
|                                          | step releases the pause.                                                                     |                 |                                                                   |
+------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------------------------------------------+
| **agent.sync_max_blocks_per_cycle**      | Maximum number of stateful sync sessions (blocks) that one FIM, SCA or Syscollector sync     | 50              | 1 to 1000                                                         |
|                                          | cycle sends. Read at startup.                                                                |                 |                                                                   |
+------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------------------------------------------+
| **agent.enrollment_retry_delta**         | Increase, in seconds, of the delay after each failed re-enrollment attempt. Read at startup. | 5               | 1 to 3600                                                         |
+------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------------------------------------------+
| **agent.enrollment_retry_max**           | Maximum delay, in seconds, between re-enrollment attempts. Read at startup.                  | 60              | 1 to 86400                                                        |
+------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------------------------------------------+
| **agent.remote_conf**                    | Controls whether the agent accepts centralized configuration from the manager.               | 1               | 0 (disabled), 1 (enabled)                                         |
+------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------------------------------------------+
| **agent.state_interval**                 | Interval, in seconds, for updating the agent state information.                              | 5               | 0 (disables status file). Any other integer between 1 and 86400   |
+------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------------------------------------------+
| **agent.warn_level**                     | Buffer usage percentage at which a warning state begins.                                     | 90              | Any integer between 1 and 100.                                    |
+------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------------------------------------------+
| **agent.normal_level**                   | Buffer usage percentage at which the buffer returns to normal state.                         | 70              | Any integer between 0 and agent.warn_level - 1.                   |
+------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------------------------------------------+
| **agent.tolerance**                      | Time, in seconds, that the agent buffer must remain full before the agent considers events   | 15              | Any integer between 0 and 600.                                    |
|                                          | to be flooding.                                                                              |                 |                                                                   |
+------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------------------------------------------+
| **monitord.compress**                    | Controls whether rotated logs are compressed.                                                | 1               | 0 (disabled), 1 (enabled)                                         |
+------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------------------------------------------+
| **monitord.keep_log_days**               | Number of days to retain rotated logs.                                                       | 31              | Integer from 0 to 500                                             |
+------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------------------------------------------+
| **monitord.day_wait**                    | Delay, in seconds, that the agent waits after the day changes before it runs the daily log   | 10              | Integer from 0 to 600                                             |
|                                          | rotation.                                                                                    |                 |                                                                   |
+------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------------------------------------------+
| **monitord.size_rotate**                 | Maximum log-file size, in megabytes, before rotation. A value of 0 means unlimited.          | 512             | Integer from 0 to 4096                                            |
+------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------------------------------------------+
| **monitord.daily_rotations**             | Number of daily log rotations to retain.                                                     | 12              | Integer from 1 to 256                                             |
+------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------------------------------------------+
| **monitord.rotate_log**                  | Controls whether automatic log rotation is enabled.                                          | 1               | 0 (disabled), 1 (enabled)                                         |
+------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------------------------------------------+
| **agent_info.max_entries**               | Maximum number of entries in the agent-info task registry, which discards duplicate /control | 4096            | Integer from 1 to 1000000                                         |
|                                          | tasks.                                                                                       |                 |                                                                   |
+------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------------------------------------------+
| **agent_info.ttl**                       | Time, in seconds, that an entry stays in the agent-info task registry.                       | 86400           | Integer from 1 to 31536000                                        |
+------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------------------------------------------+
| **wazuh.thread_stack_size**              | Stack size, in KiB, of the child threads of the Wazuh agent daemons.                         | 8192            | Integer from 2048 to 65536                                        |
+------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------------------------------------------+
| **windows.debug**                        | Debug logging level for the Windows agent.                                                   | 0               | 0 (disabled), 1 (basic), 2 (verbose)                              |
+------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------------------------------------------+

.. _internal_options_agent_execd:

Execd
^^^^^^

The ``execd.*`` internal options configure additional Active response settings. 

+------------------------------+-----------------------------------------------------------------+-----------------+----------------------------------------+
| Setting                      | Description                                                     | Default value   | Allowed values                         |
+==============================+=================================================================+=================+========================================+
| **execd.debug**              | Debug logging level for the execd daemon.                       | 0               | 0 (disabled), 1 (basic), 2 (verbose)   |
+------------------------------+-----------------------------------------------------------------+-----------------+----------------------------------------+
| **execd.max_restart_lock**   | Maximum timeout that the agent cannot restart while updating.   | 600             | Any integer between 0 and 3600.        |
+------------------------------+-----------------------------------------------------------------+-----------------+----------------------------------------+
| **execd.request_timeout**    | Timeout, in seconds, for running the upgrade installer during a | 60              | Any integer between 1 and 3600.        |
|                              | WPK agent upgrade.                                              |                 |                                        |
+------------------------------+-----------------------------------------------------------------+-----------------+----------------------------------------+

.. _internal_options_wazuh_command:

Wazuh command
^^^^^^^^^^^^^^

The ``wazuh_command.*`` internal options configure the Command wodle.

+-------------------------------------+---------------------------------------------------------------------------------------+-----------------+-----------------------------+
| Setting                             | Description                                                                           | Default value   | Allowed values              |
+=====================================+=======================================================================================+=================+=============================+
| **wazuh_command.remote_commands**   | Controls whether the Command wodle accepts commands from centralized configuration.   | 0               | 0 (disabled), 1 (enabled)   |
+-------------------------------------+---------------------------------------------------------------------------------------+-----------------+-----------------------------+

.. _internal_options_agent_syscheck:

Syscheck
^^^^^^^^^

The ``syscheck.*`` internal options configure the File Integrity Monitoring module.

+--------------------------------------------+--------------------------------------------------------------------------+-----------------+----------------------------------------+
| Setting                                    | Description                                                              | Default value   | Allowed values                         |
+============================================+==========================================================================+=================+========================================+
| **syscheck.debug**                         | Controls debug-level logging for the File Integrity Monitoring module.   | 0               | 0 (disabled), 1 (basic), 2 (verbose)   |
+--------------------------------------------+--------------------------------------------------------------------------+-----------------+----------------------------------------+
| **syscheck.rt_delay**                      | Delay, in milliseconds, before processing real-time events.              | 5               | Integer from 0 to 1000                 |
+--------------------------------------------+--------------------------------------------------------------------------+-----------------+----------------------------------------+
| **syscheck.file_max_size**                 | Maximum file size, in MB, for calculating integrity hashes. 0 disables   | 1024            | Integer from 0 to 4095                 |
|                                            | this limit.                                                              |                 |                                        |
+--------------------------------------------+--------------------------------------------------------------------------+-----------------+----------------------------------------+
| **syscheck.max_audit_entries**             | Maximum number of directories monitored with who-data on Linux.          | 256             | Integer from 1 to 4096                 |
+--------------------------------------------+--------------------------------------------------------------------------+-----------------+----------------------------------------+
| **syscheck.default_max_depth**             | Maximum recursion level allowed.                                         | 256             | Integer from 1 to 320                  |
+--------------------------------------------+--------------------------------------------------------------------------+-----------------+----------------------------------------+
| **syscheck.symlink_scan_interval**         | Interval, in seconds, between checks of the symbolic links set in the    | 600             | Integer from 1 to 2592000              |
|                                            | directories option.                                                      |                 |                                        |
+--------------------------------------------+--------------------------------------------------------------------------+-----------------+----------------------------------------+
| **syscheck.max_fd_win_rt**                 | Maximum number of directories monitored in real time on Windows.         | 256             | Integer from 1 to 1024                 |
+--------------------------------------------+--------------------------------------------------------------------------+-----------------+----------------------------------------+
| **syscheck.sync_flush_batch_size**         | Maximum number of buffered FIM events before an immediate flush to the   | 100             | Integer from 1 to 100000               |
|                                            | local persistent sync queue. Larger values reduce disk writes but put    |                 |                                        |
|                                            | more data at risk on an abrupt shutdown.                                 |                 |                                        |
+--------------------------------------------+--------------------------------------------------------------------------+-----------------+----------------------------------------+
| **syscheck.sync_flush_interval_ms**        | Maximum time, in milliseconds, before a buffer of FIM events that isn't  | 500             | Integer from 50 to 3600000             |
|                                            | full is flushed to the local persistent sync queue.                      |                 |                                        |
+--------------------------------------------+--------------------------------------------------------------------------+-----------------+----------------------------------------+
| **syscheck.sync_wal_autocheckpoint_pages** | WAL auto-checkpoint threshold of fim_sync.db, in SQLite pages of about 4 | 1000            | Integer from 100 to 1000000            |
|                                            | KiB. Larger values mean less write-back, but a larger WAL and a longer   |                 |                                        |
|                                            | recovery on reopen.                                                      |                 |                                        |
+--------------------------------------------+--------------------------------------------------------------------------+-----------------+----------------------------------------+

.. _internal_options_agent_logcollector:

Logcollector
^^^^^^^^^^^^^

The ``logcollector.*`` internal options configure the Logcollector module.

+-------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+----------------------------------------+
| Setting                                   | Description                                                                                  | Default value   | Allowed values                         |
+===========================================+==============================================================================================+=================+========================================+
| **logcollector.loop_timeout**             | Interval, in seconds, for checking monitored log files for changes.                          | 2               | Integer from 1 to 120                  |
+-------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+----------------------------------------+
| **logcollector.open_attempts**            | Number of attempts to open a log file before stopping retries. A value of 0 means unlimited  | 0               | 0 or integer from 1 to 998             |
|                                           | retries.                                                                                     |                 |                                        |
+-------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+----------------------------------------+
| **logcollector.remote_commands**          | Controls whether Logcollector accepts commands, sockets, and socket targets from centralized | 0               | 0 (disabled), 1 (enabled)              |
|                                           | configuration.                                                                               |                 |                                        |
+-------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+----------------------------------------+
| **logcollector.vcheck_files**             | Interval, in seconds, for checking file metadata changes such as rotation or deletion.       | 64              | Integer from 0 to 1024                 |
+-------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+----------------------------------------+
| **logcollector.max_lines**                | Maximum number of lines read from one file during a single iteration. A value of 0 disables  | 10000           | 0 or integer from 100 to 1000000       |
|                                           | the limit.                                                                                   |                 |                                        |
+-------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+----------------------------------------+
| **logcollector.max_files**                | Maximum number of files that Logcollector can monitor simultaneously.                        | 1000            | Integer from 1 to 100000               |
+-------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+----------------------------------------+
| **logcollector.sock_fail_time**           | Wait time, in seconds, before retrying a failed socket connection.                           | 300             | Integer from 1 to 3600                 |
+-------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+----------------------------------------+
| **logcollector.input_threads**            | Number of threads used to read log files.                                                    | 4               | Integer from 1 to 128                  |
+-------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+----------------------------------------+
| **logcollector.queue_size**               | Size of the internal output queue for collected log events.                                  | 1024            | Integer from 128 to 220000             |
+-------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+----------------------------------------+
| **logcollector.sample_log_length**        | Maximum number of characters from a log sample included in error messages.                   | 64              | Integer from 1 to 4096                 |
+-------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+----------------------------------------+
| **logcollector.rlimit_nofile**            | Maximum number of file descriptors that Logcollector can open.                               | 1100            | Integer from 1024 to 1048576           |
+-------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+----------------------------------------+
| **logcollector.force_reload**             | Controls whether Logcollector periodically closes and reopens monitored files.               | 0               | 0 (disabled), 1 (enabled)              |
+-------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+----------------------------------------+
| **logcollector.reload_interval**          | Interval, in seconds, between forced file-handler reloads. Applies when                      | 64              | Integer from 1 to 86400                |
|                                           | logcollector.force_reload=1.                                                                 |                 |                                        |
+-------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+----------------------------------------+
| **logcollector.reload_delay**             | Delay, in milliseconds, between closing and reopening files during a forced reload.          | 1000            | Integer from 0 to 30000                |
+-------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+----------------------------------------+
| **logcollector.exclude_files_interval**   | Interval, in seconds, for refreshing the list of excluded files.                             | 86400           | Integer from 1 to 172800               |
+-------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+----------------------------------------+
| **logcollector.state_interval**           | Interval, in seconds, for updating the Logcollector state file. A value of 0 disables        | 60              | Integer from 0 to 3600                 |
|                                           | state-file creation and updates.                                                             |                 |                                        |
+-------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+----------------------------------------+
| **logcollector.ip_update_interval**       | Interval, in seconds, for refreshing the host IP address that Logcollector uses in output    | 60              | Integer from 0 to 3600                 |
|                                           | formats ($(host_ip)). A value of 0 disables the refresh.                                     |                 |                                        |
+-------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+----------------------------------------+
| **logcollector.debug**                    | Debug logging level for the Logcollector module.                                             | 0               | 0 (disabled), 1 (basic), 2 (verbose)   |
+-------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+----------------------------------------+

.. _internal_options_agent_rootcheck:

Rootcheck
^^^^^^^^^^

The ``rootcheck.*`` internal options configure the Rootcheck module.

+-----------------------+-------------------------------------------------------------------------------+-----------------+-----------------------------------+
| Setting               | Description                                                                   | Default value   | Allowed values                    |
+=======================+===============================================================================+=================+===================================+
| **rootcheck.sleep**   | Milliseconds to sleep after reading one suspicious port, and after reading    | 50              | Any integer between 0 and 1000.   |
|                       | one PID on systems other than Linux.                                          |                 |                                   |
+-----------------------+-------------------------------------------------------------------------------+-----------------+-----------------------------------+
| **rootcheck.max_pid** | Highest PID checked by the hidden process check. Linux only. PIDs above this  | 32768           | Any integer between 32768 and     |
|                       | value aren't checked. Use 4194304 to check the whole PID range, at a higher   |                 | 4194304.                          |
|                       | CPU cost per scan.                                                            |                 |                                   |
+-----------------------+-------------------------------------------------------------------------------+-----------------+-----------------------------------+

.. _internal_options_sca:

SCA
^^^^

The ``sca.*`` internal options configure the Security Configuration Assessment module.

+----------------------------+----------------------------------------------------------------------------------------------+-----------------+-----------------------------+
| Setting                    | Description                                                                                  | Default value   | Allowed values              |
+============================+==============================================================================================+=================+=============================+
| **sca.remote_commands**    | Controls whether SCA policies received through shared configuration can execute commands.    | 0               | 0 (disabled), 1 (enabled)   |
|                            | Local policies can execute commands regardless of this setting.                              |                 |                             |
+----------------------------+----------------------------------------------------------------------------------------------+-----------------+-----------------------------+
| **sca.commands_timeout**   | Default timeout, in seconds, for commands executed during an SCA scan.                       | 30              | Integer from 1 to 300       |
+----------------------------+----------------------------------------------------------------------------------------------+-----------------+-----------------------------+

.. _internal_options_agent_wazuh_modules:

Wazuh modules
^^^^^^^^^^^^^^

The ``wazuh_modules.*`` internal options configure the Wazuh modules daemon (``wazuh-modulesd``) of the Wazuh agent.

+--------------------------------------+----------------------------------------------------------------------------------------------+---------------+--------------------------------------+
| Setting                              | Description                                                                                  | Default value | Allowed values                       |
+======================================+==============================================================================================+===============+======================================+
| **wazuh_modules.debug**              | Debug logging level for the Wazuh modules daemon.                                            | 0             | 0 (disabled), 1 (basic), 2 (verbose) |
+--------------------------------------+----------------------------------------------------------------------------------------------+---------------+--------------------------------------+
| **wazuh_modules.task_nice**          | Nice value for module tasks. A lower value means a higher priority.                          | 10            | Integer from -20 to 19               |
+--------------------------------------+----------------------------------------------------------------------------------------------+---------------+--------------------------------------+
| **wazuh_modules.max_eps**            | Maximum number of events per second that each module sends.                                  | 100           | Integer from 1 to 1000               |
+--------------------------------------+----------------------------------------------------------------------------------------------+---------------+--------------------------------------+
| **wazuh_modules.kill_timeout**       | Time, in seconds, that a module process has to quit, at shutdown or after a command times    | 10            | Integer from 0 to 3600               |
|                                      | out, before it's killed. 0 kills it immediately.                                             |               |                                      |
+--------------------------------------+----------------------------------------------------------------------------------------------+---------------+--------------------------------------+
| **wazuh_modules.socket_timeout**     | Longest time, in seconds, that a local client of the modules request socket can wait between | 1             | Integer from 1 to 60                 |
|                                      | parts of its request, or before reading the reply, before the connection is dropped. Not     |               |                                      |
|                                      | used on Windows.                                                                             |               |                                      |
+--------------------------------------+----------------------------------------------------------------------------------------------+---------------+--------------------------------------+
| **wazuh_modules.rlimit_nofile**      | Maximum number of file descriptors that the Wazuh modules can open.                          | 8192          | Integer from 8192 to 1048576         |
+--------------------------------------+----------------------------------------------------------------------------------------------+---------------+--------------------------------------+
| **wazuh_modules.unmask_credentials** | Shows the credentials set in ossec.conf (AWS keys, GitHub API token, Office 365 client       | 0             | 0 (masked), 1 (in clear)             |
|                                      | secret, MS Graph secret value, Azure keys) in clear in the agent's configuration report,     |               |                                      |
|                                      | instead of \*\*\*\*\*.                                                                       |               |                                      |
+--------------------------------------+----------------------------------------------------------------------------------------------+---------------+--------------------------------------+
