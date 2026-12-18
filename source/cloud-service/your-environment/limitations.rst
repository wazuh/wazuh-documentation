.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn about the limitations of a Wazuh Cloud environment, such as no shell access and restricted API access.

Limitations
===========

We manage the infrastructure, scaling, updates, and security of your environment, so some access is limited.

If you need more, contact Wazuh support.

No shell or infrastructure access
---------------------------------

You don't have command-line, shell, or SSH access to the infrastructure of your environment. You can't edit configuration files or restart services directly.

Restricted API access
---------------------

The Wazuh manager API and the Wazuh indexer API aren't exposed by default. You can request access to these APIs through Wazuh support. Even when access is enabled, write operations through the Wazuh indexer API aren't permitted.

Wazuh version updates
---------------------

We update your environment. You can't change its Wazuh version.

Region
------

You choose the region when you create the environment. You can't change it afterward.

Platform limits
---------------

Wazuh Cloud has fixed limits on dashboards and queries that run at the same time, and on API request rates. Most environments never reach them. Contact Wazuh support if they affect you, or to learn the limit values for your environment.
