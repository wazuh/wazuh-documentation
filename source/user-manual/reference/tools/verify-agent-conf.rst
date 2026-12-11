.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
  :description: The verify-agent-conf tool validates the syntax of centralized agent.conf configuration files. Learn more about it in this section of the documentation.

.. _verify_agent_conf:

verify-agent-conf
==================

The ``verify-agent-conf`` tool validates the syntax of centralized ``agent.conf`` configuration files.

Use this tool to identify syntax errors before deploying centralized configuration to Wazuh agents. The tool exits with 0 when every file it checks is valid, and with 1 otherwise.

Options
-------

+-----------+--------------------------------------------------------------------------------------------+
| Option    | Description                                                                                |
+===========+============================================================================================+
| -d        | Runs the tool in debug mode.                                                               |
+-----------+--------------------------------------------------------------------------------------------+
| -f <file> | Specifies the full path to the agent.conf file to validate. When the tool runs with no     |
|           | options at all, it validates all agent.conf files in the ``/etc/wazuh-manager/shared``     |
|           | directory. With other options and no ``-f``, such as ``-d`` alone, it checks no file.      |
+-----------+--------------------------------------------------------------------------------------------+
| -h        | Displays the help message and exits.                                                       |
+-----------+--------------------------------------------------------------------------------------------+
| -V        | Displays the version and license information and exits.                                    |
+-----------+--------------------------------------------------------------------------------------------+

Example
-------

.. code-block:: console

   # /var/wazuh-manager/bin/verify-agent-conf

The command output looks similar to this:

.. code-block:: none
   :class: output

   verify-agent-conf: Verifying [/etc/wazuh-manager/shared/default/agent.conf]
   verify-agent-conf: OK
   verify-agent-conf: Verifying [/etc/wazuh-manager/shared/macOS/agent.conf]
   verify-agent-conf: OK
   verify-agent-conf: Verifying [/etc/wazuh-manager/shared/Windows/agent.conf]
   verify-agent-conf: OK
   verify-agent-conf: Verifying [/etc/wazuh-manager/shared/Linux/agent.conf]
   verify-agent-conf: OK
