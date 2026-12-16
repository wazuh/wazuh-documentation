.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Check the terms of this glossary to learn more about Wazuh Cloud and Wazuh Console.

Glossary
========

Active agents
   The most agents that can be connected to an environment at the same time, from 100 to 10,000.

API key
   A secret token for the Wazuh Console API that acts for your organization. It doesn't expire. See :doc:`Authentication </cloud-service/apis/authentication>`.

Archive data
   A copy of your findings stored in AWS S3, for long-term storage. See :doc:`Archive data </cloud-service/archive-data/index>`.

Archive data retention
   How long archive data is kept: 1, 3, 6, 12, or 24 months.

Cloud ID
   The 12-character ID of an environment. It's shown as **ID** on the details page and is part of the environment URL.

Editor
   The role with full access, including billing, members, and API keys.

Environment
   A full Wazuh deployment that we run for you, with its own Wazuh dashboard, settings, and subscription.

EPS
   Events per second: how many events an environment can analyze each second.

Indexed data
   The data you can search in the Wazuh dashboard.

Indexed data capacity
   The maximum size of indexed data, in GB.

Indexed data retention
   How long indexed data is kept, from 1 to 6 months.

Organization
   Holds your members, environments, deployments, subscriptions, and API keys. You can belong to more than one.

Region
   Where your environment is hosted. You can't change it later. See :ref:`Which regions are available? <cloud_starting_faq_which_regions_are_available>`.

Subscription
   A monthly or yearly payment for an environment or a feed. Manage it under **Billing** > **Subscriptions**.

Support plan
   Your level of technical support: Standard or Premium.

Trial
   A free Wazuh Cloud environment for 14 days. You can have one at a time. See :doc:`Starting a trial </cloud-service/getting-started/start-trial>`.

Viewer
   The read-only role. Viewers can't change anything or open billing.

Wazuh Cloud
   The software as a service (SaaS) edition of Wazuh.

Wazuh Console
   The web application where you manage your organization, environments, Wazuh Cyber Threat Intelligence (CTI) feeds, and billing.

Wazuh Console API
   The API of Wazuh Console, which gives you credentials to download archive data. See :doc:`Wazuh Console API </cloud-service/apis/index>`.
