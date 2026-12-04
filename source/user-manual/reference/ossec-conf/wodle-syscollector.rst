.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
  :description: Learn about the wodle name="syscollector" configuration section of ossec.conf, which configures system inventory data collection.

.. _reference_ossec_wodle_syscollector:

wodle name="syscollector"
============================

.. topic:: XML section name

   .. code-block:: xml

      <wodle name="syscollector">
      </wodle>

Configures :doc:`system inventory </user-manual/capabilities/system-inventory/index>` on the Wazuh agent: the hardware, operating system, network, software, and user data it collects, and how often.

Options
-------

- `disabled`_
- `interval`_
- `scan_on_start`_
- `max_eps`_
- `notify_first_scan`_
- `hardware`_
- `os`_
- `network`_
- `packages`_
- `ports`_
- `processes`_
- `hotfixes`_
- `users`_
- `groups`_
- `services`_
- `browser_extensions`_
- `synchronization`_

disabled
^^^^^^^^

Disable the Syscollector module. Setting this option to ``yes`` removes the agent's inventory data and its vulnerabilities from the Wazuh indexer. Setting a scan option, such as ``processes``, to ``no`` removes the data of that scan. When set in ``agent.conf``, this applies to every agent of the group. Enabling the scan again fills the data at the next scan.

+----------------------+-----------+
| **Default value**    | no        |
+----------------------+-----------+
| **Allowed values**   | yes, no   |
+----------------------+-----------+

interval
^^^^^^^^

Time between system scans.

+----------------------+----------------------------------------------------------------------------------------------+
| **Default value**    | 1h                                                                                           |
+----------------------+----------------------------------------------------------------------------------------------+
| **Allowed values**   | A positive number with a suffix character for the time unit. Use s for seconds, m for        |
|                      | minutes, h for hours, and d for days.                                                        |
+----------------------+----------------------------------------------------------------------------------------------+

scan_on_start
^^^^^^^^^^^^^^

Runs a system scan as soon as the Wazuh agent starts.

+----------------------+-----------+
| **Default value**    | yes       |
+----------------------+-----------+
| **Allowed values**   | yes, no   |
+----------------------+-----------+

max_eps
^^^^^^^

Maximum number of events per second the Syscollector module sends. A value of 0 applies the default, 50.

+--------------------+---------------------------+
| **Default value**  | 50                        |
+--------------------+---------------------------+
| **Allowed values** | Integer from 0 to 1000000 |
+--------------------+---------------------------+

notify_first_scan
^^^^^^^^^^^^^^^^^

Specifies whether the agent's first scan after installation generates a finding for every item it finds, such as every installed package, service, user, and group. On a typical server, this is several hundred findings per agent. Later scans generate findings for changes only.

+--------------------+---------+
| **Default value**  | no      |
+--------------------+---------+
| **Allowed values** | yes, no |
+--------------------+---------+

hardware
^^^^^^^^

Enables the hardware scan.

+----------------------+-----------+
| **Default value**    | yes       |
+----------------------+-----------+
| **Allowed values**   | yes, no   |
+----------------------+-----------+

os
^^

Enables the OS scan. Vulnerability detection needs ``os`` and ``packages``, and ``hotfixes`` on Windows. Setting any of them to ``no`` stops vulnerability detection for the agent and removes its vulnerabilities from the Wazuh indexer.

+----------------------+-----------+
| **Default value**    | yes       |
+----------------------+-----------+
| **Allowed values**   | yes, no   |
+----------------------+-----------+

network
^^^^^^^

Enables the network scan.

+----------------------+-----------+
| **Default value**    | yes       |
+----------------------+-----------+
| **Allowed values**   | yes, no   |
+----------------------+-----------+

packages
^^^^^^^^

Enables the scan of the packages. Vulnerability detection needs ``os`` and ``packages``, and ``hotfixes`` on Windows. Setting any of them to ``no`` stops vulnerability detection for the agent and removes its vulnerabilities from the Wazuh indexer.

+----------------------+-----------+
| **Default value**    | yes       |
+----------------------+-----------+
| **Allowed values**   | yes, no   |
+----------------------+-----------+

ports
^^^^^

Enables the ports scan.

