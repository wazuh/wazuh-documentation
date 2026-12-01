.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: This use case demonstrates how Wazuh detects when the Linux Audit daemon (auditd) stops unexpectedly on a monitored Linux endpoint.

Detect when the Audit daemon stops
===================================

Wazuh generates the Audit daemon stopped finding when ``auditd`` stops. An unplanned stop can mean someone is hiding their activity from the audit log. The next use case starts it again.

Ubuntu endpoint
---------------

Perform the following actions on the endpoint to generate the event:

#. Stop the Audit daemon:

   .. code-block:: console

      # systemctl stop auditd

#. Verify that the service has stopped:

   .. code-block:: console

      # systemctl status auditd

Navigate to **Threat intelligence > Threat Hunting > Findings** on the Wazuh dashboard. Filter by ``event.code: DAEMON_END`` to view the Audit daemon stopped finding, which appears within five minutes:

.. thumbnail:: /images/manual/system-calls-monitoring/audit-daemon-stopped-finding.png
   :title: Audit daemon stopped finding
   :alt: Audit daemon stopped finding
   :align: center
   :width: 80%
