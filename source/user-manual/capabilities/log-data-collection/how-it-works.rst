.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: The Wazuh agent collects logs, the Wazuh manager normalizes, decodes, and enriches them, and the Wazuh indexer stores them and runs detectors that generate findings. Learn how log data collection works in Wazuh.

How log data collection works
==============================

The Wazuh agent collects log data, the Wazuh manager normalizes, decodes, and enriches it, and the Wazuh indexer stores it. Detectors in the Wazuh indexer then match the events against rules and generate findings. Wazuh indexes every event that an integration decoder classifies, whether or not a rule matches it. You see events in **Explore** > **Discover** and findings in **Threat intelligence** > **Threat Hunting** > **Findings**. To also index events that no integration classifies, switch on :ref:`Index unclassified events <wazuh_indexer_indices_enabling_unclassified_events_storage>`. Wazuh then stores them in ``wazuh-events-v5-unclassified``.

The image below illustrates the flow of log data collection and analysis in Wazuh.

.. thumbnail:: /images/manual/log-data-collection/log-data-collection.png
   :title: Log data collection and analysis flow in Wazuh
   :alt: Diagram of the log data flow: the Wazuh agent collects logs, the Wazuh manager decodes and enriches them, the Wazuh indexer runs detectors and rules and stores the events, and the Wazuh dashboard shows the findings.
   :align: center
   :width: 100%

.. note::

   To collect syslog from network devices such as firewalls, switches, and routers, relay it through a Linux endpoint that runs a Wazuh agent. See the :ref:`configure rsyslog on a Linux endpoint section <configuring_rsyslog_relay>` for an example.
