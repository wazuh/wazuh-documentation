.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: This use case demonstrates how Wazuh detects when a user reads a shell history file on a monitored Linux endpoint, using a system call rule.

Detect shell history file reads
===============================

This use case demonstrates how Wazuh detects when a user reads a shell history file. Shell history can contain passwords, tokens, and connection strings typed on the command line, which makes it a common target for credential theft. Unlike the previous use cases, this one needs a system call rule, because the Linux Audit system records program execution only when an audit rule requests it.

Ubuntu endpoint
---------------

Perform the following actions on the endpoint to generate the event:

#. Add a system call rule that records every program execution to the ``/etc/audit/rules.d/wazuh.rules`` file:

   .. code-block:: console

      # echo "-a always,exit -F arch=b64 -S execve -k process_execution" >> /etc/audit/rules.d/wazuh.rules

   The rule writes an audit record each time a 64-bit program starts through the ``execve`` system call, and tags the record with the ``process_execution`` key.

#. Load the rule:

   .. code-block:: console

      # augenrules --load

#. Verify that the rule is loaded:

   .. code-block:: console

      # auditctl -l

   The output includes the following line:

   .. code-block:: none
      :class: output

      -a always,exit -F arch=b64 -S execve -F key=process_execution

#. Read the shell history file of the root user:

   .. code-block:: console

      # cat ~/.bash_history

   The command runs ``cat``, so the system call rule writes a ``SYSCALL`` audit event with an ``EXECVE`` record that holds the command arguments.

Navigate to **Threat intelligence > Threat Hunting > Findings** on the Wazuh dashboard. Filter by ``rule.name: process_execution and process.name: cat`` to view the finding:

.. thumbnail:: /images/manual/system-calls-monitoring/shell-history-file-read-finding.png
   :title: Shell history file read finding
   :alt: Shell history file read finding
   :align: center
   :width: 80%

An ``execve`` rule records every program that runs on the endpoint, which can produce a high volume of events. While the rule is loaded, other built-in detections can also raise findings for routine system activity. To remove the rule, delete its line from ``/etc/audit/rules.d/wazuh.rules`` and run ``augenrules --load``.
