.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Monitor the usage metrics of your Wazuh Cloud environment and learn what happens when a limit is reached.

Monitor usage
=============

The usage metrics show how close an environment is to its limits.

Viewing the usage metrics
-------------------------

#. In the sidebar, under **Wazuh Cloud**, select **Environments**.

#. Open the environment.

The metrics are below the **Settings** card. Select the refresh icon to reload a metric.

+--------------------------------+------------------------------------------------------------------------+
| **Metric**                     | **What it shows**                                                      |
+================================+========================================================================+
| **Agents**                     | The number of agents connected to the environment compared to the      |
|                                | **Active Agents** setting, as a percentage and as a count. It can pass |
|                                | 100% when more agents are connected than the setting allows.           |
+--------------------------------+------------------------------------------------------------------------+
| **Indexed capacity used**      | The size of the indexed data compared to the **Indexed Data Capacity** |
|                                | setting, as a percentage and in GB.                                    |
+--------------------------------+------------------------------------------------------------------------+
| **Archive capacity used**      | The size of the archive data, in GB.                                   |
+--------------------------------+------------------------------------------------------------------------+
| **Indexed capacity evolution** | A chart of the indexed data size, in GB, over the last 24 hours.       |
+--------------------------------+------------------------------------------------------------------------+
| **Events per second (EPS)**    | A chart of the events per second over the last 24 hours, compared to   |
|                                | the **EPS** setting. A **Limit exceeded** pill appears when the rate   |
|                                | went above the EPS setting during that period.                         |
+--------------------------------+------------------------------------------------------------------------+

When a limit is reached
-----------------------

Active agents
^^^^^^^^^^^^^

Agents over the limit can't send data to your environment, and each one writes the reason in its agent log. Raise **Active Agents** with **Edit settings**, or reduce the number of active agents. See :ref:`Upgrading a paid environment <cloud_settings_upgrading_a_paid_environment>`.

Indexed capacity
^^^^^^^^^^^^^^^^

Wazuh removes the oldest data, even within the retention period. Findings stay available as archive data. Other events aren't archived.

To keep data searchable for the whole retention period, raise **Indexed Data Capacity** or send fewer events.

Events per second
^^^^^^^^^^^^^^^^^

Events queue, and when the queue is full, Wazuh drops them. Dropped events don't generate findings. If the **Events per second (EPS)** chart often shows **Limit exceeded**, raise **EPS** or reduce the events your agents send.
