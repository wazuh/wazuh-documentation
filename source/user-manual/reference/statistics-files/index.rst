.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: The statistics files are documents that show real-time information about the Wazuh agent. Learn more about it in this section of the documentation.

.. _reference_statistics_files:

Statistics files
================

The statistics files are documents that show real-time information about the Wazuh agent, such as the number of generated events, the connection status, and the log collection activity.

Agent statistical files:

-  :ref:`wazuh-agentd.state <wazuh_agentd_state_file>` - shows the number of events generated, last connection date, and agent status, along with other useful agent-related information.
-  :ref:`wazuh-logcollector.state <wazuh_logcollector_state_file>` - shows information about the logcollector daemon.

Manager statistics files, **removed in Wazuh 5.0**. Wazuh manager daemon statistics are now available through the Wazuh manager API:

-  :doc:`wazuh-remoted.state <wazuh-remoted-state>`
-  :ref:`wazuh-analysisd.state <wazuh_analysisd_state_file>`

.. toctree::
   :hidden:
   :maxdepth: 1

   wazuh-agentd-state
   wazuh-remoted-state
   wazuh-analysisd-state
   wazuh-logcollector-state
