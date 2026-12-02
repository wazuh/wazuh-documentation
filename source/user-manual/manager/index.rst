.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: The Wazuh manager is one of the central components of the Wazuh platform that processes data collected by Wazuh agents. Learn more in this section of the documentation.

Wazuh manager
=============

The Wazuh manager processes data collected by :doc:`Wazuh agents </getting-started/components/wazuh-agent>`. It decodes and normalizes event data into documents that follow the :ref:`Wazuh Common Schema (WCS) <wazuh_common_schema>`. It then enriches these documents with threat intelligence, including indicators of compromise (IOCs), and contextual information, such as geolocation data. The Wazuh manager forwards the enriched documents to the :doc:`Wazuh indexer </getting-started/components/wazuh-indexer>` and other configured destinations for security monitoring and analysis. It also manages agent enrollment and configuration distribution, and analyzes agent software inventories to detect vulnerabilities.

The Wazuh indexer then evaluates the events against Sigma rules and stores the resulting findings. Findings map to MITRE ATT&CK and to compliance standards such as PCI DSS, GDPR, HIPAA, and NIST 800-53. You search events and findings in the Wazuh dashboard.

To install the Wazuh manager, see the :doc:`Wazuh manager installation guide </installation-guide/wazuh-manager/index>`.

.. note::

   By default, the Wazuh manager does not monitor its own endpoint. To monitor the Wazuh manager endpoint itself, :doc:`install and enroll a Wazuh 5.x agent </installation-guide/wazuh-agent/index>` on it.

.. warning::

   Wazuh 4.x agent packages conflict with the ``wazuh-manager`` package. Use a Wazuh 5.x agent when monitoring a Wazuh 5.x manager endpoint. Installing a Wazuh 4.x agent on this endpoint fails or removes the Wazuh manager.

This manual shows how the Wazuh manager processes events, how to configure its services, and where to find its logs.

.. topic:: Contents

   .. toctree::
      :maxdepth: 2

      Architecture <wazuh-manager-architecture>
      Normalization engine <wazuh-normalization-engine>
      Indexer connector <wazuh-indexer-connector>
      Credentials and PKI <credentials>
      Services <wazuh-manager-services>
      Service sandbox <service-sandbox>
      logging
      /user-manual/wazuh-server-cluster/index
      /user-manual/api/index
      reference
