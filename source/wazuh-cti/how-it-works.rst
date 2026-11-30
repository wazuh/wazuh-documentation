.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how Wazuh CTI delivers detection content, indicators of compromise, and vulnerability intelligence through the Wazuh Content Manager.

How it works
============

Wazuh CTI content powers event enrichment, threat detection, and vulnerability detection. The :ref:`Wazuh Content Manager <wazuh_cti_content_manager>` retrieves this content from the :ref:`Wazuh CTI service <wazuh_cti_service>` and stores it in the Wazuh indexer, where the Wazuh normalization engine, the Wazuh detection engine, and the Vulnerability Scanner module use it.

The following diagram shows how Wazuh CTI content flows through Wazuh.

.. thumbnail:: /images/wazuh-cti/wazuh-cti-content-flow.png
   :title: Wazuh CTI content flow
   :alt: Wazuh CTI content flow
   :align: center
   :width: 80%

.. _wazuh_cti_service:

Wazuh CTI service
-----------------

The Wazuh CTI service serves the content through the Wazuh CTI API over HTTPS on port 443. Deployments on the Open Feed connect without registration. Registered deployments receive the content of their plan.

Wazuh updates this content as new threat intelligence and security information become available. The Wazuh Content Manager retrieves it from the Wazuh CTI service and keeps the local content synchronized.

.. _wazuh_cti_content_manager:

Wazuh Content Manager
---------------------

The :doc:`Content Manager </user-manual/wazuh-indexer/modules/content-manager>` is a Wazuh indexer plugin responsible for retrieving, storing, and synchronizing CTI content used by Wazuh components. It connects to the Wazuh CTI API to retrieve CTI content and store it in the corresponding Wazuh indexer indices.

The Content Manager periodically checks the Wazuh CTI API for updates and synchronizes the supported :ref:`CTI content categories <wazuh_cti_content_categories>` with the Wazuh indexer. This ensures that Wazuh components automatically have access to up-to-date threat intelligence and security content.

.. _cti_content_synchronization:

CTI content synchronization
^^^^^^^^^^^^^^^^^^^^^^^^^^^

The Wazuh Content Manager synchronizes each CTI content category independently. The state of each category shows whether it's synchronized, synchronizing, or whether the last attempt failed. You can check it through the :ref:`Wazuh indexer API <wazuh_indexer_api>` or on the :ref:`Wazuh dashboard <wazuh_cti_trigger_sync_dashboard>`. The status can have the following values:

+-------------+---------------------------------------------------------+
| Status      | Description                                             |
+=============+=========================================================+
| ``ready``   | Synchronization is complete, and the content is         |
|             | available for use.                                      |
+-------------+---------------------------------------------------------+
| ``running`` | Synchronization is in progress.                         |
+-------------+---------------------------------------------------------+
| ``failed``  | The previous synchronization attempt was interrupted by |
|             | an error.                                               |
+-------------+---------------------------------------------------------+

The Content Manager sets the status to ``running`` when a synchronization cycle begins. After it applies the required content changes and completes the synchronization process, the status changes to ``ready``. If an unexpected error interrupts the process, the status changes to ``failed``. A failed scheduled synchronization does not prevent subsequent synchronization attempts. The Content Manager records the failure and attempts synchronization again during the next scheduled cycle.

Content synchronization has two forms. Initial synchronization loads a content snapshot for a new content category. Incremental synchronization then retrieves and applies only the changes made since the previous cycle.

Initial content synchronization
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When a :ref:`CTI content category <wazuh_cti_content_categories>` is initialized, for example during installation, the Content Manager loads a snapshot with all the content of that category. It first tries the snapshot from the Wazuh CTI service. If that snapshot fails to load, it uses the last snapshot that loaded successfully on the Wazuh indexer node, if there is one, and otherwise the snapshot packaged with the Wazuh indexer. If the Wazuh CTI service is unreachable, it loads the packaged snapshot directly. The packaged snapshot provides baseline security content and lets the content category initialize when the Wazuh CTI service is unavailable.

