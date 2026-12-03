.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: The Wazuh manager API is a RESTful API that enables you to manage Wazuh agents, agent groups, enrollment tokens, and Wazuh manager nodes.

Wazuh manager API
=================

The Wazuh manager API is a RESTful API that enables you to manage Wazuh agents, agent groups, enrollment tokens, and Wazuh manager nodes from scripts or the command line. The Wazuh dashboard uses the same API for these tasks. To search stored events and findings, use the Wazuh indexer API instead.

You can send requests from **Dev Tools** in the Wazuh dashboard, with cURL, or from any program that sends HTTPS requests.

Here is a list of the Wazuh manager API capabilities:

-  Wazuh agent management
-  Agent enrollment token management (create, list, revoke, and purge)
-  Agent and agent group reload
-  On-demand vulnerability scans of Wazuh agents
-  Wazuh manager node information, status, logs, configuration, and restart
-  Cluster control and overview
-  MITRE ATT&CK overview
-  Role-Based Access Control (RBAC)
-  API management (HTTPS, configuration)
-  Users management
-  Statistical information

Refer to the :doc:`Wazuh manager API reference </user-manual/api/reference>` for details about all the Wazuh manager API endpoints. For practical, real-world examples of how to use these capabilities, see the :doc:`use cases <use-cases>` section.

.. topic:: Contents

   .. toctree::
      :maxdepth: 2

      Getting started <getting-started>
      Requests and responses <requests-responses>
      Practical examples <api-examples>
      Configuration <configuration>
      Securing the API <securing-api>
      RBAC <rbac/index>
      Filtering data using WQL <queries>
      Use cases <use-cases>
      reference
