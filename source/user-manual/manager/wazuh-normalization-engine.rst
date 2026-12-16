.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: The Wazuh normalization engine is the event processing pipeline that decodes, enriches, and outputs events. Learn more in this section of the documentation.

Wazuh normalization engine
==========================

The Wazuh normalization engine is the event processing pipeline of the Wazuh manager. It transforms raw events into structured documents, enriches them with contextual information, and evaluates them against configured security policies. It then forwards the resulting events to the Wazuh indexer and other configured destinations.

The Wazuh normalization engine ingests events from monitored endpoints and from the :ref:`vulnerability detection service <vulnerability_detection_service>` for processing. During event processing, it retrieves resources such as decoders, integrations, policies, and key-value databases from the Wazuh indexer through the indexer connector.

The diagram below shows the Wazuh normalization engine and its relationships with other components.

.. thumbnail:: /images/manual/wazuh-server/normalization-engine-architecture.png
   :title: Normalization engine architecture
   :alt: Normalization engine architecture
   :align: center
   :width: 80%

.. _event_processing_pipeline:

Event processing pipeline
-------------------------

A security policy is an ordered pipeline of stages applied to each event. Each :doc:`space </user-manual/data-analysis/space>`, a namespace that scopes content, has its own policy. The policy lists the :doc:`integrations </user-manual/data-analysis/integration>` to evaluate, and each integration groups the :doc:`decoders </user-manual/data-analysis/decoders>` of one log source. The engine sends a copy of every incoming event to each active policy, so one event can produce one document per active policy.

The diagram below shows how an incoming event moves through the Wazuh normalization engine, including the modules involved at each stage until its output.

.. thumbnail:: /images/manual/wazuh-server/event-processing-workflow.png
   :title: Event processing workflow
   :alt: Event processing workflow
   :align: center
   :width: 80%

Policies consist of an ordered set of stages that perform pre-filtering, decoding, enrichment, post-filtering, and output delivery. The pre-filtering, enrichment, and post-filtering stages are optional, and each policy configuration can omit or disable them. Each event passes through the following ordered stages inside a policy:

-  **Pre-filtering** *(optional)*: Evaluated before decoding. If configured, events that do not satisfy the filter conditions are discarded immediately, avoiding unnecessary decoding work. If no pre-filter is configured, all events proceed to the decoding stage unconditionally.
-  :ref:`Decoding <decoding_process>`: Normalizes and extracts fields from the raw event, mapping them to the :ref:`Wazuh Common Schema (WCS) <wazuh_common_schema>`. This stage is mandatory as every event must traverse the decoder tree.
-  :ref:`Enrichment <enrichment>` *(optional)*: This stage involves plugins that augment the normalized event with additional context after decoding. Built-in plugins include GeoIP geolocation and indicator of compromise (IOC) matching. Enrichment can be fully disabled at the policy level. When disabled, the normalized event is passed directly to the next stage.
-  **Post-filtering** *(optional)*: Evaluated after enrichment (or after decoding if enrichment is disabled). If configured, events that do not satisfy the filter conditions are discarded before reaching the outputs. If no post-filter is configured, all events are forwarded unconditionally.
-  :ref:`Outputs <output_process>`: Sends the final processed events to the Wazuh indexer or other downstream components.

The following diagram shows the complete pipeline with all stages active. The optional stages are highlighted in yellow.

.. thumbnail:: /images/manual/wazuh-server/security-policy-dataflow.png
   :title: Security policy data flow
   :alt: Security policy data flow
   :align: center
   :width: 80%

Wazuh provides a built-in ``standard`` policy that covers all supported :ref:`log sources <wazuh_manager_data_sources>` and enables all its components to work out of the box. It includes pre-configured decoders, enrichments, and outputs for every integration supported by Wazuh. You can additionally define a ``custom`` policy to extend or adapt the processing pipeline to your specific needs.

.. _decoding_process:

Decoding process
^^^^^^^^^^^^^^^^

The decoding process converts the unstructured or semi-structured raw event received by the Wazuh normalization engine into a schema-based JSON document aligned with the :ref:`Wazuh Common Schema (WCS) <wazuh_common_schema>`.

