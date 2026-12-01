.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Wazuh is a comprehensive open source cybersecurity platform. Check out the user manual to find out how to configure and get the most out of the solution. 

User manual
===========

The Wazuh user manual explains how to configure, run, and maintain each part of your Wazuh deployment. Use it once your Wazuh installation is ready.

The manual starts with the central components: the Wazuh manager, the Wazuh indexer, the Wazuh dashboard, and the Wazuh agent. It then covers data analysis, user administration, and the security capabilities these components deliver together. The reference section lists every setting in the configuration files.

The user manual contains the following sections:

-  :doc:`Wazuh manager </user-manual/manager/index>`: analyzes event data from Wazuh agents and external APIs, enriches it, and forwards it to the Wazuh indexer
-  :doc:`Wazuh manager cluster </user-manual/wazuh-server-cluster/index>`: runs several Wazuh manager nodes as one service to share Wazuh agent connections and event processing
-  :doc:`Wazuh manager API </user-manual/api/index>`: manages Wazuh agents, agent groups, and the Wazuh manager cluster through a RESTful API
-  :doc:`Wazuh indexer </user-manual/wazuh-indexer/index>`: stores and searches security data, and evaluates events against detection rules to generate findings
-  :doc:`Wazuh indexer cluster </user-manual/wazuh-indexer-cluster/index>`: runs several Wazuh indexer nodes together for scalability, high availability, and performance
-  :doc:`Wazuh indexer API </user-manual/indexer-api/index>`: queries data and manages indices, data streams, users, and detection content through a RESTful API
-  :doc:`Wazuh dashboard </user-manual/wazuh-dashboard/index>`: provides the web interface for visualizing security data, investigating events, and managing the platform
-  :doc:`Wazuh agent </user-manual/agent/index>`: covers Wazuh agent enrollment, the agent life cycle, and connection checks
-  :doc:`Data analysis </user-manual/data-analysis/index>`: shows how Wazuh normalizes events, applies detection rules, and generates findings
-  :doc:`User administration </user-manual/user-administration/index>`: covers passwords, internal users with role-based access control (RBAC), single sign-on (SSO), and Active Directory or LDAP
-  :doc:`Capabilities </user-manual/capabilities/index>`: describes the security capabilities of Wazuh, such as file integrity monitoring and vulnerability detection
-  :doc:`Reference </user-manual/reference/index>`: lists the settings in the Wazuh manager and Wazuh agent configuration files

.. toctree::
   :hidden:
   :maxdepth: 2
   :titlesonly:

   manager/index
   wazuh-server-cluster/index
   api/index
   wazuh-indexer/index
   wazuh-indexer-cluster/index
   indexer-api/index
   wazuh-dashboard/index
   agent/index
   data-analysis/index
   user-administration/index
   capabilities/index
   reference/index

..
      ruleset/index
