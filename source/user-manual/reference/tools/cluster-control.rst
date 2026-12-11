.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
  :description: The cluster_control tool retrieves information about the Wazuh manager cluster. Learn more about it in this section of the documentation.

.. _cluster_control:

cluster_control
================

The ``cluster_control`` tool retrieves information about the Wazuh manager cluster.

Use this tool to list cluster nodes, list registered agents, display the cluster health, and filter results by node name or agent status. The ``-a``, ``-l``, ``-i`` and ``-u`` options are mutually exclusive: with more than one, the tool exits with code 2.

Options
-------

+------------------------------------------------------------+---------------------------------------------------------+
| Option                                                     | Description                                             |
+============================================================+=========================================================+
| -a, --list-agents                                          | Lists the registered agents in the cluster.             |
+------------------------------------------------------------+---------------------------------------------------------+
| -d, --debug                                                | Runs the tool in debug mode.                            |
+------------------------------------------------------------+---------------------------------------------------------+
| -fn [<node> ...], --filter-node [<node> ...]               | Filters the node list or the cluster health by one or   |
|                                                            | more node names. Valid only with ``-l`` or ``-i``, and  |
|                                                            | at least one node name is required.                     |
+------------------------------------------------------------+---------------------------------------------------------+
| -fs [<status> ...], --filter-agent-status [<status> ...]   | Filters the agent list by one or more agent statuses:   |
|                                                            | ``active``, ``disconnected``, ``never_connected``, or   |
|                                                            | ``pending``. Valid only with ``-a``.                    |
+------------------------------------------------------------+---------------------------------------------------------+
| -h, --help                                                 | Displays the help message and exits.                    |
+------------------------------------------------------------+---------------------------------------------------------+
| -i [more], --health [more]                                 | Displays the cluster health. Use ``-i more`` to include |
|                                                            | the detailed report.                                    |
+------------------------------------------------------------+---------------------------------------------------------+
| -l, --list-nodes                                           | Lists the nodes in the cluster.                         |
+------------------------------------------------------------+---------------------------------------------------------+
| -u, --usage                                                | Displays the command usage information.                 |
+------------------------------------------------------------+---------------------------------------------------------+

Examples
--------

Get all connected nodes:

.. code-block:: console

   # /var/wazuh-manager/bin/cluster_control -l

The command output looks similar to this:

.. code-block:: none
   :class: output

   NAME    TYPE    VERSION  ADDRESS
   node01  master  5.0.0    127.0.0.1

Get agents in cluster

Get all agents:

.. code-block:: console

   # /var/wazuh-manager/bin/cluster_control -a

The command output looks similar to this:

.. code-block:: none
   :class: output

   ID   NAME        IP             STATUS        VERSION
   003  CentOS      192.168.1.209  disconnected  v5.0.0
   005  MacOS       192.168.1.208  disconnected  v4.14.5
   007  agent1      192.168.1.185  disconnected  v5.0.0
   009  Windows     192.168.1.204  active        v5.0.0
   010  Ubuntu      192.168.1.252  disconnected  v5.0.0
   011  ubuntu2004  192.168.1.252  active        v4.14.7
