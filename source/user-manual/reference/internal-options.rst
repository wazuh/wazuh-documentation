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

- `Wazuh manager internal configuration`_
- `Wazuh agent internal configuration`_

Wazuh manager internal configuration
---------------------------------------

The ``/etc/wazuh-manager/wazuh-manager-internal-options.conf`` file allows you to override the default internal settings used by Wazuh manager components.

In Wazuh 5.0, the default values for manager internal options are compiled into the manager binaries. The ``wazuh-manager-internal-options.conf`` file ships with comments only and should contain only the options that you want to override.

You can add any of the following settings to ``/etc/wazuh-manager/wazuh-manager-internal-options.conf``. Edit the file and restart the Wazuh manager service for changes to take effect. Keep the file as a regular file owned by ``root`` and not writable by group or others. The shipped file has mode ``640`` and owner ``root:wazuh-manager``. ``wazuh-manager-analysisd`` ignores a symbolic link or any other file, logs an error, and uses the default values.

.. _internal_options_manager_analysisd:

Analysisd
^^^^^^^^^^

The ``analysisd.*`` internal options configure the Wazuh normalization engine (``wazuh-manager-analysisd``), which processes, enriches, and evaluates events before forwarding them to configured outputs.

+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| Setting                                                      | Description                                                                                  | Default value                                              |
+==============================================================+==============================================================================================+============================================================+
| **analysisd.debug**                                          | Engine log level: 0 (info), 1 (debug), 2 or higher (trace). The -d option overrides it.      | 0                                                          |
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
|                                                              | error-logger queue. The queue holds only responses with item errors other than HTTP ``429``  |                                                            |
|                                                              | or ``cluster_block_exception``. Items rejected with ``429`` or ``cluster_block_exception``   |                                                            |
|                                                              | are retried independently of the queue. When the queue is full, error details are dropped    |                                                            |
|                                                              | and a warning is logged. Allowed range: 1 to 1024.                                           |                                                            |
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
| **analysisd.geo_sync_interval**                              | Interval, in seconds, between GeoIP database synchronization cycles. A value of 0 disables   | 86400                                                      |
|                                                              | GeoIP synchronization.                                                                       |                                                            |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.orchestrator_threads**                           | Number of orchestrator worker threads. A value of 0 uses one thread per CPU core. Allowed    | 0                                                          |
|                                                              | range: 0 to 128.                                                                             |                                                            |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.indexer_request_timeout**                        | Maximum time, in seconds, of one data request to the Wazuh indexer. A timed-out bulk request | 60                                                         |
|                                                              | is retried. A value of 0 disables the limit. Allowed range: 0 to 3600.                       |                                                            |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.indexer_monitoring_interval**                    | Interval, in seconds, between the checks that mark each Wazuh indexer host as available or   | 10                                                         |
|                                                              | unavailable. Allowed range: 1 to 3600.                                                       |                                                            |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.cm_sync_retry_interval**                         | Seconds until the next content synchronization while a space has no route and its policy is  | 30                                                         |
|                                                              | enabled. It replaces analysisd.cm_sync_interval until every space is loaded, and is capped   |                                                            |
|                                                              | at it. A value of 0 disables the early retry. Allowed range: 0 to 3600.                      |                                                            |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.geo_download_timeout**                           | Timeout, in milliseconds, of the GeoIP database download.                                    | 60000                                                      |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.tzdb_path**                                      | Directory of the local IANA time zone database.                                              | /var/wazuh-manager/data/tzdb                               |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.tzdb_auto_update**                               | Whether the engine downloads time zone database updates.                                     | false                                                      |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.tzdb_force_version_update**                      | Time zone database version to install instead of the detected one. Empty means none.         | ""                                                         |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.streamlog_base_path**                            | Base directory of the events and dumper stream log files.                                    | /var/wazuh-manager/logs/                                   |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.streamlog_compress**                             | Whether rotated stream log files are compressed.                                             | true                                                       |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.streamlog_compression_level**                    | Compression level of rotated stream log files. Allowed range: 1 to 9, also when              | 5                                                          |
|                                                              | analysisd.streamlog_compress is false.                                                       |                                                            |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.streamlog_events_pattern**                       | File name pattern of the events stream log, relative to analysisd.streamlog_base_path.       | ${YYYY}/${MMM}/wazuh-${name}-${DD}                         |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.streamlog_events_max_size**                      | Maximum size, in bytes, of one events stream log file before rotation. A value of 0 disables | 0                                                          |
|                                                              | size-based rotation. A value below 1048576 is raised to 1048576.                             |                                                            |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.streamlog_events_buffer_size**                   | Capacity, in messages, of the write queue of the events stream log. A value of 0 means the   | 1048576                                                    |
|                                                              | default.                                                                                     |                                                            |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.streamlog_dumper_pattern**                       | File name pattern of the dumper stream log, relative to analysisd.streamlog_base_path.       | ${YYYY}/${MMM}/wazuh-${name}-${DD}                         |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.streamlog_dumper_max_size**                      | Maximum size, in bytes, of one dumper stream log file before rotation. A value of 0 disables | 0                                                          |
|                                                              | size-based rotation. A value below 1048576 is raised to 1048576.                             |                                                            |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.streamlog_dumper_buffer_size**                   | Capacity, in messages, of the write queue of the dumper stream log. A value of 0 means the   | 1048576                                                    |
|                                                              | default.                                                                                     |                                                            |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.streamlog_max_files**                            | Maximum number of rotated files kept in each stream log directory before the oldest is       | 90                                                         |
|                                                              | deleted.                                                                                     |                                                            |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.streamlog_max_accumulated_size**                 | Maximum total size, in bytes, of the rotated files in each stream log directory.             | 21474836480 (20 GB)                                        |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.dumper_enabled**                                 | Whether the event dumper, which writes every incoming event to the dumper stream log, is     | false                                                      |
|                                                              | active at start.                                                                             |                                                            |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.server_api_timeout**                             | Timeout, in milliseconds, of a test run of the engine API. Allowed range: 1 to 2147483647.   | 5000                                                       |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.server_api_payload_max_bytes**                   | Maximum request payload size, in bytes, of the engine API. A value of 0 means unlimited.     | 0                                                          |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.api_resource_payload_max_bytes**                 | Maximum payload size, in bytes, of a resource sent to the engine API.                        | 50000                                                      |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.api_resource_kvdb_payload_max_bytes**            | Maximum payload size, in bytes, of a KVDB resource sent to the engine API.                   | 100000                                                     |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.server_enable_event_processing**                 | Whether the engine processes events. With false, the Wazuh manager starts but processes no   | true                                                       |
|                                                              | events, and synchronizes no content.                                                         |                                                            |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.store_path**                                     | Directory of the compiled policy store.                                                      | /var/wazuh-manager/data/store                              |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.output_path**                                    | Directory of the default output definitions.                                                 | /etc/wazuh-manager/outputs/                                |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.cm_ruleset_path**                                | Directory of the ruleset synchronized from the Wazuh indexer.                                | /var/wazuh-manager/data/ruleset                            |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.kvdb_ioc_path**                                  | Directory of the IoC key-value databases.                                                    | /var/wazuh-manager/data/kvdb-ioc                           |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.kvdb_ioc_input_path**                            | The only directory the POST /content/ioc/update API request reads IoC files from. The        | /var/wazuh-manager/data/ioc-input                          |
|                                                              | installation doesn't create it, so the request is refused until you create it, readable by   |                                                            |
|                                                              | the wazuh-manager user. The Wazuh manager gets its IoC data from the Wazuh indexer.          |                                                            |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.geo_db_path**                                    | Directory of the downloaded GeoIP database. Read only while GeoIP synchronization is         | /var/wazuh-manager/data/mmdb                               |
|                                                              | enabled.                                                                                     |                                                            |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.geo_manifest_url**                               | URL of the GeoIP database manifest used to check for updates:                                | See description                                            |
|                                                              | https://api.cloud.wazuh.com/maxmind_geoip/manifest.json.                                     |                                                            |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.pid_path**                                       | Directory of the engine PID file. Don't change it: wazuh-manager-control looks for the PID   | /var/wazuh-manager/var/run/                                |
|                                                              | file only in the default directory, and the start fails without it.                          |                                                            |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.server_api_socket**                              | Socket of the engine API. Don't change it: wazuh-manager-control and the Wazuh manager API   | /var/wazuh-manager/queue/sockets/engine-api-http.sock      |
|                                                              | use the default path.                                                                        |                                                            |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+
| **analysisd.server_enriched_events_socket**                  | Socket that receives the events to process. Don't change it: wazuh-manager-remoted and the   | /var/wazuh-manager/queue/sockets/engine-ingest-http.sock   |
|                                                              | vulnerability scanner use the default path.                                                  |                                                            |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+------------------------------------------------------------+