All events enter the decoder stage through the ``root`` decoder, which acts as the entry point of the decoder tree. The root decoder evaluates the event and, upon matching, passes it down to the appropriate child decoders for progressively more specialized processing. Each decoder in the tree applies its own field mappings and transformations.

.. thumbnail:: /images/manual/wazuh-server/decoder-tree.png
   :title: Decoder tree
   :alt: Decoder tree
   :align: center
   :width: 80%

Decoders form a tree. An event that a decoder accepts moves on to that decoder's children for more specific parsing. To write your own decoders, see :doc:`Data analysis </user-manual/data-analysis/index>`.

Security enrichment process
^^^^^^^^^^^^^^^^^^^^^^^^^^^

The security enrichment process is divided into two consecutive stages in the :ref:`policy <data_analysis_key_concepts>`, which run between decoding and post-filtering.

-  The :ref:`pre-enrichment <pre_enrichment>` stage performs preliminary event adjustments and filtering before the enrichment stage is executed. It takes care of event control decisions.
-  The :ref:`enrichment <enrichment>` stage applies the enrichments configured in the policy, such as geolocation and autonomous system number (Geo/ASN) or IOC enrichments.

.. _pre_enrichment:

Pre-enrichment
~~~~~~~~~~~~~~

This stage prepares and filters the event before the configured :ref:`enrichments <enrichment>` are evaluated. It performs preliminary adjustments, enforces filtering decisions, and ensures that excluded events do not reach the enrichment stage.

The pre-enrichment stage performs the following actions:

-  **Space enrichment**: Adds the name of the policy space to the event, in the ``wazuh.space.name`` field.

Conceptually, the event is enriched with the space context as shown:

.. code-block:: json
   :emphasize-lines: 3-5

   {
     "wazuh": {
       "space": {
         "name": "standard|custom"
       }
     }
   }

-  **Discarded events filter**: The discarded events filter decides whether discarded events continue through the pipeline. A discarded event is an event that a decoder marks with the ``discard_event`` :doc:`helper function </user-manual/data-analysis/helper-functions>`, which sets the ``wazuh.space.event_discarded`` field to ``true``. This behavior is controlled by the ``index_discarded_events`` setting of the policy.
-  **Cleanup of decoder temporary variables**: Decoders can only map fields that belong to the WCS or to temporary variables. Temporary variables are used to store intermediate values that help decoders share information while processing an event. After decoding is complete, all temporary variables are automatically removed. This cleanup step always runs at the end of pre-enrichment and requires no user configuration. As a result, only WCS-compliant fields remain in the event, ensuring it can be successfully indexed by the Wazuh indexer.

.. _enrichment:

Enrichment
~~~~~~~~~~

The enrichments to apply are defined as an array within the policy document. During event processing, each configured enrichment is evaluated sequentially and applied according to its configuration.

The available enrichments include:

-  :ref:`Geo enrichment <geo_enrichment>`
-  :ref:`IOC enrichment <ioc_enrichment>`

.. _geo_enrichment:

Geo enrichment
""""""""""""""

Geo enrichment evaluates the event fields defined for Geo/ASN observation and, when applicable, adds location and autonomous system context to the event.

When a valid source value is found, Geo enrichment adds information such as:

-  Geographic location data
-  Country or city data
-  Autonomous System Number (ASN)
-  ASN organization

Conceptually, the event is enriched with the following Geo/ASN context:

.. code-block:: json

   {
     "source": {
       "ip": "8.8.8.8",
       "geo": {
         "country_name": "United States",
         "location": {
           "lat": 37.751,
           "lon": -97.822
         }
       },
       "as": {
         "number": 15169,
         "organization": {
           "name": "Google LLC"
         }
       }
     }
   }

.. _ioc_enrichment:

IOC enrichment
""""""""""""""

IOC enrichment evaluates the event fields defined for IOC observation and checks whether their values match known indicators of compromise.

Based on the observed field and the configured IOC types, IOC enrichment can evaluate values such as:

