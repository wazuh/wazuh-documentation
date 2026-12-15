.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Wazuh CTI is an independent, centrally maintained platform that provides security content and cyber threat intelligence used across Wazuh capabilities.

.. _wazuh_cti:

Wazuh CTI
=========

Wazuh Cyber Threat Intelligence (CTI) is an independent, centrally maintained platform that provides security content and cyber threat intelligence through the Wazuh CTI API. It provides detection content, indicators of compromise (IoCs), and vulnerability intelligence that Wazuh synchronizes to support event enrichment, threat detection, and vulnerability detection. Wazuh deployments synchronize this content through the Wazuh CTI API. You can access the vulnerability intelligence data via the `Wazuh CTI website <https://cti.wazuh.com/vulnerabilities/cves>`__.

The Wazuh indexer consumes CTI content through the Wazuh Content Manager, a Wazuh indexer plugin, which retrieves and synchronizes updates from the Wazuh CTI service. After synchronization, the :doc:`Wazuh normalization engine </user-manual/manager/wazuh-normalization-engine>` on the Wazuh manager normalizes and enriches events. It uses the decoders, integrations, key-value databases (KVDBs), routing policies, filters, and IoCs. The Wazuh detection engine in the Wazuh indexer evaluates normalized events against the rules. The Vulnerability Scanner module uses vulnerability intelligence to find vulnerabilities on monitored endpoints for Wazuh :doc:`Vulnerability detection </user-manual/capabilities/vulnerability-detection/index>`.

Wazuh CTI provides the following categories of content:

-  Detection content: Security content used to process and analyze events.
-  Indicators of compromise: Threat intelligence used to enrich security events.
-  Vulnerability intelligence: Vulnerability data used to identify known vulnerabilities affecting monitored endpoints.

.. topic:: Contents

   .. toctree::
      :maxdepth: 2

      how-it-works
      managing-wazuh-cti
      troubleshooting
