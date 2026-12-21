.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Wazuh Cloud is a SaaS platform with intentionally limited access to certain platform components. Learn more in this section.

Limitations
===========

Wazuh Cloud is a software as a service (SaaS) platform. Wazuh takes responsibility for infrastructure management, scaling, updates, and security hardening. While this reduces operational overhead for users, it also means that access to certain components of the platform is intentionally limited. These safeguards ensure multi-tenant security, platform stability, and compliance with industry standards.

Dashboard access only
---------------------

Users interact with Wazuh Cloud exclusively through the Wazuh dashboard and the ports required for agent communication.

Restricted API access
---------------------

* The Wazuh Server API and Wazuh indexer API are not accessible by default.
* Access to these APIs can be enabled on request through Wazuh Support.
* Even when access is enabled, write operations through the Wazuh indexer API aren't permitted.

No shell or infrastructure access
---------------------------------

Users do not have direct command-line or shell access to the underlying cloud infrastructure. This ensures that the environment remains secure, stable, and consistent across tenants.

These restrictions are in place to protect the integrity of the platform and to provide a reliable service. If you need functionality beyond these defaults, contact `Wazuh support <https://wazuh.com/services/professional-support/>`__ to discuss available options.