-  Connection-based indicators represented as ``ip:port``
-  Domains
-  URLs
-  Hashes
-  Other supported indicator values

If a match is found, the event is enriched with threat-related context associated with the matched indicator.

Conceptually, the event is enriched with the following threat context:

.. code-block:: json

   {
     "wazuh": {
       "threat": {
         "enrichments": [
           {
             "indicator": {
               "type": "connection",
               "name": "203.0.113.10:8010"
             },
             "matched": {
               "field": "source.ip, source.port"
             }
           }
         ]
       }
     }
   }

.. _output_process:

Output process
^^^^^^^^^^^^^^

Once an event completes the full processing pipeline, including decoding, optional enrichment, and optional post-filtering, it is forwarded to the output stage. Outputs are YAML definition files that deliver the decoded event to one or more configured destinations, such as the Wazuh indexer or a local file.

Unlike decoders and enrichment assets, which are pulled from the Wazuh indexer, outputs are bundled with the Wazuh manager installation and stored locally on the Wazuh manager endpoint.

Output directory structure
~~~~~~~~~~~~~~~~~~~~~~~~~~

Outputs are stored under ``/etc/wazuh-manager/outputs/`` and organized by space name.

.. code-block:: none

   /etc/wazuh-manager/outputs/
   ├── default/                          # Fallback outputs, applied to all spaces unless overridden
   │   ├── indexer.yml                   # Sends decoded events to the Wazuh indexer (enabled)
   │   └── file-output-integrations.yml  # Writes decoded events to a local file (disabled)
   ├── standard/                         # (Optional) Outputs specific to the standard space
   └── custom/                           # (Optional) Outputs specific to the custom space

To build the output stage for a security policy, the normalization engine looks for a directory whose name matches the policy space, such as ``standard`` or ``custom``. If that directory exists, only its outputs are loaded for that policy. If no space-specific directory is found, the normalization engine falls back to the ``default/`` directory, ensuring every policy has a working set of outputs from the start.

Default outputs
~~~~~~~~~~~~~~~

A default Wazuh manager installation includes the two outputs shown in the table below.

+----------------------------------+--------------------------------------------------------------+-------------------+
| **File**                         | **Description**                                              | **Default state** |
+==================================+==============================================================+===================+
| ``indexer.yml``                  | Forwards processed events to the configured Wazuh indexer    | Enabled           |
+----------------------------------+--------------------------------------------------------------+-------------------+
| ``file-output-integrations.yml`` | Writes processed events to a local file on the Wazuh manager | Disabled          |
+----------------------------------+--------------------------------------------------------------+-------------------+

The output stage operates as a broadcaster. It dispatches the processed event independently to every active output, allowing multiple destinations to receive the same processed event. The ``file-output-integrations.yml`` output writes each event to ``/var/wazuh-manager/logs/<SPACE>-wazuh-events-v5/<YEAR>/<MONTH>/wazuh-<SPACE>-wazuh-events-v5-<DAY>.json``, for example in the ``standard-wazuh-events-v5`` directory for the standard space. It compresses rotated files and deletes the oldest ones beyond 90 files or 20 GiB for each space.

.. thumbnail:: /images/manual/wazuh-server/event-flow-on-output.png
   :title: Event flow on output
   :alt: Event flow on output
   :align: center
   :width: 80%

Unclassified events
~~~~~~~~~~~~~~~~~~~

An event is unclassified when its ``wazuh.integration.category`` field has the value ``unclassified``. This category comes from a catch-all integration whose decoder accepts events that no other integration decoder matches.

The ``/etc/wazuh-manager/outputs/default/indexer.yml`` output sends unclassified events to the ``wazuh-events-v5-unclassified`` index only when the policy's ``index_unclassified_events`` setting is enabled. Otherwise, the Wazuh normalization engine does not index these events. The output sends other events to the ``wazuh-events-v5-<CATEGORY>`` index, where ``<CATEGORY>`` is the value of the ``wazuh.integration.category`` field.

