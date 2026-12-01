.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: A finding is the security record the Wazuh detection engine produces when an event matches a rule. Learn how Wazuh generates findings in this section.

.. _data_analysis_findings:

Findings
========

A finding is the record that the Wazuh detection engine creates on the Wazuh indexer when a normalized event matches a detector rule. The Wazuh normalization engine indexes each normalized event in the ``wazuh-events-v5-<category>`` data stream. On each scheduled run, a detector evaluates the indexed events and writes a finding for every match to the ``wazuh-findings-v5-<category>`` data stream. Each active policy processes its own copy of the raw event. An event that both the standard and the custom policy decode is indexed twice, and each copy can produce a finding. The ``wazuh.space.name`` field of each copy shows the space that indexed it, standard or custom.

Findings preserve the original source log in ``event.original`` while adding structured fields such as ``event.category``, ``event.type``, ``event.action``, and integration-specific schema fields. When enrichment is enabled, findings can also include geo/ASN context and threat intelligence matches, for example, under ``source.geo``, ``source.as``, and ``wazuh.threat``.

To see findings on the Wazuh dashboard, go to **Threat intelligence > Threat Hunting > Findings**.

Conceptually, the flow is:

**raw log > decoder (Wazuh manager) > normalized event > events data stream > detector rule match (Wazuh indexer) > finding**
