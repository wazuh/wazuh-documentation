.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Find answers to common questions about Wazuh Cloud, its trial, billing, hosting, support, data limits, and access to your environment.

Cloud service FAQ
=================

This page answers common questions about Wazuh Cloud, its trial, billing, hosting, support, data limits, and access to your environment.

What is Wazuh Cloud?
--------------------

Wazuh Cloud is the software as a service (SaaS) edition of Wazuh. We host and run the Wazuh central components. You enroll agents and use the Wazuh dashboard to monitor your endpoints and respond to threats.

What is Wazuh Console?
----------------------

Wazuh Console, at `https://console.cloud.wazuh.com <https://console.cloud.wazuh.com>`__, is the web application where you manage your organization, members, environments, subscriptions, and invoices. See :doc:`Wazuh Console </cloud-service/index>`.

Can I try it for free?
----------------------

Yes. You can :doc:`start a 14-day free trial </cloud-service/getting-started/start-trial>`. Your organization can have one active trial at a time, and can start another trial 90 days after the previous one started.

Do I need a credit card to start a trial?
-----------------------------------------

No. A payment method is optional when you create a trial. You can add one later with **Edit trial**, or buy the environment at any time during the trial.

Will I be charged when my trial is over?
----------------------------------------

Only if the trial has a payment method when it ends. Then it becomes a paid environment at the price you selected. Without a payment method, the environment and its data are deleted.

Is Wazuh Cloud PCI DSS compliant?
---------------------------------

Yes. Wazuh Cloud is validated as a PCI DSS Level 1 Service Provider.

Is Wazuh Cloud SOC 2 compliant?
-------------------------------

Yes. Wazuh Cloud complies with SOC 2 standards.

How can I get support?
----------------------

Go to **Help** > **Support**. Paid customers open tickets with **Access Support Portal**. During a trial, use **Contact us**.

See :doc:`Support </cloud-service/support>`.

Where is Wazuh Cloud hosted?
----------------------------

Wazuh Cloud is hosted on Amazon Web Services (AWS).

.. _cloud_starting_faq_which_regions_are_available:

Which regions are available?
----------------------------

You select the region when you create an environment, and you can't change it later. The following regions are available:

**Asia Pacific**

-  Tokyo: ``ap-northeast-1``

-  Mumbai: ``ap-south-1``

-  Singapore: ``ap-southeast-1``

-  Sydney: ``ap-southeast-2``

**Europe**

-  Frankfurt: ``eu-central-1``

-  London: ``eu-west-2``

**North America**

-  Canada: ``ca-central-1``

-  N\. Virginia: ``us-east-1``

-  Ohio: ``us-east-2``

What is a setting?
------------------

A setting is a configuration option for a Wazuh Cloud environment, such as **Active Agents**, **EPS**, or **Indexed Data Retention**. Settings define the limits and functionality of the environment, and they determine its price. See :doc:`Settings </cloud-service/your-environment/settings>`.

What is the indexed data?
-------------------------

Indexed data is the data available on the Wazuh dashboard. Wazuh ingests events from agents, indexes them, and makes them searchable and analyzable.

What is the archive data?
-------------------------

Archive data is the long-term copy that Wazuh keeps as compressed files in AWS S3. You download the files to read them. See the :doc:`Archive data </cloud-service/archive-data/index>` section.

What happens if the indexed data capacity setting is reached?
-------------------------------------------------------------

When the indexed data capacity is reached, Wazuh automatically removes the oldest events from the index. Findings stay available as archive data. Other events aren't archived. See the :doc:`Archive data </cloud-service/archive-data/index>` section to learn more.

How is indexed data rotated?
----------------------------

Wazuh removes indexed data when it reaches either limit, whichever comes first: **Indexed Data Retention** or **Indexed Data Capacity**. Take an environment with 3 months of retention and 100 GB of capacity. If you index 100 GB in the first month, the capacity is full, and Wazuh starts removing the oldest data right away. If you index 20 GB a month, the capacity never fills, and Wazuh removes each month of data when it is 3 months old.

What happens if the EPS limit is exceeded?
------------------------------------------

If incoming events per second exceed the **EPS** setting of your environment, Wazuh holds the extra events in a queue. When the queue is full, Wazuh drops new events, and they don't generate findings. The environment details page shows **Limit exceeded** in the **Events per second (EPS)** chart when this happens.

Can I increase my settings?
---------------------------

Yes. Use **Edit settings** on the environment details page to increase the settings of a paid environment. To lower a setting or change the billing period, contact support. See :doc:`Settings </cloud-service/your-environment/settings>`.

Can I cancel at any time?
-------------------------

Yes. You can cancel at any time with no penalty. A canceled paid environment stays available until the end of the current billing period, and you aren't charged again. A canceled trial environment is deleted right away. See :doc:`Cancel an environment </cloud-service/your-environment/cancel-environment>`.

How can I send data to my environment?
--------------------------------------

Your environment receives data through the Wazuh agents enrolled in it. See :doc:`Enrolling agents </cloud-service/getting-started/enroll-agents>`.

Can I change the URL to access the environment?
-----------------------------------------------

Yes. You can configure your own domain name for the environment from Wazuh Console. The default URL keeps working. See :doc:`Custom DNS </cloud-service/your-environment/custom-dns>`.

Can I index the archive data again?
-----------------------------------

You can download the archive data and index it again in your own local Wazuh deployment. You can't index it again in your Wazuh Cloud environment.

What happens if the active agents setting is reached?
-----------------------------------------------------

Agents over the limit can't send data to your environment, and each one writes the reason in its agent log. Raise the setting or reduce the number of active agents.

Can I get SSH access to my environment?
---------------------------------------

No. For security reasons, SSH and shell access aren't available. You manage the environment from Wazuh Console and work with your data in the Wazuh dashboard. See :doc:`Limitations </cloud-service/your-environment/limitations>`.

Can I send data directly to the Wazuh indexer of my environment?
----------------------------------------------------------------

No. Your environment receives data through Wazuh agents.

Can I use single sign-on (SSO)?
-------------------------------

Yes, for the Wazuh dashboard. To authenticate Wazuh dashboard users with an external identity provider, such as a SAML provider, contact Wazuh support. Wazuh Console uses its own accounts, with optional multi-factor authentication. See :doc:`Authentication and authorization </cloud-service/your-environment/manage-auth>`.

Do I have access to the Wazuh manager API?
------------------------------------------

You can use the Wazuh manager API from **Dev Tools** in the Wazuh dashboard. The Wazuh manager API isn't exposed outside the environment by default. To request access from a specific IP address, contact Wazuh support. See :doc:`Limitations </cloud-service/your-environment/limitations>`.

Do I have access to the Wazuh indexer API?
------------------------------------------

The Wazuh indexer API isn't exposed by default. To request access from a specific IP address, contact Wazuh support. When access is granted, you can use the ``GET`` methods of the Wazuh indexer API. See :doc:`Limitations </cloud-service/your-environment/limitations>`.

How can I forward my data to another solution or SOC?
-----------------------------------------------------

Download your data from the archive data and send it to the other solution or Security Operations Center (SOC). See :doc:`Archive data </cloud-service/archive-data/index>`.

Is my environment shared with other customers?
----------------------------------------------

No. Your environment is isolated from other customers, and only your organization has access to it.