The ``index_unclassified_events`` setting of the policy is ``false`` by default. To turn it on, follow :ref:`Enabling unclassified events storage <wazuh_indexer_indices_enabling_unclassified_events_storage>` in the Wazuh indexer manual.

To view these events in **Discover**, select an index pattern that matches ``wazuh-events-v5-unclassified*`` to view unclassified events, or ``wazuh-events-v5-*`` to view all indexed events.

Event format
------------

The Wazuh agent collects raw logs and forwards them to the Wazuh manager with added agent and cluster metadata. The Wazuh normalization engine then decodes, normalizes, and enriches each log into a schema-conformant JSON document.

The following sample logs illustrate the transformation process:

**Example of raw event on the Wazuh agent:**

.. code-block:: json

   {
      "version":"1.100000",
      "account_id":"123456789023",
      "region":"us-east-1",
      "vpc_id":"vpc-0000000",
      "query_timestamp":"2025-12-11T22:22:22Z",
      "query_name":"amazonlinux-2-repos-us-east-1.s3.dualstack.us-east-1.amazonaws.com.",
      "query_type":"AAAA",
      "query_class":"IN",
      "rcode":"NOERROR",
      "answers":[
         {
            "Rdata":"s3-r-w.dualstack.us-east-1.amazonaws.com.",
            "Type":"CNAME",
            "Class":"IN"
         },
         {
            "Rdata":"2a02:cf40:add:4444:9191:a9a9:aaaa:cccc",
            "Type":"AAAA",
            "Class":"IN"
         }
      ],
      "srcaddr":"203.0.113.10",
      "srcport":"8010",
      "transport":"UDP",
      "srcids":{}
   }

**Processed event:**

.. code-block:: json
   :emphasize-lines: 2-75,78-155

   {
     "wazuh": {
       "protocol": {
         "queue": 49,
         "location": "Wazuh-AWS"
       },
       "agent": {
         "host": {
           "os": {
             "name": "Rocky Linux",
             "version": "8.10",
             "platform": "rocky",
             "type": "linux"
           },
           "architecture": "x86_64",
           "hostname": "wazuh-agent-50-rocky8"
         },
         "id": "002",
         "name": "wazuh-agent-50-rocky8",
         "version": "v5.0.0",
         "groups": [
           "default"
         ]
       },
       "cluster": {
         "name": "wazuh",
         "node": "node01"
       },
       "integration": {
         "category": "cloud-services",
         "name": "aws",
         "decoders": [
           "decoder/core-wazuh-message/0",
           "decoder/aws-route53-resolver-logs/0"
         ]
       },
       "space": {
         "name": "standard"
       },
       "threat": {
         "enrichments": [
           {
             "indicator": {
               "confidence": 100,
               "feed": {
                 "name": "dyingbreeds_"
               },
               "first_seen": "2026-01-13T00:35:01.000Z",
               "id": "1718594",
               "last_seen": "2026-01-13T00:35:01.000Z",
               "name": "203.0.113.10:8010",
               "provider": "threat-fox",
               "software": {
                 "alias": [
                   "Unknown malware"
                 ],
                 "name": "unknown",
                 "type": "botnet_cc"
               },
               "tags": [
                 "AS55990",
                 "Botnet",
                 "byob",
                 "C2",
                 "censys"
               ],
               "type": "connection"
             },
             "matched": {
               "field": "source.ip, source.port"
             }
           }
         ]
       }
     },
     "event": {
       "original": "{\"version\":\"1.100000\",\"account_id\":\"123456789023\",\"region\":\"us-east-1\",\"vpc_id\":\"vpc-0000000\",\"query_timestamp\":\"2025-12-11T22:22:22Z\",\"query_name\":\"amazonlinux-2-repos-us-east-1.s3.dualstack.us-east-1.amazonaws.com.\",\"query_type\":\"AAAA\",\"query_class\":\"IN\",\"rcode\":\"NOERROR\",\"answers\":[{\"Rdata\":\"s3-r-w.dualstack.us-east-1.amazonaws.com.\",\"Type\":\"CNAME\",\"Class\":\"IN\"},{\"Rdata\":\"2a02:cf40:add:4444:9191:a9a9:aaaa:cccc\",\"Type\":\"AAAA\",\"Class\":\"IN\"}],\"srcaddr\":\"203.0.113.10\",\"srcport\":\"8010\",\"transport\":\"UDP\",\"srcids\":{}}",
       "kind": "event",
       "action": "dns-query",
       "category": [
         "network"
       ],
       "start": "2025-12-11T22:22:22.000Z",
       "type": [
         "protocol"
       ],
       "outcome": "success"
     },
     "@timestamp": "2026-04-14T19:29:51.105Z",
     "cloud": {
       "provider": "aws",
       "account": {
         "id": "123456789023"
       },
       "region": "us-east-1"
     },
     "dns": {
       "question": {
         "name": "amazonlinux-2-repos-us-east-1.s3.dualstack.us-east-1.amazonaws.com.",
         "class": "IN",
         "type": "AAAA"
       },
       "response_code": "NOERROR",
       "answers": [
         {
           "data": "s3-r-w.dualstack.us-east-1.amazonaws.com.",
           "type": "CNAME",
           "class": "IN"
         },
         {
           "data": "2a02:cf40:add:4444:9191:a9a9:aaaa:cccc",
           "type": "AAAA",
           "class": "IN"
         }
       ]
     },
     "network": {
       "transport": "udp",
       "protocol": "dns",
       "type": "IPv4"
     },
     "source": {
       "address": "203.0.113.10",
       "ip": "203.0.113.10",
       "port": 8010,
       "as": {
         "number": 55990,
         "organization": {
           "name": "Huawei Cloud Service data center"
         }
       },
       "geo": {
         "city_name": "Shanghai",
         "continent_code": "AS",
         "continent_name": "Asia",
         "country_iso_code": "CN",
         "country_name": "China",
         "location": {
           "lat": 31.2222,
           "lon": 121.4581
         },
         "timezone": "Asia/Shanghai",
         "region_iso_code": "SH",
         "region_name": "Shanghai"
       }
     },
     "related": {
       "ip": [
         "203.0.113.10"
       ],
       "hosts": [
         "amazonlinux-2-repos-us-east-1.s3.dualstack.us-east-1.amazonaws.com."
       ]
     }
   }

