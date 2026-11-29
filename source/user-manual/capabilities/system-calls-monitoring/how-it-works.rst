.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: This guide will teach you about monitoring system calls with Wazuh: control rules, file system rules, and system call rules. 
   
How it works
============

.. note::
   For the full audit rule syntax, see the `auditctl manual page <https://man7.org/linux/man-pages/man8/auditctl.8.html>`__.

The Linux Audit system records system calls, file access, and network events on the endpoint.

The Linux kernel generates an audit record for each audited event, with the time, the user, the event type, and its parameters. The audit daemon writes these records to ``/var/log/audit/audit.log``, which the Wazuh agent reads. Wazuh stores each record in ``wazuh-events-v5-system-activity`` and each finding in ``wazuh-findings-v5-system-activity``.

You can configure the Linux Audit system to monitor specific events based on user-defined rules and policies. The following are the three types of audit rule specifications:

-  **File system rules**: These rules track access to files and directories.

-  **Control rules**: Configure the Linux Audit system itself, such as its buffer size.

-  **System call rules**: Log the system calls that a program or user makes.

The ``auditctl`` utility loads audit rules into the running system. These rules last until the audit daemon restarts or the endpoint reboots. To keep audit rules after a restart, add them to a file with the ``.rules`` extension in the ``/etc/audit/rules.d/`` directory, for example ``/etc/audit/rules.d/wazuh.rules``. Then run ``augenrules --load`` to merge these files into ``/etc/audit/audit.rules`` and load them. The audit daemon runs ``augenrules`` each time it starts, so keep your rules in ``/etc/audit/rules.d/``.

.. note::
   You need root user privileges to run all the commands described below.

File system rules
-----------------

File system rules record reads, writes, and attribute changes on a file or directory, including failed attempts.

To define a file system rule, use the following syntax:

   .. code-block:: console

      # auditctl -w <PATH> -p <PERMISSIONS> -k <KEY_NAME>

Where:

+----------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``-w <PATH>``        | ``<PATH>``: specifies what file or directory to audit.                                                                                                          |
+----------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``-p <PERMISSIONS>`` | ``<PERMISSIONS>`` are the permissions used for auditing, including the following:                                                                               |
+                      +---------------------------------------------------+-----------+-------------------------------------------------------------------------------------------------+
|                      | Values                                            | r         | read access to a file or a directory.                                                           |
+                      +                                                   +-----------+-------------------------------------------------------------------------------------------------+
|                      |                                                   | w         | write access to a file or a directory.                                                          |
+                      +                                                   +-----------+-------------------------------------------------------------------------------------------------+
|                      |                                                   | x         | execute access to a file or a directory.                                                        |
+                      +                                                   +-----------+-------------------------------------------------------------------------------------------------+
|                      |                                                   | a         | change in the file or directory's attribute.                                                    |
+----------------------+---------------------------------------------------+-----------+-------------------------------------------------------------------------------------------------+
| ``-k <KEY_NAME>``    | ``<KEY_NAME>`` assigns a unique identifier to the rule. It tags the audit events that match the rule to make searching for and analyzing related events easier. |
|                      |                                                                                                                                                                 |
|                      | Wazuh stores the key in the ``rule.name`` field of each matching event.                                                                                         |
+----------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------+

For example, the following command defines a rule that logs all write access and every attribute change of the ``/etc/passwd`` file:

.. code-block:: console

   # auditctl -w /etc/passwd -p wa -k passwd_changes

Control rules
-------------

These rules enforce security policies on the system, including implementing access controls and limiting the actions that specific users or processes can perform. For example, a policy that prevents processes from executing certain commands or accessing specific system resources. 

The table illustrates some examples of how to modify the behavior of the audit system.

+-----------------+---------------------------------------------------------------------------------------------------------------------------------+
| ``auditctl -b`` | Set the maximum number of outstanding audit buffers the kernel will queue (the backlog limit).                                  |
+-----------------+---------------------------------------------------------------------------------------------------------------------------------+
| ``auditctl -f`` | Define the action to be executed upon detecting a critical error.                                                               |
+-----------------+---------------------------------------------------------------------------------------------------------------------------------+
| ``auditctl -e`` | Enable/disable the audit feature or set its configuration as read-only.                                                         |
+-----------------+---------------------------------------------------------------------------------------------------------------------------------+
| ``auditctl -s`` | Display the status of the Linux Audit System, including the enabled audit rules, failure modes, and other relevant information. |
+-----------------+---------------------------------------------------------------------------------------------------------------------------------+
| ``auditctl -l`` | List all the audit rules that are currently loaded into the system.                                                             |
+-----------------+---------------------------------------------------------------------------------------------------------------------------------+
| ``auditctl -D`` | Delete all currently loaded audit rules.                                                                                        |
+-----------------+---------------------------------------------------------------------------------------------------------------------------------+