.. thumbnail:: /images/wazuh-cti/initial-content-synchronization.png
   :title: Initial content synchronization
   :alt: Initial content synchronization
   :align: center
   :width: 80%

After storing the snapshot content in the Wazuh indexer, the Content Manager records its synchronization offset. Later cycles use this offset to determine which updates to retrieve.

Incremental content synchronization
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

After the initial synchronization, the Content Manager keeps CTI content current with incremental updates. Each cycle retrieves only the changes made after the last recorded offset, not the full content set.

.. thumbnail:: /images/wazuh-cti/incremental-content-synchronization.png
   :title: Incremental content synchronization
   :alt: Incremental content synchronization
   :align: center
   :width: 80%

If the remote offset is ahead of the local offset, the Content Manager retrieves the missing changes. Depending on the content category, these changes can include the following operations:

-  Create new content
-  Update existing content
-  Delete content that is no longer available

The Content Manager applies the applicable operations to the corresponding content and updates the local synchronization offset after processing the changes. If the local and remote offsets are the same, the content category is already synchronized, and no content update is required.

Each CTI content category maintains its synchronization state independently. Therefore, the Content Manager can update one content category without requiring the other categories to be reinitialized or synchronized.

You can change the synchronization interval and startup behavior in the :ref:`Content Manager configuration <configuring_wazuh_cti>`. You can also trigger a synchronization manually without waiting for the next scheduled cycle.

CTI content storage
^^^^^^^^^^^^^^^^^^^

The Wazuh Content Manager stores CTI content, and the information it needs to manage synchronization, in the Wazuh indexer. It uses content indices and internal indices.

:ref:`CTI content indices <cti_content_indices>` store the security content that Wazuh components use. :ref:`Internal CTI indices <internal_cti_indices>` store the synchronization state, subscription information, and scheduled job metadata.

.. _cti_content_indices:

CTI content indices
~~~~~~~~~~~~~~~~~~~

The Content Manager stores synchronized detection content, indicators of compromise (IoCs), and vulnerability intelligence in dedicated Wazuh indexer indices.

The following table describes the CTI content indices:

+----------------------------------------+----------------------------------------------+
| Index                                  | Content                                      |
+========================================+==============================================+
| ``wazuh-threatintel-rules``            | Detection rules synchronized from Wazuh CTI  |
|                                        | and user-created rules.                      |
+----------------------------------------+----------------------------------------------+
| ``wazuh-threatintel-decoders``         | Decoders used to parse and normalize events. |
+----------------------------------------+----------------------------------------------+
| ``wazuh-threatintel-integrations``     | Integration definitions used to process      |
|                                        | events from supported data sources.          |
+----------------------------------------+----------------------------------------------+
| ``wazuh-threatintel-kvdbs``            | Key-value databases (KVDBs) containing       |
|                                        | reference data used during event processing  |
|                                        | and detection.                               |
+----------------------------------------+----------------------------------------------+
| ``wazuh-threatintel-policies``         | Routing policies that determine how events   |
|                                        | are routed to the appropriate integrations.  |
+----------------------------------------+----------------------------------------------+
| ``wazuh-threatintel-filters``          | Event filter rules that evaluate incoming    |
|                                        | events against defined conditions and decide |
|                                        | whether an event continues through           |
|                                        | normalization and detection.                 |
+----------------------------------------+----------------------------------------------+
| ``wazuh-threatintel-enrichments``      | Indicators of compromise and other threat    |
|                                        | intelligence used for event enrichment.      |
+----------------------------------------+----------------------------------------------+
| ``.wazuh-threatintel-vulnerabilities`` | Vulnerability intelligence used by the       |
|                                        | Vulnerability Scanner module.                |
+----------------------------------------+----------------------------------------------+

The ``.wazuh-threatintel-vulnerabilities`` index is a hidden index used by the Vulnerability Scanner module.

