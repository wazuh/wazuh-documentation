.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to configure the Syscollector module on the Wazuh agent and the Wazuh manager to collect and store system inventory data.

Configuring system inventory (Syscollector)
===========================================

The Wazuh agent sends inventory changes to the Wazuh manager every 5 minutes. The Wazuh manager stores the inventory in the Wazuh indexer, one index per data type, such as ``wazuh-states-inventory-packages``.

.. contents::
   :local:
   :depth: 1
   :backlinks: none

Wazuh agent configuration
-------------------------

The Syscollector module is enabled by default on all endpoints where the Wazuh agent is installed. You can find the Syscollector configuration in the Wazuh agent configuration file at:

- ``/var/ossec/etc/ossec.conf`` for Linux endpoints.
- ``C:\Program Files (x86)\ossec-agent\ossec.conf`` for Windows endpoints.
- ``/Library/Ossec/etc/ossec.conf`` for macOS endpoints.

To change the Syscollector module on every endpoint of an agent group, edit the centralized configuration file of the group. For example, the ``default`` group uses the ``agent.conf`` centralized configuration file at ``/etc/wazuh-manager/shared/default/agent.conf`` on the Wazuh manager. Settings applied with the centralized configuration take precedence over the local Wazuh agent configuration.

The following block shows the default Syscollector configuration on a Wazuh agent:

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
        <ports all="yes">yes</ports>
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

Where:

- ``<disabled>`` specifies whether the Wazuh Syscollector module is enabled or not. The default value is ``no``, which means the module is enabled. Setting it to ``yes`` removes the inventory data and vulnerabilities of the agent from the Wazuh indexer.

.. _interval_syscollector:

- ``<interval>`` specifies the time between system scans. The default value is ``1h`` (one hour). The allowed value is a positive number with a suffix character indicating a time unit, such as ``s`` (seconds), ``m`` (minutes), ``h`` (hours), and ``d`` (days).
- ``<scan_on_start>`` specifies whether the module runs a scan immediately when the Wazuh agent service starts. The default value is ``yes``.
- ``<hardware>`` enables or disables the hardware information collection. The default value is ``yes``. The allowed values are ``yes`` and ``no``.
- ``<os>`` enables or disables the operating system scan. The default value is ``yes``. The allowed values are ``yes`` and ``no``.
- ``<network>`` enables or disables the network scan. The default value is ``yes``. The allowed values are ``yes`` and ``no``.
- ``<packages>`` enables or disables the scanning of packages, with a default value of ``yes``. The allowed values are ``yes`` and ``no``.
- ``<ports all="yes">`` enables or disables the port scan. The default value is ``yes``. The ``all`` attribute determines the scope of the scan: ``yes`` scans all ports, and ``no`` restricts the scan to listening ports only. The ``ossec.conf`` file installed with the Wazuh agent sets ``all="yes"``. If you leave the attribute out, the Wazuh agent scans listening ports only.
- ``<processes>`` enables or disables the scanning for running processes on a monitored endpoint. The default value is ``yes``. The allowed values are ``yes`` and ``no``.
- ``<users>`` enables or disables the scanning for user accounts on a monitored endpoint. The default value is ``yes``. The allowed values are ``yes`` and ``no``.
- ``<groups>`` enables or disables the scanning for user account groups on a monitored endpoint. The default value is ``yes``. The allowed values are ``yes`` and ``no``.
- ``<services>`` enables or disables the scanning for services. The default value is ``yes``. The allowed values are ``yes`` and ``no``.
- ``<browser_extensions>`` enables or disables the scanning for browser extensions. The default value is ``yes``. The allowed values are ``yes`` and ``no``.
- ``<synchronization>`` contains the settings that control how the Wazuh agent synchronizes inventory data with the Wazuh manager.
- ``<enabled>`` specifies whether synchronization is active. The default value is ``yes``.
- ``<interval>`` specifies the time between synchronization operations. The default value is ``5m`` (five minutes).
- ``<integrity_interval>`` specifies the time between full integrity checks of the synchronized inventory data. The default value is ``24h`` (24 hours).

Setting a scan option to ``no`` removes the data of that scan from the Wazuh indexer. Setting it back to ``yes`` fills the data again at the next scan.

On Windows endpoints, the ``<hotfixes>`` option enables or disables the collection of installed updates. The default value is ``yes``. To change it, add ``<hotfixes>`` inside the ``<wodle name="syscollector">`` block on the Windows endpoint.

.. note::

   Restart the Wazuh agent after you change the configuration file to apply the changes. If you use centralized configuration, no manual restart is required because the Wazuh agent restarts automatically after receiving the update. After the restart, the first scan is complete when ``/var/ossec/logs/ossec.log`` on a Linux endpoint shows a ``wazuh-modulesd:syscollector`` line ending in ``Evaluation finished``.

Wazuh manager configuration
---------------------------

The Wazuh manager forwards the inventory data to the Wazuh indexer through the Wazuh indexer connector. The default configuration works for an all-in-one deployment, so you don't need to change anything on the Wazuh manager. For distributed deployments, see :doc:`/user-manual/manager/wazuh-indexer-connector`.