.. note::

   The ``analysisd.*`` values must match their type: ``true`` or ``false`` for a boolean, and decimal digits for an integer. A value of the wrong type, or outside its allowed range, stops ``wazuh-manager-analysisd``. ``wazuh-manager-analysisd -t``, which ``wazuh-manager-control`` runs before every ``start``, ``restart``, ``reload`` and ``check``, applies the same checks, so the Wazuh manager refuses the change before it stops any daemon. An unknown ``analysisd.*`` key has no effect.

Remoted
^^^^^^^^^^^^^^^^^^^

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
| **remoted.rlimit_nofile**                        | Maximum number of file descriptors that the Remoted process can open. When the legacy listener | 65536                    | Integer from 1024 to 1048576         |
|                                                  | for Wazuh 4.x agents is enabled, Remoted keeps a reserve of ``2 x                              |                          |                                      |
|                                                  | remoted.max_parallel_connections + 256`` descriptors, at most half the limit. With the default |                          |                                      |
|                                                  | values, the reserve is ``768``. Remoted closes a new legacy TCP connection that needs a        |                          |                                      |
|                                                  | descriptor inside the reserve and logs ``Closed <N> legacy TCP connection(s) at accept: the    |                          |                                      |
|                                                  | descriptor reserve was reached``. Raise ``remoted.rlimit_nofile`` if you see this warning.     |                          |                                      |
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
| **remoted.legacy_task_polling_interval**         | Interval, in seconds, between the polls of the pending tasks of the agents older than 5.0.0    | 900                      | Integer from 300 to 86400            |
|                                                  | that connect over TCP. Remoted delivers their remote_upgrade (WPK) tasks over the legacy       |                          |                                      |
|                                                  | connection. Agents that connect over UDP are not polled: their tasks stay pending until they   |                          |                                      |
|                                                  | expire. Keep it well below task-manager.task_ttl.                                              |                          |                                      |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.unauthenticated_timeout**              | Seconds a legacy TCP connection can stay open without sending a message that decrypts with a   | 60                       | Integer from 10 to 3600              |
|                                                  | registered agent key. Remoted closes it after that time.                                       |                          |                                      |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.unauthenticated_max**                  | Maximum number of legacy TCP connections open at once without authenticating. Remoted closes a | 16384                    | Integer from 64 to 1048576           |
|                                                  | new connection that arrives at the limit. Keep it well below remoted.rlimit_nofile.            |                          |                                      |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.max_handshakes_per_source**            | Maximum connections from one address that can be in the TLS handshake at once. Remoted closes  | 32                       | Integer from 0 to 65536              |
|                                                  | one more from that address when it accepts it. A value of 0 disables the limit.                |                          |                                      |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.max_requests_per_agent**               | Maximum requests one agent can have open at once on the authenticated routes. Remoted answers  | 6                        | Integer from 1 to 65536              |
|                                                  | one more with HTTP 503. An agent opens up to 5 requests in normal operation.                   |                          |                                      |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.max_inflight_bytes_per_agent**         | Maximum bytes of decoded request bodies one agent can hold at once across its open requests. A | 0                        | Integer from 0 to 1073741824         |
|                                                  | value of 0 means half of remoted.max_inflight_bytes. A value below                             |                          |                                      |
|                                                  | remoted.auth_max_decoded_body_size is raised to it.                                            |                          |                                      |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.auth_max_decoded_body_size**           | Maximum size, in bytes, of an authenticated request body after zstd decompression. Remoted     | 33554432 (32 MiB)        | Integer from 1048576 to 1073741824   |
|                                                  | answers a larger body with HTTP 413. A value below remoted.auth_max_body_size is raised to it. |                          |                                      |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.downstream_stateful_retry_after**      | Value, in seconds, of the Retry-After header of the HTTP 503 answer sent when                  | 20                       | Integer from 0 to 3600               |
|                                                  | remoted.downstream_stateful_response_timeout elapses. A value of 0 sends no header.            |                          |                                      |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.downstream_io_threads**                | Number of threads of the client that forwards agent requests to local services. A value of 0   | 0                        | Integer from 0 to 256                |
|                                                  | uses the CPU count.                                                                            |                          |                                      |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.downstream_post_process_threads**      | Number of threads that build the reply once a local service answers. A value of 0 uses the CPU | 0                        | Integer from 0 to 256                |
|                                                  | count.                                                                                         |                          |                                      |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.downstream_max_response_body_size**    | Maximum size, in bytes, of the answer of a local service.                                      | 10485760 (10 MiB)        | Integer from 1048576 to 67108864     |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.control_keepalive_throttle**           | Minimum seconds between two wazuh-db keepalive writes for the same agent. Keep it below half   | 60                       | Integer from 1 to 3600               |
|                                                  | of agents_disconnection_time.                                                                  |                          |                                      |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.control_groups_refresh_interval**      | Seconds between refreshes of the cached group list used to answer agent control requests.      | 1                        | Integer from 1 to 3600               |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.control_wdb_request_connections**      | Number of wazuh-db connections used to answer agent control requests.                          | 4                        | Integer from 1 to 64                 |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.control_wdb_roundtrip_deadline**       | Milliseconds a wazuh-db request can take, from when it is queued until its answer, before      | 5000                     | Integer from 100 to 30000            |
|                                                  | remoted gives up.                                                                              |                          |                                      |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.control_wdb_max_queue_size**           | Maximum number of queued wazuh-db requests.                                                    | 10000                    | Integer from 100 to 1000000          |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.control_tm_concurrency**               | Maximum number of task manager requests in progress at once.                                   | 4                        | Integer from 1 to 64                 |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.control_tm_deadline**                  | Milliseconds one task manager request can take.                                                | 2000                     | Integer from 100 to 30000            |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.control_tm_max_queue_size**            | Maximum number of queued task manager requests.                                                | 10000                    | Integer from 100 to 1000000          |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.vd_scan_read_timeout**                 | Seconds to wait for the vulnerability scanner to accept an on-demand scan request.             | 5                        | Integer from 1 to 300                |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+
| **remoted.vd_scan_write_timeout**                | Seconds to wait while sending an on-demand scan request to the vulnerability scanner.          | 5                        | Integer from 1 to 300                |
+--------------------------------------------------+------------------------------------------------------------------------------------------------+--------------------------+--------------------------------------+