System call rules
-----------------

System call rules record the system calls that a user or process makes. You can name each system call or give its number.

To define a system call rule, use the following syntax:

.. code-block:: console

   # auditctl -a <ACTION>,<FILTER> -S <SYSTEM_CALL> -F FIELD=VALUE -k <KEY_NAME>

Where:

+---------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``-a <ACTION>,<FILTER>``  | Tells the kernel's rule matching engine to append a rule at the end of the rule list.                                                                           |
|                           |                                                                                                                                                                 |
|                           | You must specify which rule list to append it to and what action to take when it triggers.                                                                      |
+                           +--------------+---------+----------------------------------------------------------------------------------------------------------------------------------------+
|                           | ``<ACTION>`` | always  | Sets the rule to always generate an audit event when the specified action occurs, regardless of whether it succeeded or failed.        |
+                           +              +---------+----------------------------------------------------------------------------------------------------------------------------------------+
|                           |              | never   | Sets the rule to never generate an audit event for the specified action, even if the event is normally audited.                        |
+                           +--------------+---------+----------------------------------------------------------------------------------------------------------------------------------------+
|                           | The ``<FILTER>`` value specifies which kernel rule-matching filter is applied to the event.                                                                     |
+                           +--------------+---------+----------------------------------------------------------------------------------------------------------------------------------------+
|                           | ``<FILTER>`` | task    | Only audit events for fork or clone syscalls.                                                                                          |
|                           |              |         |                                                                                                                                        |
|                           |              |         | This is rarely used in practice.                                                                                                       |
+                           +              +---------+----------------------------------------------------------------------------------------------------------------------------------------+
|                           |              | exit    | All syscall and file system audit requests are evaluated.                                                                              |
+                           +              +---------+----------------------------------------------------------------------------------------------------------------------------------------+
|                           |              | user    | This is used to remove some events that originate in user space.                                                                       |
|                           |              |         |                                                                                                                                        |
|                           |              |         | By default, any event originating in user space is allowed.                                                                            |
+                           +              +---------+----------------------------------------------------------------------------------------------------------------------------------------+
|                           |              | exclude | This is used to exclude certain events from being logged.                                                                              |
|                           |              |         |                                                                                                                                        |
|                           |              |         | *msgtype* is used to tell the kernel which message to filter out.                                                                      |
|                           |              |         |                                                                                                                                        |
|                           |              |         | For more granular control over which events to audit, use the user and exit filters instead.                                           |
|                           |              |         |                                                                                                                                        |
+---------------------------+--------------+---------+----------------------------------------------------------------------------------------------------------------------------------------+
| ``-S <SYSTEM_CALL>``      | This specifies which *system_call* to audit. Multiple system calls can be specified in a single rule.                                                           |
|                           |                                                                                                                                                                 |
|                           | A list of all system calls can be found with the command ``ausyscall --dump``.                                                                                  |
+---------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``-F <FIELD=VALUE>``      | Use ``FIELD=VALUE`` to specify additional criteria to narrow down which events to audit, based on: architecture, group ID, process ID, and more.                |
|                           |                                                                                                                                                                 |
|                           | Multiple ``-F`` options can be used in a single rule.                                                                                                           |
+---------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| ``-k <KEY_NAME>``         | ``<KEY_NAME>`` assigns a unique identifier to the rule. It tags the audit events that match the rule to make searching for and analyzing related events easier. |
|                           |                                                                                                                                                                 |
|                           | Wazuh stores the key in the ``rule.name`` field of each matching event.                                                                                         |
+---------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------+

For example, the following command logs every file deletion or rename by a user whose login ID is 1000 or larger:

.. code-block:: console

   # auditctl -a always,exit -F arch=b64 -S unlink -S unlinkat -S rename -S renameat -F "auid>=1000" -F auid!=4294967295 -k delete

The command is for 64-bit systems. On a 32-bit system, use ``-F arch=b32`` instead.

.. Note::
   ``-F auid!=4294967295`` option is used to exclude users whose login UID is not set.
