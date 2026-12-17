.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: The Wazuh agent is a multi-platform component of the Wazuh solution that runs on the endpoints you want to monitor.

Wazuh agent
===========

The Wazuh agent runs on your Linux, Windows, and macOS endpoints. It collects logs, file changes, system inventory, and configuration assessment results, and sends them to the Wazuh manager over HTTPS. The Wazuh manager uses the inventory to find vulnerabilities. The Wazuh agent runs Active Response actions when the Wazuh manager asks.

After you install the Wazuh agent on an endpoint, enroll it with the Wazuh manager. Enrollment authorizes the Wazuh agent to communicate securely with the Wazuh manager. This guide explains the available enrollment methods, the Wazuh agent life cycle, common management tasks, and how to upgrade Wazuh agents.

.. topic:: Contents

   .. toctree::
      :maxdepth: 3

      Enrollment <agent-enrollment/index>
      Connection <agent-management/agent-connection>
      Administration <agent-management/agent-administration>
      Upgrade <agent-management/upgrade-agents-remotely>
