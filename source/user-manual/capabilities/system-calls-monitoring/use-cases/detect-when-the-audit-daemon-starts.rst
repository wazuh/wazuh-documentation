.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: This use case demonstrates how Wazuh detects when the Linux Audit daemon (auditd) starts on a monitored Linux endpoint.

Detect when the Audit daemon starts
====================================

This use case demonstrates how Wazuh detects when the Linux Audit daemon (``auditd``) starts.

Ubuntu endpoint
---------------

Perform the following actions on the endpoint to generate the event:

#. Restart the Audit daemon. A restart writes a ``DAEMON_START`` record even when the daemon is already running:

   .. code-block:: console

      # systemctl restart auditd

#. Verify that the service has started:

   .. code-block:: console

      # systemctl status auditd

Navigate to **Threat intelligence > Threat Hunting > Findings** on the Wazuh dashboard. Filter by ``event.code: DAEMON_START`` to view the Audit daemon started or resumed finding, which appears within five minutes:

.. thumbnail:: /images/manual/system-calls-monitoring/audit-daemon-started-finding.png
   :title: Audit daemon started finding
   :alt: Audit daemon started finding
   :align: center
   :width: 80%
