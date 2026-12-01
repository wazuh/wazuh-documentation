.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: The Wazuh Common Schema standardizes how the Wazuh indexer organizes and categorizes security event data. Find more information in this section of the documentation.

Wazuh Common Schema (WCS)
=========================

The Wazuh Common Schema (WCS) is the set of field names and types that every Wazuh event uses, whatever its source. Each event belongs to one category. The category key names its data stream, and you use the same key in integrations, decoders, and rules.

Categories
----------

The Key column on the table below is the canonical identifier used everywhere: in data stream names, integrations, rules, decoders, and the Security Analytics module. Use it exactly as shown when creating or referencing any of these resources.

+-------------------+-----------------------+--------------------------------------------------------------------+
| Name              | Key                   | Example log types                                                  |
+===================+=======================+====================================================================+
| Access Management | ``access-management`` | ``okta``, ``keycloak``, ``jumpcloud``                              |
+-------------------+-----------------------+--------------------------------------------------------------------+
| Applications      | ``applications``      | ``apache-http``, ``nginx``, ``google-workspace``                   |
+-------------------+-----------------------+--------------------------------------------------------------------+
| Cloud Services    | ``cloud-services``    | ``aws``, ``azure``, ``gcp``, ``github``                            |
+-------------------+-----------------------+--------------------------------------------------------------------+
| Network Activity  | ``network-activity``  | ``cisco-asa``, ``fortinet``, ``pfsense``, ``netflow``              |
+-------------------+-----------------------+--------------------------------------------------------------------+
| Security          | ``security``          | ``crowdstrike``, ``suricata``, ``m365-defender``, ``sentinel-one`` |
+-------------------+-----------------------+--------------------------------------------------------------------+
| System Activity   | ``system-activity``   | ``linux``, ``windows``, ``macos``, ``auditd``                      |
+-------------------+-----------------------+--------------------------------------------------------------------+
| Other             | ``other``             | ``mysql``, ``postgresql``, ``mongodb``                             |
+-------------------+-----------------------+--------------------------------------------------------------------+
| Unclassified      | ``unclassified``      | Events that couldn't be categorized                                |
+-------------------+-----------------------+--------------------------------------------------------------------+

.. note::

   ``unclassified`` is a catch-all for events that could not be assigned to any other category. It is managed automatically by the pipeline. Don't use it as the category of new integrations or rules, even though the API accepts it.
