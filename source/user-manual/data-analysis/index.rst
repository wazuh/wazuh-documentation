.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Wazuh data analysis decodes logs, applies Sigma-based detection rules, and generates findings. Learn how the normalization and detection engines work in this section.

Data analysis
=============

Wazuh analyzes security data in two stages: normalization and detection. The Wazuh normalization engine decodes and structures incoming events on the Wazuh manager. The Wazuh detection engine evaluates the normalized events against rules within the Wazuh indexer and produces actionable findings. Findings, previously known as alerts in Wazuh 4.x, highlight security threats, suspicious behavior, and attack patterns.

Data analysis works in three steps:

#. **Log collection**: Wazuh gathers logs from monitored endpoints, containers, cloud environments, applications, and network devices through the Wazuh agent and additional ingestion channels. Sources include operating system logs, syslog-enabled devices, cloud provider logs, and custom logs. See the :doc:`log data collection documentation </user-manual/capabilities/log-data-collection/index>` for more information.

#. **Log normalization**: The Wazuh normalization engine on the Wazuh manager uses decoders to parse, normalize, and enrich raw events. The result is a JSON document that follows the `Wazuh Common Schema (WCS) <https://github.com/wazuh/wazuh-indexer-plugins/blob/main/wcs/stateless/events/main/docs/fields.csv>`__. The Wazuh manager then sends the normalized events to the Wazuh indexer.

#. **Rule matching and findings visualization**: On the indexer, the detection engine evaluates normalized events against :doc:`Sigma-compatible Wazuh detection rules </user-manual/data-analysis/rules>` at configured intervals and generates findings on each scheduled run. Each finding includes event and rule metadata for visualization and investigation in the Wazuh dashboard.

Wazuh includes standard integrations, with decoders and rules, for many log sources. Enable the integration of each product you collect logs from. Create your own integration when a log source or detection needs new decoders or rules. You can manage Wazuh data analysis :ref:`policies <data_analysis_key_concepts>` from Ruleset Management on the Wazuh dashboard, where you create and configure decoders, key-value databases (KVDBs), detectors, and detection rules. To access it, click the menu icon **☰** on the Wazuh dashboard and go to **Ruleset Management** > **Overview**.

.. thumbnail:: /images/manual/data-analysis/ruleset-management-overview.png
   :title: Ruleset Management overview
   :alt: Ruleset Management overview
   :align: center
   :width: 80%

.. topic:: Contents

   .. toctree::
      :maxdepth: 2

      key-concepts
      data-analysis-components
      detection-workflow