.. _wazuh_common_schema:

Wazuh Common Schema (WCS)
-------------------------

The Wazuh Common Schema (WCS) is the set of field names and types that every Wazuh event uses, whatever its source. Because every source maps to the same fields, one query or dashboard covers events from all your sources. For the categories and their keys, see :doc:`Wazuh Common Schema </user-manual/wazuh-indexer/wazuh-common-schema>` in the Wazuh indexer manual.

For example, a network event log structured according to the schema looks like this:

.. code-block:: json

   {
     "event": {
       "category": "network",
       "type": "connection",
       "action": "network_connection"
     },
     "source": {
       "ip": "192.168.1.10",
       "port": 443
     },
     "destination": {
       "ip": "10.0.0.5",
       "port": 8080
     },
     "user": {
       "name": "admin"
     }
   }

.. _content_management:

Content management
------------------

Content management keeps the processing content of the Wazuh normalization engine in step with the Wazuh indexer. Decoders and filters are assets, the smallest units of a security policy. The content includes:

-  **Policy configuration**: The list of integrations (ordered by evaluation priority) and policy-level settings.
-  **Integrations**: Logical groups of decoders (and optionally key-value databases, or KVDBs) for each log source.
-  **Decoders**: Normalization and field-extraction assets.
-  :doc:`Filters </user-manual/data-analysis/filters>`: Pre-filter and post-filter assets.
-  :doc:`KVDBs </user-manual/data-analysis/key-value-databases>`: Key-value databases used by decoders and filters during event processing.

The normalization engine pulls all content and policy configurations from the Wazuh indexer and stores them locally for runtime execution. The Wazuh indexer is the single source of truth for all content management. You create custom decoders and integrations, enable or disable them, and modify policy-related settings through the Wazuh indexer, not directly on the Wazuh normalization engine. For the steps, see :doc:`Data analysis </user-manual/data-analysis/index>`.

