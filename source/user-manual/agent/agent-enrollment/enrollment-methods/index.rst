.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: This section describes the methods available for enrolling Wazuh agents. Learn more in this section of the documentation.

Enrollment methods
==================

We recommend enrolling a Wazuh agent with an enrollment token: pass it when you install the package, or run ``wazuh-agent-auth`` later. The token carries the Wazuh manager address and its CA, so you edit no files. See the :doc:`Deployment variables </user-manual/agent/agent-enrollment/deployment-variables/index>` section. To enroll Wazuh 4.x agents, see :doc:`Enrolling Wazuh 4.x agents </user-manual/agent/agent-enrollment/enrolling-4x-agents>`. You can also enroll a Wazuh agent in two other ways:

#. :doc:`Enrollment through agent configuration <via-agent-configuration/index>`: Configure the IP address or fully qualified domain name (FQDN) of the Wazuh manager on the Wazuh agent. The Wazuh agent requests the client key from the Wazuh manager and imports it automatically.

#. :doc:`Enrollment through the Wazuh manager API <via-manager-API/index>`: Request the client key from the Wazuh manager API and import it manually on the Wazuh agent.

.. toctree::
   :hidden:
   :maxdepth: 1

   via-agent-configuration/index
   via-manager-API/index