+----------------------+-----------+
| **Default value**    | yes       |
+----------------------+-----------+
| **Allowed values**   | yes, no   |
+----------------------+-----------+

With ``all="no"``, the default, the scan reports listening ports only. The shipped configuration sets ``all="yes"`` to report every port in use.

+-----------+------------------+
| Options   | Allowed values   |
+===========+==================+
| all       | yes, no          |
+-----------+------------------+

processes
^^^^^^^^^^

Enables the scan of the processes.

+----------------------+-----------+
| **Default value**    | yes       |
+----------------------+-----------+
| **Allowed values**   | yes, no   |
+----------------------+-----------+

.. _reference_ossec_wodle_syscollector_hotfixes:

hotfixes
^^^^^^^^

Enables the hotfixes scan. It reports the Windows updates installed. Vulnerability detection on Windows needs this scan: setting it to ``no`` stops vulnerability detection for the agent and removes its vulnerabilities from the Wazuh indexer.

+----------------------+-----------+
| **Default value**    | yes       |
+----------------------+-----------+
| **Allowed values**   | yes, no   |
+----------------------+-----------+

.. note::
   This option is enabled by default but not included in the initial configuration.

users
^^^^^

Enables the user account information scan.

+----------------------+-----------+
| **Default value**    | yes       |
+----------------------+-----------+
| **Allowed values**   | yes, no   |
+----------------------+-----------+

groups
^^^^^^

Enables the user account groups scan.

+----------------------+-----------+
| **Default value**    | yes       |
+----------------------+-----------+
| **Allowed values**   | yes, no   |
+----------------------+-----------+

services
^^^^^^^^

Enables the services scan.

+----------------------+-----------+
| **Default value**    | yes       |
+----------------------+-----------+
| **Allowed values**   | yes, no   |
+----------------------+-----------+

browser_extensions
^^^^^^^^^^^^^^^^^^^^

Enables the browser extensions scan.

+----------------------+-----------+
| **Default value**    | yes       |
+----------------------+-----------+
| **Allowed values**   | yes, no   |
+----------------------+-----------+

synchronization
^^^^^^^^^^^^^^^^

The database synchronization settings are configured inside this tag.

.. code-block:: xml

   <wodle name="syscollector">
     <synchronization>
       <enabled>yes</enabled>
       <interval>5m</interval>
       <integrity_interval>24h</integrity_interval>
     </synchronization>
   </wodle>

``enabled``: Enables periodic inventory synchronization.

+--------------------+---------+
| **Default value**  | yes     |
+--------------------+---------+
| **Allowed values** | yes, no |
+--------------------+---------+

``interval``: Time between inventory synchronizations.

+--------------------+--------------------------------------------------------------------------+
| **Default value**  | 5m (300 seconds)                                                         |
+--------------------+--------------------------------------------------------------------------+
| **Allowed values** | Positive time value with optional suffix s, m, h or d. 0 is not allowed. |
+--------------------+--------------------------------------------------------------------------+

``integrity_interval``: Sets the time interval for periodic database integrity validation.

+--------------------+------------------------------------------------------------+
| **Default value**  | 24h                                                        |
+--------------------+------------------------------------------------------------+
| **Allowed values** | Non-negative time value with optional suffix s, m, h or d. |
+--------------------+------------------------------------------------------------+

.. deprecated:: 5.0.0

   ``<synchronization><max_eps>`` has no effect in Wazuh 5.0. It is still accepted so configurations from Wazuh 4.x agents don't fail. Use the top-level ``max_eps`` option instead.

Example of configuration
----------------------------

.. code-block:: xml

   <!-- System inventory -->
   <wodle name="syscollector">
     <disabled>no</disabled>
     <interval>1h</interval>
     <scan_on_start>yes</scan_on_start>
     <hardware>yes</hardware>
     <os>yes</os>
     <network>yes</network>
     <packages>yes</packages>
     <ports all="no">yes</ports>
     <processes>yes</processes>
     <users>yes</users>
     <groups>yes</groups>
     <services>yes</services>
     <browser_extensions>yes</browser_extensions>
     <!-- Database synchronization settings -->
     <synchronization>
       <enabled>yes</enabled>
       <interval>5m</interval>
       <integrity_interval>24h</integrity_interval>
     </synchronization>
   </wodle>