To view the CTI content indices on the Wazuh dashboard, navigate to **Indexer management** > **Index Management** > **Indexes** and search for ``wazuh-threatintel``. Each name in the table is an alias. The data lives in an index of the same name ending in ``-a`` or ``-b``, which is what the index list shows. Always query the alias, because the Content Manager loads new content into the other index while the current one stays in use.

.. thumbnail:: /images/wazuh-cti/cti-content-indices.png
   :title: CTI content indices
   :alt: CTI content indices
   :align: center
   :width: 80%

.. _internal_cti_indices:

Internal CTI indices
~~~~~~~~~~~~~~~~~~~~

The Content Manager uses internal indices to store the information it needs for CTI synchronization, subscription management, and scheduled tasks.

+---------------------------------+---------------------------------------------+
| Index                           | Purpose                                     |
+=================================+=============================================+
| ``.wazuh-cti-consumers``        | Stores the synchronization state of each    |
|                                 | content category, including its             |
|                                 | synchronization status and local and remote |
|                                 | offsets. The Content Manager uses it to     |
|                                 | decide whether a category needs initial or  |
|                                 | incremental synchronization.                |
+---------------------------------+---------------------------------------------+
| ``.wazuh-internal-state``       | Stores internal Content Manager state,      |
|                                 | including the registered Wazuh CTI access   |
|                                 | token that authenticates requests to Wazuh  |
|                                 | CTI.                                        |
+---------------------------------+---------------------------------------------+
| ``.wazuh-content-manager-jobs`` | Stores metadata for the Content Manager     |
|                                 | scheduled jobs, including content           |
|                                 | synchronization and the update check        |
|                                 | service, a daily request that reports the   |
|                                 | deployment ID and Wazuh version to Wazuh    |
|                                 | CTI.                                        |
+---------------------------------+---------------------------------------------+

.. note::

   Don't modify or delete the internal CTI indices. The Content Manager manages them, and manual changes can break synchronization.

.. _wazuh_cti_content_categories:

Wazuh CTI content categories
----------------------------

The Wazuh Content Manager groups Wazuh CTI content into three content categories, based on how Wazuh uses it.

+----------------------------+----------------------------------------------+
| Categories                 | Content                                      |
+============================+==============================================+
| Detection content          | Rules, decoders, integrations, key-value     |
|                            | databases (KVDBs), routing policies, and     |
|                            | filters used for event processing and threat |
|                            | detection.                                   |
+----------------------------+----------------------------------------------+
| Indicators of compromise   | Indicators of compromise, such as IP         |
|                            | addresses, file hashes, domains, and URLs,   |
|                            | used for threat intelligence enrichment.     |
+----------------------------+----------------------------------------------+
| Vulnerability intelligence | Vulnerability intelligence used by the Wazuh |
|                            | Vulnerability Scanner module to identify     |
|                            | known vulnerabilities affecting monitored    |
|                            | endpoints.                                   |
+----------------------------+----------------------------------------------+

To browse Wazuh CTI content on the Wazuh dashboard, navigate to **Threat intelligence** > **CTI Explorer**.

.. thumbnail:: /images/wazuh-cti/cti-explorer.png
   :title: Wazuh CTI Explorer
   :alt: Wazuh CTI Explorer
   :align: center
   :width: 80%

During synchronization, the Content Manager determines whether a content category needs initial content or an incremental update. It then retrieves the content and updates the data in the Wazuh indexer. For details, see the :ref:`CTI content synchronization <cti_content_synchronization>` section.

Detection content
^^^^^^^^^^^^^^^^^

Wazuh CTI provides the detection content that Wazuh uses to analyze security events. The Wazuh normalization engine on the Wazuh manager uses the decoders, integrations, KVDBs, routing policies, and filters to normalize events. The Wazuh detection engine in the Wazuh indexer evaluates normalized events against the rules and generates findings. This content provides the logic and supporting data required to normalize incoming events, detect security threats, and route events through the analysis pipeline.

The detection content includes the following:

