.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: This use case demonstrates how Wazuh detects when a network interface enters promiscuous mode on a monitored Linux endpoint.

Detect a network interface entering promiscuous mode
======================================================

This use case demonstrates how Wazuh detects when a network interface enters promiscuous mode. An interface in promiscuous mode captures all the traffic it receives. Unexpected promiscuous mode can mean packet sniffing.

Ubuntu endpoint
---------------

Perform the following actions to test the configuration:

#. Identify the network interface:

   .. code-block:: console

      # ip link show

   In this example, the network interface is ``ens5``.

#. Enable promiscuous mode on the network interface:

   .. code-block:: console

      # ip link set ens5 promisc on

The command enables promiscuous mode on the specified network interface, causing the Linux Audit subsystem to generate an ``ANOM_PROMISCUOUS`` audit event.

Navigate to **Threat intelligence > Threat Hunting > Findings** on the Wazuh dashboard to view the Network interface entered promiscuous mode finding:

.. thumbnail:: /images/manual/system-calls-monitoring/network-interface-promiscuous-mode-finding.png
   :title: Network interface entered promiscuous mode finding
   :alt: Network interface entered promiscuous mode finding
   :align: center
   :width: 80%

To turn promiscuous mode off again, run ``ip link set ens5 promisc off``.
