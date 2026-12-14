.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn about the settings of a Wazuh Cloud environment, and how to upgrade a paid environment or rename an environment.

Settings
========

The settings of an environment set its capacity and its price.

To check whether your environment is close to its limits, see :doc:`Monitor usage </cloud-service/your-environment/monitor-environment-usage>`.

Environment settings
--------------------

The **Settings** card of the details page shows the current values.

+----------------------------+--------------------------------------------------------------------+---------------------------------------------+
| **Setting**                | **Description**                                                    | **Values**                                  |
+============================+====================================================================+=============================================+
| **Active Agents**          | Maximum number of Wazuh agents connected to the environment at the | 100 to 10,000                               |
|                            | same time.                                                         |                                             |
+----------------------------+--------------------------------------------------------------------+---------------------------------------------+
| **EPS**                    | Events per second the environment analyzes.                        | 500 to 30,000                               |
+----------------------------+--------------------------------------------------------------------+---------------------------------------------+
| **Indexed Data Retention** | How long indexed data is kept.                                     | 1 to 6 months                               |
+----------------------------+--------------------------------------------------------------------+---------------------------------------------+
| **Indexed Data Capacity**  | Maximum size of the indexed data.                                  | 25 GB to 100,000 GB                         |
+----------------------------+--------------------------------------------------------------------+---------------------------------------------+
| **Archive Data Retention** | How long archive data is kept.                                     | 1, 3, 6, 12, or 24 months                   |
+----------------------------+--------------------------------------------------------------------+---------------------------------------------+
| **Support Plan**           | Level of support from the Wazuh team.                              | **Standard Support** or **Premium Support** |
+----------------------------+--------------------------------------------------------------------+---------------------------------------------+

Active agents
^^^^^^^^^^^^^

The maximum number of agents connected at the same time. You can register more agents, but only this many can be active.

EPS
^^^

The number of events per second the environment can analyze. Wazuh Console suggests a value from your number of agents, and you can't set less than half of it.

Indexed data
^^^^^^^^^^^^

Indexed data is the data you can search in the Wazuh dashboard.

**Indexed Data Retention** is the maximum time data stays indexed. When data is older than the retention period, Wazuh removes it.

**Indexed Data Capacity** is the maximum size of the indexed data. When it's full, Wazuh removes the oldest data, even within the retention period. Wazuh Console suggests a value from **EPS** and **Indexed Data Retention**, and you can't set less than half of it.

Findings stay available as archive data for the archive retention period. Other events aren't archived.

Archive data
^^^^^^^^^^^^

**Archive Data Retention** is how long Wazuh keeps your data as compressed files in AWS S3. You can download these files, but you can't search them. The suggested value is 12 months.

See :doc:`Archive data </cloud-service/archive-data/index>`.

.. _cloud_settings_upgrading_a_paid_environment:

Upgrading a paid environment
----------------------------

You can raise the settings of a paid environment. You need the **Editor** role.

#. Open the environment.

#. Select **Edit settings**.

   The **Edit Environment** dialog opens. You can't pick values lower than the current ones.

#. Raise the settings you need. The new price shows on the right.

#. Select **Continue**.

#. Keep the current payment method, or choose another one.

#. Select **Confirm upgrade**.

You pay a prorated amount today for the rest of the billing period. The new settings apply a few minutes after the payment.

To lower a setting or switch between monthly and yearly billing, contact Wazuh support.

When you can't upgrade
^^^^^^^^^^^^^^^^^^^^^^

You can't upgrade when:

-  The environment is a trial. Use **Edit trial** instead. See :ref:`Editing a trial <cloud_start_trial_editing_a_trial>`.

-  The environment is canceled, or its subscription is scheduled for cancellation. Resume the subscription first. See :doc:`Cancel an environment </cloud-service/your-environment/cancel-environment>`.

-  A previous change is still being applied. Try again once the environment is **Active**.

-  The subscription has a payment pending. Pay what is due first.

-  Every setting is already at its maximum.

-  The increase is too large to charge automatically. Contact support to make the change.

If the payment fails, nothing changes.

Renaming an environment
-----------------------

#. Open the details page of the environment.

#. Select **Edit name**.

#. Enter the new name.

   .. thumbnail:: /images/cloud-service/edit-environment-name-dialog.png
      :title: Edit name dialog
      :alt: Edit name dialog with the environment name field and the Save name button.
      :align: center
      :width: 80%

#. Select **Save name**.