-  :doc:`Rules </user-manual/data-analysis/rules>` define the conditions that normalized events must meet to generate findings.
-  :doc:`Decoders </user-manual/data-analysis/decoders>` parse incoming events and normalize the extracted information into fields that follow the Wazuh Common Schema (WCS).
-  :doc:`Integrations </user-manual/data-analysis/integration>` define how Wazuh processes events from supported data sources and associate the required decoders, rules, and other detection content with those events.
-  :doc:`Key-value databases </user-manual/data-analysis/key-value-databases>` (KVDBs) store structured reference data that rules and decoders can use during event processing and detection.
-  Routing policies determine how events are routed to the appropriate integrations for processing.
-  Filters evaluate incoming events against defined conditions and decide whether an event continues through normalization and detection.

To view the out-of-the-box decoders on the Wazuh dashboard, navigate to **Ruleset Management** > **Decoders**.

.. thumbnail:: /images/wazuh-cti/out-of-the-box-wazuh-decoders.png
   :title: Out-of-the-box Wazuh decoders
   :alt: Out-of-the-box Wazuh decoders
   :align: center
   :width: 80%

The :doc:`Standard space </user-manual/data-analysis/space>` in the Wazuh indexer contains the default detection content provided by Wazuh CTI.

Indicators of compromise
^^^^^^^^^^^^^^^^^^^^^^^^

Wazuh CTI provides indicators of compromise (IoCs) associated with known malicious or suspicious activity. These indicators include the following:

-  IP addresses
-  File hashes
-  Domains
-  URLs

The Content Manager synchronizes IoCs from Wazuh CTI and uses them for threat intelligence enrichment. During event processing, the Wazuh normalization engine compares values from security events with the synchronized IoCs. When it finds a match, it enriches the event with the matching threat intelligence, which adds context for threat detection and investigation.

For example, if an event contains an IP address associated with known malicious activity, Wazuh enriches the event with the matching threat intelligence. Wazuh then evaluates the event against the configured detection rules. If the event satisfies the rule conditions, Wazuh generates a finding.

Vulnerability intelligence
^^^^^^^^^^^^^^^^^^^^^^^^^^

Wazuh CTI provides vulnerability intelligence, including Common Vulnerabilities and Exposures (CVE) information and related metadata. The Wazuh Vulnerability Scanner module uses it to identify vulnerabilities that affect monitored endpoints.

Wazuh agents collect system and software information from monitored endpoints into the Wazuh system inventory. The Vulnerability Scanner module compares this inventory with Wazuh CTI vulnerability intelligence to find known vulnerabilities in installed operating systems and software packages.

When Wazuh finds a match, it updates the vulnerability state and shows the result on the Wazuh dashboard for analysis.

On the Wazuh dashboard, navigate to **Threat intelligence** > **Vulnerability Detection**, then click **Inventory** to view the vulnerability inventory.

.. thumbnail:: /images/wazuh-cti/vulnerability-detection-dashboard.png
   :title: Vulnerability Detection dashboard
   :alt: Vulnerability Detection dashboard
   :align: center
   :width: 80%

You can also browse vulnerability intelligence on the `Wazuh CTI website <https://cti.wazuh.com/vulnerabilities/cves>`__. It's public and needs no registration or Wazuh installation. You can filter vulnerabilities by CVE ID, affected application, CVSS score, severity, and publication date, with customizable sorting.

.. thumbnail:: /images/wazuh-cti/wazuh-cti-website.png
   :title: Vulnerability Explorer on the Wazuh CTI website
   :alt: Wazuh CTI
   :align: center
   :width: 80%

.. thumbnail:: /images/wazuh-cti/wazuh-cti-filters.png
   :title: CVE charts and top searches on the Wazuh CTI website
   :alt: Wazuh CTI filters
   :align: center
   :width: 80%

For more information about how Wazuh identifies and processes vulnerabilities, see the :doc:`Vulnerability Detection </user-manual/capabilities/vulnerability-detection/index>` documentation.
