.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn about the rootcheck configuration section of ossec.conf, which configures the anomaly detection checks of the Wazuh agent.

.. _reference_ossec_rootcheck:

rootcheck
=========

.. topic:: XML section name

   .. code-block:: xml

      <rootcheck>
      </rootcheck>

The ``<rootcheck>`` section configures the anomaly detection checks of the Wazuh agent: hidden files and processes, hidden ports, network interfaces in promiscuous mode, and unexpected files in ``/dev``.

Options
-------

- `base_directory`_
- `ignore`_
- `frequency`_
- `disabled`_
- `check_dev`_
- `check_if`_
- `check_pids`_
- `check_ports`_
- `check_sys`_
- `skip_nfs`_
- `scanall`_
- `readall`_

base_directory
^^^^^^^^^^^^^^^

The base directory that will be prefixed to the following options:

- Scan the ``/dev`` directory (``check_dev``)
- Scan the file system for anomalies such as hidden files (``check_sys``)

+-------------------------------+-----------------------+
| **Default value (UNIX)**      | /                     |
+-------------------------------+-----------------------+
| **Default value (Windows)**   | C:\\                  |
+-------------------------------+-----------------------+
| **Allowed values**            | Path to a directory   |
+-------------------------------+-----------------------+

ignore
^^^^^^

A file or directory to ignore during scans. Add one ``<ignore>`` element for each entry. Without the ``type`` attribute, the entry is a full path that must match exactly, ignoring case on Windows. With ``type="sregex"``, the entry is an sregex pattern.

+----------------------+-------------------------+
| **Allowed values**   | A full path, or an      |
|                      | sregex pattern with     |
|                      | ``type="sregex"``       |
+----------------------+-------------------------+
| **Valid for**        | check_sys, check_dev    |
+----------------------+-------------------------+

Attributes:

+------------------+------------------------------------------------------------+
| type             | Simple regex expression to ignore files and directories.   |
+------------------+------------------------------------------------------------+
| Allowed values   | sregex                                                     |
+------------------+------------------------------------------------------------+

An sregex is a simple pattern in the OS_Match syntax: plain text where ``^`` matches the start, ``$`` matches the end, ``|`` separates alternatives and ``!`` negates the expression.

frequency
^^^^^^^^^

Frequency that the rootcheck is going to be executed (in seconds).

+----------------------+-------------------------------+
| **Default value**    | 43200                         |
+----------------------+-------------------------------+
| **Allowed values**   | A positive number (seconds)   |
+----------------------+-------------------------------+

disabled
^^^^^^^^

Enables or disables the rootcheck module.

+----------------------+-----------+
| **Default value**    | no        |
+----------------------+-----------+
| **Allowed values**   | yes, no   |
+----------------------+-----------+

check_dev
^^^^^^^^^

Enable or disable the checking of ``/dev`` for suspicious files.

+----------------------+-----------+
| **Default value**    | yes       |
+----------------------+-----------+
| **Allowed values**   | yes, no   |
+----------------------+-----------+

check_if
^^^^^^^^

Enable or disable checking network interfaces for promiscuous mode.

+----------------------+-----------+
| **Default value**    | yes       |
+----------------------+-----------+
| **Allowed values**   | yes, no   |
+----------------------+-----------+

check_pids
^^^^^^^^^^

Enable or disable checking for hidden processes.

.. note::

   On Linux, the hidden process check only checks PIDs up to ``rootcheck.max_pid`` (``32768`` by default). See :ref:`Internal configuration <reference_internal_options>`.

+----------------------+-----------+
| **Default value**    | yes       |
+----------------------+-----------+
| **Allowed values**   | yes, no   |
+----------------------+-----------+

check_ports
^^^^^^^^^^^^

Enable or disable the checking of hidden network ports.

+----------------------+-----------+
| **Default value**    | yes       |
+----------------------+-----------+
| **Allowed values**   | yes, no   |
+----------------------+-----------+

check_sys
^^^^^^^^^

Enable or disable checking for anomalous file system objects.

+----------------------+-----------+
| **Default value**    | yes       |
+----------------------+-----------+
| **Allowed values**   | yes, no   |
+----------------------+-----------+

skip_nfs
^^^^^^^^

Skips network-mounted file systems, such as NFS, during scans. Set it to ``yes`` to skip them.

+----------------------+-----------+
| **Default value**    | no        |
+----------------------+-----------+
| **Allowed values**   | yes, no   |
+----------------------+-----------+

.. note::
   The default ``ossec.conf`` file of the Wazuh agent sets ``<skip_nfs>yes</skip_nfs>``. If you remove the option, the Wazuh agent scans network-mounted file systems.

scanall
^^^^^^^

Scans the whole file system during the system scan (``check_sys``), starting at ``base_directory``, instead of only a fixed list of system directories such as ``bin``, ``sbin``, ``etc``, ``usr/lib`` and ``var/log``. Scanning the whole file system can be slow.

+--------------------+---------+
| **Default value**  | no      |
+--------------------+---------+
| **Allowed values** | yes, no |
+--------------------+---------+

readall
^^^^^^^

Reads the content of every file during the system scan (``check_sys``) and compares the bytes read with the size the file system reports, to detect hidden data. When set to ``no``, only files in a fixed list of sensitive directories are read.

+--------------------+---------+
| **Default value**  | no      |
+--------------------+---------+
| **Allowed values** | yes, no |
+--------------------+---------+

Default Unix configuration
------------------------------

.. code-block:: xml

   <!-- Policy monitoring -->
   <rootcheck>
     <disabled>no</disabled>
     <check_dev>yes</check_dev>
     <check_sys>yes</check_sys>
     <check_pids>yes</check_pids>
     <check_ports>yes</check_ports>
     <check_if>yes</check_if>

     <!-- Frequency that rootcheck is executed - every 12 hours -->
     <frequency>43200</frequency>

     <skip_nfs>yes</skip_nfs>

     <ignore>/var/lib/containerd</ignore>
     <ignore>/var/lib/docker/overlay2</ignore>
   </rootcheck>