Agent module limits
^^^^^^^^^^^^^^^^^^^

Remoted also reads the ``fim.*_limit``, ``syscollector.*_limit`` and ``sca.checks_limit`` internal options. They are the inventory limits the Wazuh manager sends to every Wazuh 5.x agent, which applies them. Remoted reads them when it starts. Set the same values on every cluster node.

+----------------------------------------------+-----------------+--------------------------------+
| Setting                                      | Default value   | Allowed values                 |
+==============================================+=================+================================+
| **fim.file_limit**                           | 30000           | Integer from 0 to 2147483647   |
+----------------------------------------------+-----------------+--------------------------------+
| **fim.registry_key_limit**                   | 30000           | Integer from 0 to 2147483647   |
+----------------------------------------------+-----------------+--------------------------------+
| **fim.registry_value_limit**                 | 30000           | Integer from 0 to 2147483647   |
+----------------------------------------------+-----------------+--------------------------------+
| **syscollector.hotfixes_limit**              | 30000           | Integer from 0 to 2147483647   |
+----------------------------------------------+-----------------+--------------------------------+
| **syscollector.packages_limit**              | 30000           | Integer from 0 to 2147483647   |
+----------------------------------------------+-----------------+--------------------------------+
| **syscollector.processes_limit**             | 30000           | Integer from 0 to 2147483647   |
+----------------------------------------------+-----------------+--------------------------------+
| **syscollector.ports_limit**                 | 30000           | Integer from 0 to 2147483647   |
+----------------------------------------------+-----------------+--------------------------------+
| **syscollector.network_iface_limit**         | 30000           | Integer from 0 to 2147483647   |
+----------------------------------------------+-----------------+--------------------------------+
| **syscollector.network_protocol_limit**      | 30000           | Integer from 0 to 2147483647   |
+----------------------------------------------+-----------------+--------------------------------+
| **syscollector.network_address_limit**       | 30000           | Integer from 0 to 2147483647   |
+----------------------------------------------+-----------------+--------------------------------+
| **syscollector.hardware_limit**              | 30000           | Integer from 0 to 2147483647   |
+----------------------------------------------+-----------------+--------------------------------+
| **syscollector.os_info_limit**               | 30000           | Integer from 0 to 2147483647   |
+----------------------------------------------+-----------------+--------------------------------+
| **syscollector.users_limit**                 | 30000           | Integer from 0 to 2147483647   |
+----------------------------------------------+-----------------+--------------------------------+
| **syscollector.groups_limit**                | 30000           | Integer from 0 to 2147483647   |
+----------------------------------------------+-----------------+--------------------------------+
| **syscollector.services_limit**              | 30000           | Integer from 0 to 2147483647   |
+----------------------------------------------+-----------------+--------------------------------+
| **syscollector.browser_extensions_limit**    | 30000           | Integer from 0 to 2147483647   |
+----------------------------------------------+-----------------+--------------------------------+
| **sca.checks_limit**                         | 30000           | Integer from 0 to 2147483647   |
+----------------------------------------------+-----------------+--------------------------------+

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

Wazuh clusterd
^^^^^^^^^^^^^^^

The ``wazuh_clusterd.*`` internal options configure the Wazuh cluster daemon.

+----------------------------+-----------------------------------------------------+-----------------+----------------------------------------+
| Setting                    | Description                                         | Default value   | Allowed values                         |
+============================+=====================================================+=================+========================================+
| **wazuh_clusterd.debug**   | Debug logging level for the Wazuh cluster daemon. A | 0               | 0 (disabled), 1 (basic), 2 (verbose)   |
|                            | value other than 0 overrides the -d option of       |                 |                                        |
|                            | wazuh-manager-clusterd. When it is absent or 0, the |                 |                                        |
|                            | -d level applies. Any other value stops             |                 |                                        |
|                            | wazuh-manager-clusterd, and wazuh-manager-control   |                 |                                        |
|                            | refuses to start the Wazuh manager.                 |                 |                                        |
+----------------------------+-----------------------------------------------------+-----------------+----------------------------------------+

Database sync
^^^^^^^^^^^^^^^

The ``wazuh_database.*`` internal options configure the database sync module of ``wazuh-manager-modulesd``. They don't configure the Wazuh database daemon, ``wazuh-manager-db``, which uses the ``wazuh_db.*`` options described in `Wazuh DB`_. Each value must be a plain non-negative integer inside its range. Any other value makes ``wazuh-manager-modulesd`` exit with error ``(2302)``, and ``wazuh-manager-control check`` refuses it too. Restart the Wazuh manager after a change.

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