.. _synchronization_process:

Synchronization process
^^^^^^^^^^^^^^^^^^^^^^^

The Wazuh normalization engine periodically pulls the content of the standard and custom spaces from the Wazuh indexer. When the content of a space changes, the engine applies the changes and rebuilds the affected policies.

The engine synchronizes content independently for the ``standard`` and ``custom`` :ref:`spaces <space>`, following the same two-step process for each:

#. **Hash comparison**: It retrieves the content hash stored in the Wazuh indexer for the space and compares it against the locally stored hash. This check allows the engine to determine quickly whether the space content has changed at all.

#. **Content fetch**: If the hashes differ, the normalization engine downloads the full content for that space from the Wazuh indexer and applies it to the local store of the Wazuh normalization engine. The engine then rebuilds the affected operational graphs.

   .. note::

      IOC and Geo/ASN databases are not part of this synchronization. They are shared across all spaces and are managed by a dedicated synchronization system, independent of the per-space content sync described above.

.. _space:

Space
^^^^^

A :doc:`space </user-manual/data-analysis/space>` is a content organization concept that originates in the Wazuh indexer. The Wazuh indexer has four spaces: ``draft``, ``test``, ``custom``, and ``standard``. You edit and test content in the draft and test spaces before you promote it to the custom space. The Wazuh manager synchronizes only the standard and custom spaces.

The Wazuh normalization engine manages the following spaces:

-  **Standard**: Contains the default integrations curated and maintained by `Wazuh Cyber Threat Intelligence (CTI) <https://cti.wazuh.com/>`__. The Wazuh indexer is responsible for downloading and hosting this content from the CTI feed.
-  **Custom**: An independent space for user-defined or user-modified content. Users manage this space through the Wazuh indexer, and the Wazuh normalization engine pulls the changes.

When Wazuh starts, the normalization engine triggers an initial synchronization to pull both spaces from the Wazuh indexer. After this initial load, subsequent synchronization cycles run periodically to keep the local state up to date.

.. _event_queue:

Event queue
-----------

The Wazuh normalization engine holds incoming events in an input queue until it can process them. When events arrive faster than the engine processes them, the queue fills up and the engine drops new events.

To tune the queue, add the following :ref:`internal options <internal_options_manager_analysisd>` to the ``/etc/wazuh-manager/wazuh-manager-internal-options.conf`` file, one line each:

.. code-block:: ini

   analysisd.<OPTION>=<VALUE>

Run ``/var/wazuh-manager/bin/wazuh-manager-control check``, then restart the Wazuh manager with ``systemctl restart wazuh-manager``.

The following table lists the options, their default values, and their allowed values.

+-------------------------------------+------------------+-----------------------------------+--------------------------------------------------------------+
| **Option**                          | **Default**      | **Allowed values**                | **Description**                                              |
+=====================================+==================+===================================+==============================================================+
| ``analysisd.event_queue_size``      | 131072           | 8192 to 2147483647                | Maximum number of events waiting in the input queue. When    |
|                                     |                  |                                   | the queue is full, the engine drops new events. A value      |
|                                     |                  |                                   | outside the allowed range stops the engine at start.         |
+-------------------------------------+------------------+-----------------------------------+--------------------------------------------------------------+
| ``analysisd.event_queue_eps``       | 0                | 0 or a positive integer           | Maximum number of events per second that the engine takes    |
|                                     |                  |                                   | from the input queue. 0 means unlimited. Above this rate,    |
|                                     |                  |                                   | the queue fills up and the engine drops new events.          |
+-------------------------------------+------------------+-----------------------------------+--------------------------------------------------------------+
| ``analysisd.event_queue_max_bytes`` | 33554432 (32 MB) | 0 or a positive integer, in bytes | Maximum total size of the events waiting in the input queue. |
|                                     |                  |                                   | 0 means unlimited. When the limit is reached, the engine     |
|                                     |                  |                                   | drops new events.                                            |
+-------------------------------------+------------------+-----------------------------------+--------------------------------------------------------------+
