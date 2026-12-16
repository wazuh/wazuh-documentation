.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: The Wazuh indexer provides its core Wazuh-specific capabilities through a set of plugin modules. Find more information in this section of the documentation.

Wazuh indexer modules
=====================

The Wazuh indexer adds its Wazuh features through these modules:

-  **Setup**: creates the Wazuh indices, templates, and retention policies at startup.
-  **Content Manager**: downloads Wazuh Cyber Threat Intelligence (CTI) content and moves your own content through the **Draft**, **Test**, and **Custom** spaces.
-  **Security Analytics**: evaluates events against Sigma rules and stores findings. The Wazuh dashboard shows it as **Ruleset management**.
-  **Alerting**: runs monitors on your data, including Active Response monitors.
-  **Notifications**: sends messages to Slack, email, webhooks, and other channels.
-  **Reporting**: creates scheduled and on-demand reports.

.. toctree::
   :hidden:
   :titlesonly:

   setup
   content-manager
   reporting
   security-analytics
   notifications
   alerting