These internal options apply to every module of ``wazuh-manager-modulesd``. ``wazuh.thread_stack_size`` also applies to ``wazuh-manager-remoted``. A value out of range stops the daemon at start.

+------------------------------------+----------------------------------------------------------------------+---------------+------------------+
| Setting                            | Description                                                          | Default value | Allowed values   |
+====================================+======================================================================+===============+==================+
| **wazuh_modules.debug**            | Debug level of wazuh-manager-modulesd. The -d option overrides it.   | 0             | 0 to 2           |
+------------------------------------+----------------------------------------------------------------------+---------------+------------------+
| **wazuh_modules.rlimit_nofile**    | File descriptor limit of wazuh-manager-modulesd.                     | 65536         | 8192 to 1048576  |
+------------------------------------+----------------------------------------------------------------------+---------------+------------------+
| **wazuh_modules.socket_timeout**   | Maximum time, in seconds, a local client of the                      | 1             | 1 to 60          |
|                                    | wazuh-manager-modulesd socket can wait between two parts of its      |               |                  |
|                                    | request, or before reading the reply.                                |               |                  |
+------------------------------------+----------------------------------------------------------------------+---------------+------------------+
| **wazuh_modules.max_eps**          | Events per second of the agent modules. The manager reads and checks | 100           | 1 to 1000        |
|                                    | it, but no manager module uses it.                                   |               |                  |
+------------------------------------+----------------------------------------------------------------------+---------------+------------------+
| **wazuh_modules.task_nice**        | Nice value of the programs a module runs. No manager module runs     | 10            | -20 to 19        |
|                                    | one.                                                                 |               |                  |
+------------------------------------+----------------------------------------------------------------------+---------------+------------------+
| **wazuh_modules.kill_timeout**     | Seconds a child process of a module has to exit at shutdown. No      | 10            | 0 to 3600        |
|                                    | manager module starts one.                                           |               |                  |
+------------------------------------+----------------------------------------------------------------------+---------------+------------------+
| **wazuh.thread_stack_size**        | Stack size, in KiB, of the threads of wazuh-manager-remoted and      | 8192          | 2048 to 65536    |
|                                    | wazuh-manager-modulesd. The daemons read it when they create a       |               |                  |
|                                    | thread, so wazuh-manager-control check doesn't catch a value out of  |               |                  |
|                                    | range. That value stops the daemon at start.                         |               |                  |
+------------------------------------+----------------------------------------------------------------------+---------------+------------------+

Inventory sync server
^^^^^^^^^^^^^^^^^^^^^

The ``wazuh_modules.inventory_sync_server_*`` internal options configure the Inventory Sync Server module, which receives the inventory and state data of the Wazuh agents and writes it to the Wazuh indexer. A value outside the allowed range, or a value that isn't a number, stops ``wazuh-manager-modulesd`` at start with error ``(2302)``. ``wazuh-manager-control check`` and every start, restart, or reload refuse it. A change applies at the next restart or reload.

