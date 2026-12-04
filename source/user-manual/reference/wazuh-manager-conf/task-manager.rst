.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
  :description: Learn about the task-manager configuration section of wazuh-manager.conf, which configures task tracking and remote agent upgrades.

.. _reference_wazuh_manager_conf_task_manager:

task-manager
============

.. topic:: XML section name

   .. code-block:: xml

      <task-manager>
      </task-manager>

The ``<task-manager>`` section configures the task manager module. It tracks the status of agent tasks, applies execution timeouts, removes expired task records, and serves remote Wazuh agent upgrades.

Agent tasks, such as a remote upgrade, an active response, or a restart, wait in the task manager until the Wazuh agent asks for them. Wazuh 4.x agents receive remote upgrade tasks only. The task manager also tracks the jobs that the Wazuh manager runs itself, such as log rotation.


Options
-------

- `task_ttl`_
- `cleanup_interval`_
- `max_payload_bytes`_
- `max_tasks_per_poll`_
- `upgrade_enabled`_
- `wpk_repository`_

.. _reference_wazuh_manager_conf_task_manager_task_ttl:

task_ttl
^^^^^^^^^

Time-to-live for a pending agent task, measured from its creation. Pending agent tasks older than this are moved to the expired state. Manager tasks are never expired by age.

This option also sets how long a remote upgrade task allows its Wazuh agent to download the WPK file from a Wazuh manager node:

-  On the node that delivered the task to the Wazuh agent, for ``task_ttl`` seconds from the delivery.
-  On a node that didn't deliver the task, for twice ``task_ttl`` plus `cleanup_interval`_ seconds from the task's creation, 7500 seconds with the default values. This way the other nodes of a Wazuh manager cluster don't close the download before the node that delivered the task.

See :doc:`Upgrade agents </user-manual/agent/agent-management/upgrade-agents-remotely>`.

+--------------------+----------------------------------------------------------------+
| **Default value**  | 3600 (1 hour)                                                  |
+--------------------+----------------------------------------------------------------+
| **Allowed values** | Integer from 0 to 2147483647 (seconds); 0 means "use default"  |
+--------------------+----------------------------------------------------------------+

cleanup_interval
^^^^^^^^^^^^^^^^^

Interval between cleanup runs - marks expired tasks and deletes rows expired more than 24h ago.

+--------------------+----------------------------------------------------------------+
| **Default value**  | 300 (5 minutes)                                                |
+--------------------+----------------------------------------------------------------+
| **Allowed values** | Integer from 0 to 2147483647 (seconds); 0 means "use default"  |
+--------------------+----------------------------------------------------------------+

max_payload_bytes
^^^^^^^^^^^^^^^^^^

Maximum accepted size of a single task payload after JSON serialization.

+--------------------+----------------------------------------------------------------+
| **Default value**  | 1048576 (1 MiB)                                                |
+--------------------+----------------------------------------------------------------+
| **Allowed values** | Integer from 0 to 2147483647 (bytes); 0 means "use default"    |
+--------------------+----------------------------------------------------------------+

max_tasks_per_poll
^^^^^^^^^^^^^^^^^^^

Maximum number of tasks that a Wazuh agent receives in one request. The agent gets the remaining tasks in later requests.

+--------------------+----------------------------------------------------------------+
| **Default value**  | 100                                                            |
+--------------------+----------------------------------------------------------------+
| **Allowed values** | Integer from 0 to 2147483647; 0 means "use default"            |
+--------------------+----------------------------------------------------------------+

upgrade_enabled
^^^^^^^^^^^^^^^

Enables or disables remote Wazuh agent upgrades requested through the Wazuh manager API. These upgrades use Wazuh signed package (WPK) files. See :ref:`Upgrade agents remotely <upgrade_agents_remotely>`.

+--------------------+---------+
| **Default value**  | yes     |
+--------------------+---------+
| **Allowed values** | yes, no |
+--------------------+---------+

wpk_repository
^^^^^^^^^^^^^^

Repository from which WPK upgrade packages are downloaded, as ``host/path``. If the value starts with ``http://`` or ``https://``, it is used as given. Otherwise, ``https://`` is prepended. An upgrade request that names another repository, or that asks for HTTP when this value isn't an ``http://`` URL, is refused for each agent with error ``1829``. In a Wazuh manager cluster, set the same value on every node, because each node checks requests against its own value.

+--------------------+-----------------------------------------------------------------------------------+
| **Default value**  | None. When not set, the repository is chosen from the target Wazuh agent version. |
+--------------------+-----------------------------------------------------------------------------------+
| **Allowed values** | A non-empty ``host/path``, with or without an ``http://`` or ``https://`` scheme  |
+--------------------+-----------------------------------------------------------------------------------+

Sample configuration
---------------------

.. code-block:: xml

   <task-manager>
     <task_ttl>3600</task_ttl>
     <cleanup_interval>300</cleanup_interval>
     <max_payload_bytes>1048576</max_payload_bytes>
     <max_tasks_per_poll>100</max_tasks_per_poll>
     <upgrade_enabled>yes</upgrade_enabled>
   </task-manager>
