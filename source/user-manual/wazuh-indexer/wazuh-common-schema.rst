.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how the Wazuh indexer stores the events and findings of each event category in its own data stream, and find the category keys and events data streams.

Event categories and data streams
=================================

Every Wazuh event belongs to one category. The Wazuh indexer stores the events of each category in the ``wazuh-events-v5-<CATEGORY>`` data stream, and detectors write the findings for those events to ``wazuh-findings-v5-<CATEGORY>``. To learn what the Wazuh Common Schema (WCS) is, which fields it defines, and what each category covers, see :doc:`Wazuh Common Schema (WCS) </user-manual/reference/wazuh-common-schema>` in the reference documentation.

Category keys
-------------

The Key column on the table below is the canonical identifier used everywhere: in data stream names, integrations, rules, decoders, and the Security Analytics module. Use it exactly as shown when creating or referencing any of these resources.

+-------------------+-----------------------+-----------------------------------------------------------------------------------------------+
| Name              | Key                   | Events data stream                                                                            |
+===================+=======================+===============================================================================================+
| Access Management | ``access-management`` | ``wazuh-events-v5-access-management``                                                         |
+-------------------+-----------------------+-----------------------------------------------------------------------------------------------+
| Applications      | ``applications``      | ``wazuh-events-v5-applications``                                                              |
+-------------------+-----------------------+-----------------------------------------------------------------------------------------------+
| Cloud Services    | ``cloud-services``    | ``wazuh-events-v5-cloud-services``                                                            |
+-------------------+-----------------------+-----------------------------------------------------------------------------------------------+
| Network Activity  | ``network-activity``  | ``wazuh-events-v5-network-activity``                                                          |
+-------------------+-----------------------+-----------------------------------------------------------------------------------------------+
| Security          | ``security``          | ``wazuh-events-v5-security``                                                                  |
+-------------------+-----------------------+-----------------------------------------------------------------------------------------------+
| System Activity   | ``system-activity``   | ``wazuh-events-v5-system-activity``                                                           |
+-------------------+-----------------------+-----------------------------------------------------------------------------------------------+
| Other             | ``other``             | ``wazuh-events-v5-other``                                                                     |
+-------------------+-----------------------+-----------------------------------------------------------------------------------------------+
| Unclassified      | ``unclassified``      | ``wazuh-events-v5-unclassified``, only when **Index unclassified events** is on for the space |
+-------------------+-----------------------+-----------------------------------------------------------------------------------------------+

.. note::

   ``unclassified`` is a catch-all for events that could not be assigned to any other category. It is managed automatically by the pipeline. Don't use it as the category of new integrations or rules, even though the API accepts it.