+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| Setting                                                                          | Description                                                | Default value        | Allowed values           |
+==================================================================================+============================================================+======================+==========================+
| **wazuh_modules.inventory_sync_server_io_threads**                               | Threads that serve the agent synchronization requests. A   | 0                    | 0 to 128                 |
|                                                                                  | value of 0 uses the CPU count.                             |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| **wazuh_modules.inventory_sync_server_concurrent_accepts**                       | Connection accept operations kept in progress.             | 2                    | 0 to 64                  |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| **wazuh_modules.inventory_sync_server_buffer_size**                              | Read buffer of each connection, in bytes.                  | 8192                 | 0 to 1048576             |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| **wazuh_modules.inventory_sync_server_max_body_size**                            | Maximum request body size, in bytes. A larger request is   | 0                    | 0 to 536870912           |
|                                                                                  | answered with HTTP 413. A value of 0 sets no limit of its  |                      |                          |
|                                                                                  | own.                                                       |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| **wazuh_modules.inventory_sync_server_max_url_size**                             | Maximum request URL size, in bytes. A longer one is        | 2048                 | 0 to 65536               |
|                                                                                  | answered with HTTP 414.                                    |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| **wazuh_modules.inventory_sync_server_max_header_name_size**                     | Maximum header name size, in bytes. A longer one is        | 256                  | 0 to 65536               |
|                                                                                  | answered with HTTP 431.                                    |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| **wazuh_modules.inventory_sync_server_max_header_value_size**                    | Maximum header value size, in bytes. A longer one is       | 8192                 | 0 to 1048576             |
|                                                                                  | answered with HTTP 431.                                    |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| **wazuh_modules.inventory_sync_server_header_timeout**                           | Seconds from the connection to a complete request header.  | 10                   | 0 to 3600                |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| **wazuh_modules.inventory_sync_server_body_timeout**                             | Seconds from the header to a complete request body.        | 30                   | 0 to 3600                |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| **wazuh_modules.inventory_sync_server_response_timeout**                         | Seconds from the start of the processing to a delivered    | 300                  | 0 to 3600                |
|                                                                                  | response.                                                  |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| **wazuh_modules.inventory_sync_server_write_timeout**                            | Seconds allowed to write one response.                     | 10                   | 0 to 3600                |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| **wazuh_modules.inventory_sync_server_drain_timeout**                            | Seconds the module waits at shutdown for requests in       | 2                    | 0 to 10                  |
|                                                                                  | progress before it closes their connections.               |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| **wazuh_modules.inventory_sync_server_max_parallel_connections**                 | Maximum simultaneous connections. One more is answered     | 1024                 | 0 to 65536               |
|                                                                                  | with HTTP 503 and closed.                                  |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| **wazuh_modules.inventory_sync_server_max_inflight_bytes**                       | Maximum total bytes of request payloads in progress. More  | 268435456 (256 MiB)  | 0, or 1 to 2147483647    |
|                                                                                  | is answered with HTTP 503. A value of 0 means unlimited.   |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| **wazuh_modules.inventory_sync_server_reserved_control_connections**             | Connections kept for control requests, which data requests | 64                   | 0 to 256                 |
|                                                                                  | can't use. At most a quarter of max_parallel_connections.  |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| **wazuh_modules.inventory_sync_server_control_max_body_bytes**                   | Maximum body size, in bytes, of a control request. A       | 65536                | 0 to 1048576             |
|                                                                                  | larger one is answered with HTTP 413.                      |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| **wazuh_modules.inventory_sync_server_control_max_sessions**                     | Maximum concurrent control sessions. One more is answered  | 256                  | 0 to 1024                |
|                                                                                  | with HTTP 503.                                             |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| **wazuh_modules.inventory_sync_server_sync_workers**                             | Workers that apply the accepted synchronization sessions.  | 0                    | 0 to 64                  |
|                                                                                  | A value of 0 uses half the CPU count, minimum 1.           |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| **wazuh_modules.inventory_sync_server_sync_queue_bytes**                         | Maximum bytes of sessions accepted but not applied yet.    | 67108864 (64 MiB)    | 1048576 to 1073741824    |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| **wazuh_modules.inventory_sync_server_vd_feed_retry_after_seconds**              | Value, in seconds, of the Retry-After header of the HTTP   | 10                   | 10 to 1800               |
|                                                                                  | 503 answer sent while the vulnerability feed isn't ready.  |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| **wazuh_modules.inventory_sync_server_vd_workers**                               | Workers that run vulnerability detection scans. A value of | 0                    | 0 to 64                  |
|                                                                                  | 0 uses half the CPU count, minimum 1.                      |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| **wazuh_modules.inventory_sync_server_vd_scan_queue_slots**                      | Sessions and on-demand scans that can wait for a           | 0                    | 0 to 256                 |
|                                                                                  | vulnerability detection worker. A value of 0 means twice   |                      |                          |
|                                                                                  | vd_workers.                                                |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| **wazuh_modules.inventory_sync_server_max_sessions_per_agent**                   | Sessions one agent can have accepted and not answered yet. | 2                    | 1 to 1024                |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| **wazuh_modules.inventory_sync_server_session_query_batch_size**                 | Page size of the Wazuh indexer searches that verify the    | 0                    | 0, or 100 to 10000       |
|                                                                                  | checksums of an agent. A value of 0 means 1000.            |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| **wazuh_modules.inventory_sync_server_indexer_sync_max_bulk_size**               | Request payload bytes after which a worker sends its batch | 10485760 (10 MiB)    | 4096 to 104857600        |
|                                                                                  | to the Wazuh indexer.                                      |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| **wazuh_modules.inventory_sync_server_indexer_sync_connector_max_bulk_size**     | Maximum size, in bytes, of one bulk request of the         | 10485760 (10 MiB)    | 4096 to 104857600        |
|                                                                                  | synchronization connector.                                 |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| **wazuh_modules.inventory_sync_server_indexer_sync_flush_interval_seconds**      | Has no effect. The module sends each batch when it is      | 20                   | 1 to 3600                |
|                                                                                  | complete.                                                  |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| **wazuh_modules.inventory_sync_server_indexer_sync_max_retry_delay_seconds**     | Maximum delay, in seconds, between retries of a failed     | 15                   | 1 to 3600                |
|                                                                                  | synchronization request.                                   |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| **wazuh_modules.inventory_sync_server_indexer_sync_request_timeout_seconds**     | Timeout, in seconds, of one synchronization request.       | 60                   | 1 to 3600                |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| **wazuh_modules.inventory_sync_server_indexer_sync_max_retry_attempts**          | Maximum retries of a failed synchronization request. A     | 5                    | 0 to 1000                |
|                                                                                  | value of 0 removes the limit.                              |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| **wazuh_modules.inventory_sync_server_indexer_sync_max_retry_duration_seconds**  | Maximum time, in seconds, spent retrying a failed          | 15                   | 0 to 3600                |
|                                                                                  | synchronization request. A value of 0 removes the limit.   |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| **wazuh_modules.inventory_sync_server_indexer_async_bulk_max_bytes**             | Maximum size, in bytes, of one bulk request of the         | 4194304 (4 MiB)      | 4096 to 104857600        |
|                                                                                  | asynchronous connector.                                    |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| **wazuh_modules.inventory_sync_server_indexer_async_flush_interval_seconds**     | Interval, in seconds, between flushes of the asynchronous  | 20                   | 1 to 3600                |
|                                                                                  | connector.                                                 |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| **wazuh_modules.inventory_sync_server_indexer_async_max_retry_delay_seconds**    | Maximum delay, in seconds, between retries of a failed     | 15                   | 1 to 3600                |
|                                                                                  | asynchronous request.                                      |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| **wazuh_modules.inventory_sync_server_indexer_async_logger_queue_size**          | Bulk error responses that can wait to be logged. Items the | 8                    | 1 to 65536               |
|                                                                                  | Wazuh indexer rejects with HTTP ``429`` or                 |                      |                          |
|                                                                                  | ``cluster_block_exception`` are retried independently of   |                      |                          |
|                                                                                  | this queue.                                                |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| **wazuh_modules.inventory_sync_server_indexer_async_logger_threads**             | Threads that log bulk error responses.                     | 1                    | 1 to 64                  |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| **wazuh_modules.inventory_sync_server_indexer_async_request_timeout_seconds**    | Timeout, in seconds, of one asynchronous request.          | 60                   | 1 to 3600                |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| **wazuh_modules.inventory_sync_server_indexer_async_max_queue_bytes**            | Maximum bytes waiting in the asynchronous queue. A value   | 67108864 (64 MiB)    | 0, or 1 to 2147483647    |
|                                                                                  | of 0 means unlimited.                                      |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+
| **wazuh_modules.inventory_sync_server_indexer_monitoring_interval_seconds**      | Interval, in seconds, between the checks of the Wazuh      | 10                   | 1 to 3600                |
|                                                                                  | indexer hosts.                                             |                      |                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------+----------------------+--------------------------+

