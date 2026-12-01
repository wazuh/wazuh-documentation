.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: This use case demonstrates how Wazuh detects when a network interface enters promiscuous mode on a monitored Linux endpoint.

Detect a network interface entering promiscuous mode
======================================================

This use case demonstrates how Wazuh detects when a network interface enters promiscuous mode. An interface in promiscuous mode captures all the traffic it receives. Unexpected promiscuous mode can mean packet sniffing.

Ubuntu endpoint
---------------

Perform the following actions on the endpoint to generate the event:

#. Identify the network interface:

   .. code-block:: console

      # ip link show

   Replace ``<INTERFACE_NAME>`` in the commands below with the interface name from the output, such as ``ens5`` or ``eth0``.

#. Enable promiscuous mode on the network interface:

   .. code-block:: console

      # ip link set <INTERFACE_NAME> promisc on

The command enables promiscuous mode on the specified network interface, causing the Linux Audit subsystem to generate an ``ANOM_PROMISCUOUS`` audit event.

Navigate to **Threat intelligence > Threat Hunting > Findings** on the Wazuh dashboard. Filter by ``event.code: ANOM_PROMISCUOUS`` to view the Network interface entered promiscuous mode finding, which appears within five minutes:

.. thumbnail:: /images/manual/system-calls-monitoring/network-interface-promiscuous-mode-finding.png
   :title: Network interface entered promiscuous mode finding
   :alt: Network interface entered promiscuous mode finding
   :align: center
   :width: 80%

To turn promiscuous mode off again, run ``ip link set <INTERFACE_NAME> promisc off``.