Vulnerability scanner
^^^^^^^^^^^^^^^^^^^^^^^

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
| **vulnerability-detection.scan_workers**               | Concurrent vulnerability scan slots (0 = half the host's cores, minimum 1).        | 0             | 0 to 64                              |
+--------------------------------------------------------+------------------------------------------------------------------------------------+---------------+--------------------------------------+
| **wazuh_modules.manager_task_max_pending_scans**       | Pending on-demand (POST /scan/vd) scan tasks allowed before admission answers 503. | 64            | 0 (unlimited) to 1000000             |
+--------------------------------------------------------+------------------------------------------------------------------------------------+---------------+--------------------------------------+
| **wazuh_modules.manager_task_vd_scan_timeout**         | Seconds the dispatcher allows one scan before abandoning and re-queueing it.       | 300           | 1 to 3600 (seconds)                  |
+--------------------------------------------------------+------------------------------------------------------------------------------------+---------------+--------------------------------------+
| **wazuh_modules.manager_task_create_timeout**          | Seconds admission allows for recording the scan task.                              | 2             | 1 to 60 (seconds)                    |
+--------------------------------------------------------+------------------------------------------------------------------------------------+---------------+--------------------------------------+
| **wazuh_modules.indexer_max_retry_attempts**           | Maximum retries of a failed Wazuh indexer request. A value of 0 removes the limit. | 5             | Integer from 0 to 1000               |
+--------------------------------------------------------+------------------------------------------------------------------------------------+---------------+--------------------------------------+
| **wazuh_modules.indexer_max_retry_duration_seconds**   | Maximum time, in seconds, spent retrying a failed Wazuh indexer request. A value   | 15            | Integer from 0 to 3600               |
|                                                        | of 0 removes the limit.                                                            |               |                                      |
+--------------------------------------------------------+------------------------------------------------------------------------------------+---------------+--------------------------------------+

Recurring manager tasks (wazuh_modules.manager_task_*)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The ``wazuh_modules.manager_task_*`` internal options configure the task manager and its recurring tasks, such as log rotation and the agent disconnection and retention sweeps. The ``wazuh_modules.upgrade_*`` options configure the agent upgrades it runs. ``wazuh-manager-modulesd`` reads them when it starts, and a value out of range stops it.

+------------------------------------------------------------+--------------------------------------------------------------+--------------------+------------------+
| Setting                                                    | Description                                                  | Default value      | Allowed values   |
+============================================================+==============================================================+====================+==================+
| **wazuh_modules.manager_task_monitor_agents**              | Whether the disconnection sweep runs. The retention sweep    | 1                  | 0 or 1           |
|                                                            | depends on wazuh_modules.manager_task_delete_old_agents.     |                    |                  |
+------------------------------------------------------------+--------------------------------------------------------------+--------------------+------------------+
| **wazuh_modules.manager_task_delete_old_agents**           | Retention window, in minutes, for long-disconnected agents,  | 0                  | 0 to 9600        |
|                                                            | on top of agents_disconnection_time. A value of 0 disables   |                    |                  |
|                                                            | it.                                                          |                    |                  |
+------------------------------------------------------------+--------------------------------------------------------------+--------------------+------------------+
| **wazuh_modules.manager_task_delete_old_batch**            | Agents the retention sweep examines per attempt.             | 200                | 1 to 100000      |
+------------------------------------------------------------+--------------------------------------------------------------+--------------------+------------------+
| **wazuh_modules.manager_task_delete_old_budget**           | Seconds a retention sweep attempt can run.                   | 30                 | 1 to 3600        |
+------------------------------------------------------------+--------------------------------------------------------------+--------------------+------------------+
| **wazuh_modules.manager_task_disconnect_log_max**          | Agents the disconnection sweep names in the log per run. A   | 200                | 0 to 1000000     |
|                                                            | value of 0 names none.                                       |                    |                  |
+------------------------------------------------------------+--------------------------------------------------------------+--------------------+------------------+
| **wazuh_modules.manager_task_log_rotate**                  | Whether log rotation happens. A value of 0 disables both the | 1                  | 0 or 1           |
|                                                            | daily and the size-based rotation.                           |                    |                  |
+------------------------------------------------------------+--------------------------------------------------------------+--------------------+------------------+
| **wazuh_modules.manager_task_log_day_wait**                | Offset from local midnight, in seconds, of the daily         | 10                 | 1 to 600         |
|                                                            | rotation.                                                    |                    |                  |
+------------------------------------------------------------+--------------------------------------------------------------+--------------------+------------------+
| **wazuh_modules.manager_task_log_compress**                | Whether rotated logs are compressed with gzip.               | 1                  | 0 or 1           |
+------------------------------------------------------------+--------------------------------------------------------------+--------------------+------------------+
| **wazuh_modules.manager_task_log_keep_days**               | Days rotated logs are kept. A value of 0 keeps none.         | 31                 | 0 to 500         |
+------------------------------------------------------------+--------------------------------------------------------------+--------------------+------------------+
| **wazuh_modules.manager_task_log_size_rotate**             | Size, in MB, that triggers a rotation. A value of 0 disables | 512                | 0 to 4096        |
|                                                            | size-based rotation and keeps the daily one.                 |                    |                  |
+------------------------------------------------------------+--------------------------------------------------------------+--------------------+------------------+
| **wazuh_modules.manager_task_log_daily_rotations**         | Rotated files per day per log file.                          | 12                 | 1 to 256         |
+------------------------------------------------------------+--------------------------------------------------------------+--------------------+------------------+
| **wazuh_modules.manager_task_max_attempts**                | Attempts before a task becomes dead_letter, for task types   | 8                  | 1 to 1000        |
|                                                            | that have a limit.                                           |                    |                  |
+------------------------------------------------------------+--------------------------------------------------------------+--------------------+------------------+
| **wazuh_modules.manager_task_max_defer**                   | Consecutive deferrals before a task becomes dead_letter.     | 48                 | 1 to 10000       |
+------------------------------------------------------------+--------------------------------------------------------------+--------------------+------------------+
| **wazuh_modules.manager_task_backoff_base**                | First retry delay, in seconds. It doubles on each retry.     | 30                 | 1 to 3600        |
+------------------------------------------------------------+--------------------------------------------------------------+--------------------+------------------+
| **wazuh_modules.manager_task_backoff_cap**                 | Maximum retry and deferral delay, in seconds.                | 900                | 1 to 86400       |
+------------------------------------------------------------+--------------------------------------------------------------+--------------------+------------------+
| **wazuh_modules.manager_task_defer_base**                  | First deferral delay, in seconds.                            | 5                  | 1 to 3600        |
+------------------------------------------------------------+--------------------------------------------------------------+--------------------+------------------+
| **wazuh_modules.manager_task_poll_interval**               | Maximum time, in seconds, the scheduler sleeps between       | 60                 | 1 to 3600        |
|                                                            | checks.                                                      |                    |                  |
+------------------------------------------------------------+--------------------------------------------------------------+--------------------+------------------+
| **wazuh_modules.manager_task_sweep_interval**              | Interval, in seconds, between the checks for tasks whose     | 60                 | 1 to 3600        |
|                                                            | worker stopped.                                              |                    |                  |
+------------------------------------------------------------+--------------------------------------------------------------+--------------------+------------------+
| **wazuh_modules.manager_task_claim_grace**                 | Seconds before a claimed task can be reclaimed.              | 30                 | 1 to 3600        |
+------------------------------------------------------------+--------------------------------------------------------------+--------------------+------------------+
| **wazuh_modules.manager_task_wdb_timeout**                 | Timeout, in seconds, of each agent removal request the       | 10                 | 1 to 600         |
|                                                            | retention sweep sends to wazuh-manager-authd.                |                    |                  |
+------------------------------------------------------------+--------------------------------------------------------------+--------------------+------------------+
| **wazuh_modules.manager_task_delete_timeout**              | Timeout, in seconds, of one agent deletion task. It must be  | 600                | 1 to 7200        |
|                                                            | greater than wazuh_modules.manager_task_vd_scan_timeout.     |                    |                  |
+------------------------------------------------------------+--------------------------------------------------------------+--------------------+------------------+
| **wazuh_modules.manager_task_retention_days**              | Days completed, failed and superseded tasks are kept.        | 7                  | 1 to 3650        |
+------------------------------------------------------------+--------------------------------------------------------------+--------------------+------------------+
| **wazuh_modules.manager_task_dead_letter_retention_days**  | Days dead_letter tasks are kept.                             | 30                 | 1 to 3650        |
+------------------------------------------------------------+--------------------------------------------------------------+--------------------+------------------+
| **wazuh_modules.manager_task_history_per_schedule**        | Finished runs kept per schedule.                             | 20                 | 1 to 100000      |
+------------------------------------------------------------+--------------------------------------------------------------+--------------------+------------------+
| **wazuh_modules.manager_task_max_rows**                    | Maximum number of tasks kept. The oldest finished tasks are  | 100000             | 1 to 100000000   |
|                                                            | removed first.                                               |                    |                  |
+------------------------------------------------------------+--------------------------------------------------------------+--------------------+------------------+
| **wazuh_modules.manager_task_executor_threads**            | Threads that run manager tasks.                              | CPU count, from 2  | 1 to 64          |
|                                                            |                                                              | to 8               |                  |
+------------------------------------------------------------+--------------------------------------------------------------+--------------------+------------------+
| **wazuh_modules.manager_task_io_threads**                  | Threads that serve the task manager socket.                  | 2                  | 1 to 64          |
+------------------------------------------------------------+--------------------------------------------------------------+--------------------+------------------+
| **wazuh_modules.upgrade_workers**                          | Agent upgrade batches that run at once.                      | Half the CPU       | 1 to 16          |
|                                                            |                                                              | count, from 1 to 4 |                  |
+------------------------------------------------------------+--------------------------------------------------------------+--------------------+------------------+
| **wazuh_modules.upgrade_queue_depth**                      | Upgrade batches queued before a new request is refused.      | 8                  | 1 to 1000        |
+------------------------------------------------------------+--------------------------------------------------------------+--------------------+------------------+
| **wazuh_modules.upgrade_batch_deadline**                   | Seconds one upgrade batch can take before its remaining      | 180                | 10 to 3600       |
|                                                            | agents fail.                                                 |                    |                  |
+------------------------------------------------------------+--------------------------------------------------------------+--------------------+------------------+
| **wazuh_modules.upgrade_max_agents**                       | Maximum number of agents in one upgrade request.             | 500                | 1 to 100000      |
+------------------------------------------------------------+--------------------------------------------------------------+--------------------+------------------+
| **wazuh_modules.upgrade_download_attempts**                | Attempts to download a WPK package.                          | 3                  | 1 to 10          |
+------------------------------------------------------------+--------------------------------------------------------------+--------------------+------------------+
| **wazuh_modules.upgrade_download_timeout**                 | Timeout, in milliseconds, of one WPK download attempt.       | 45000              | 1000 to 600000   |
+------------------------------------------------------------+--------------------------------------------------------------+--------------------+------------------+
| **wazuh_modules.upgrade_max_concurrent_downloads**         | WPK downloads in progress at once.                           | 2                  | 1 to 32          |
+------------------------------------------------------------+--------------------------------------------------------------+--------------------+------------------+
| **wazuh_modules.upgrade_versions_ttl**                     | Seconds the versions file of a WPK repository is cached. A   | 300                | 0 to 86400       |
|                                                            | value of 0 downloads it every time.                          |                    |                  |
+------------------------------------------------------------+--------------------------------------------------------------+--------------------+------------------+

.. note::
   ``agents_disconnection_time`` (in ``<global>``) is shared with remoted and still governs how often the disconnection sweep runs and how long an agent must be silent - it is not a ``monitord.*``/``wazuh_modules.*`` internal option. Renamed-key warning: if you had any of these set under the old ``monitord.*`` names in ``wazuh-manager-internal-options.conf`` from an earlier build, rename them - an override under the old name is silently ignored rather than erroring.

Wazuh DB
^^^^^^^^^

The ``wazuh_db.*`` internal options configure the Wazuh database daemon (``wazuh-manager-db``).

+---------------------------------------------+----------------------------------------------------------------------------------------+-----------------+----------------------------------------+
| Setting                                     | Description                                                                            | Default value   | Allowed values                         |
+=============================================+========================================================================================+=================+========================================+
| **wazuh_db.debug**                          | Debug logging level for Wazuh DB. When ``wazuh-manager-control enable debug`` starts   | 0               | 0 (disabled), 1 (basic), 2 (verbose)   |
|                                             | the daemons in debug mode, ``wazuh-manager-db`` ignores this option.                   |                 |                                        |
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
--------------------------------------

The Wazuh agent uses the ``/var/ossec/etc/internal_options.conf`` file for its default internal settings.

To override an internal setting, add the option to ``/var/ossec/etc/local_internal_options.conf``. This file preserves custom settings when the Wazuh agent is upgraded.

The following tables list the settings and their default values, which are set in ``/var/ossec/etc/internal_options.conf``. To change a setting, add it to ``/var/ossec/etc/local_internal_options.conf`` and restart the Wazuh agent service.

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
| **agent.https_enroll_timeout**           | Time budget, in milliseconds, for each POST /enroll request: token enrollment at first       | 35000           | 1000 to 600000                                                    |
|                                          | start, ``wazuh-agent-auth``, and re-enrollment. Keep it above the Wazuh manager              |                 |                                                                   |
|                                          | ``remoted.http_request_timeout`` (30 seconds by default). Below ``30000``, the Wazuh agent   |                 |                                                                   |
|                                          | logs a warning.                                                                              |                 |                                                                   |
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
| **agent.https_unknown_agent_retry**      | Time, in milliseconds, that the Wazuh agent keeps retrying with its current key after a      | 30000           | 1000 to 600000                                                    |
|                                          | Wazuh manager node answers ``401 unknown_agent``, before it enrolls again. A node answers    |                 |                                                                   |
|                                          | ``unknown_agent`` until it has the key of a newly enrolled agent.                            |                 |                                                                   |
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

The ``wazuh_command.*`` internal options configure the Command module.

+-------------------------------------+---------------------------------------------------------------------------------------+-----------------+-----------------------------+
| Setting                             | Description                                                                           | Default value   | Allowed values              |
+=====================================+=======================================================================================+=================+=============================+
| **wazuh_command.remote_commands**   | Controls whether the Command module accepts commands from centralized configuration.  | 0               | 0 (disabled), 1 (enabled)   |
+-------------------------------------+---------------------------------------------------------------------------------------+-----------------+-----------------------------+
| **wazuh_command.split_output**      | Controls how the Command module sends output larger than one message (64 KB). With    | 1               | 0 (truncate), 1 (split)     |
|                                     | ``1``, it sends the output in several events split on line boundaries. With ``0``, it |                 |                             |
|                                     | truncates the output.                                                                 |                 |                             |
+-------------------------------------+---------------------------------------------------------------------------------------+-----------------+-----------------------------+

Syscheck
^^^^^^^^^^^^^^^^^^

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

Logcollector
^^^^^^^^^^^^^

The ``logcollector.*`` internal options configure the Logcollector module.

+-------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+----------------------------------------+
| Setting                                   | Description                                                                                  | Default value   | Allowed values                         |
+===========================================+==============================================================================================+=================+========================================+
| **logcollector.loop_timeout**             | Interval, in seconds, for checking monitored log files for changes. Each check reads         | 2               | Integer from 1 to 120                  |
|                                           | everything new in a file and queues it at once. A lower value sends smaller bursts to the    |                 |                                        |
|                                           | output queue (``logcollector.queue_size``).                                                  |                 |                                        |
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
| **logcollector.max_files**                | Maximum number of files that Logcollector can monitor simultaneously. On Linux and macOS, it | 1000            | Integer from 1 to 100000               |
|                                           | must be at most ``logcollector.rlimit_nofile`` minus 100, or ``wazuh-logcollector`` doesn't  |                 |                                        |
|                                           | start. On Windows, Logcollector caps it at 200.                                              |                 |                                        |
+-------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+----------------------------------------+
| **logcollector.sock_fail_time**           | Wait time, in seconds, before retrying a failed socket connection.                           | 300             | Integer from 1 to 3600                 |
+-------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+----------------------------------------+
| **logcollector.input_threads**            | Number of threads used to read log files.                                                    | 4               | Integer from 1 to 128                  |
+-------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+----------------------------------------+
| **logcollector.queue_size**               | Size of the internal output queue for collected log events. Logcollector keeps one queue for | 1024            | Integer from 128 to 220000             |
|                                           | each target, ``agent`` or a ``<socket>`` target. A line that does not fit in a full queue is |                 |                                        |
|                                           | dropped, counted in the ``drops`` value of the target in ``wazuh-logcollector.state``, and   |                 |                                        |
|                                           | reported at most once a minute as ``Target '<TARGET>' message queue is full (<SIZE>). <N>    |                 |                                        |
|                                           | log line(s) lost since the last warning.`` Set the queue to at least the peak lines per      |                 |                                        |
|                                           | second of the target times ``logcollector.loop_timeout``, with margin.                       |                 |                                        |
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
|                                           | formats (``$(host_ip)``). Logcollector resolves the address only when an ``<out_format>``    |                 |                                        |
|                                           | uses ``$(host_ip)``. It checks the interval on each ``logcollector.vcheck_files`` cycle, so  |                 |                                        |
|                                           | a change can take up to that long to show. A value of 0 means Logcollector never resolves    |                 |                                        |
|                                           | the address, so ``$(host_ip)`` is always ``0.0.0.0``.                                        |                 |                                        |
+-------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+----------------------------------------+
| **logcollector.debug**                    | Debug logging level for the Logcollector module.                                             | 0               | 0 (disabled), 1 (basic), 2 (verbose)   |
+-------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+----------------------------------------+

Rootcheck
^^^^^^^^^^^^^^^^^^^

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

+------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------------------------------------------+
| Setting                                  | Description                                                                                  | Default value   | Allowed values                                                    |
+==========================================+==============================================================================================+=================+===================================================================+
| **wazuh_modules.debug**                  | Debug logging level for the Wazuh modules daemon.                                            | 0               | 0 (disabled), 1 (basic), 2 (verbose)                              |
+------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------------------------------------------+
| **wazuh_modules.task_nice**              | Nice value for module tasks. A lower value means a higher priority.                          | 10              | Integer from -20 to 19                                            |
+------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------------------------------------------+
| **wazuh_modules.max_eps**                | Maximum number of events per second that each module sends.                                  | 100             | Integer from 1 to 1000                                            |
+------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------------------------------------------+
| **wazuh_modules.kill_timeout**           | Time, in seconds, that a module process has to quit, at shutdown or after a command times    | 10              | Integer from 0 to 3600                                            |
|                                          | out, before it's killed. 0 kills it immediately.                                             |                 |                                                                   |
+------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------------------------------------------+
| **wazuh_modules.socket_timeout**         | Longest time, in seconds, that a local client of the modules request socket can wait between | 1               | Integer from 1 to 60                                              |
|                                          | parts of its request, or before reading the reply, before the connection is dropped. Not     |                 |                                                                   |
|                                          | used on Windows.                                                                             |                 |                                                                   |
+------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------------------------------------------+
| **wazuh_modules.rlimit_nofile**          | Maximum number of file descriptors that the Wazuh modules can open.                          | 8192            | Integer from 8192 to 1048576                                      |
+------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------------------------------------------+
| **wazuh_modules.unmask_credentials**     | Shows the credentials set in ossec.conf (AWS keys, GitHub API token, Office 365 client       | 0               | 0 (masked), 1 (in clear)                                          |
|                                          | secret, MS Graph secret value, Azure keys) in clear in the agent's configuration report,     |                 |                                                                   |
|                                          | instead of \*\*\*\*\*.                                                                       |                 |                                                                   |
+------------------------------------------+----------------------------------------------------------------------------------------------+-----------------+-------------------------------------------------------------------+
