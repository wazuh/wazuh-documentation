.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Cancel a trial or a paid Wazuh Cloud environment, resume a subscription, or delete a canceled environment.

Cancel an environment
=====================

Canceling a trial deletes its environment right away. Canceling a paid environment stops its renewal, and the environment stays available until the end of the billing period. You need the **Editor** role.

.. warning::

   When an environment is deleted, all its data is permanently deleted and can't be recovered. Download any archive data you want to keep before you cancel or delete the environment. See :doc:`Archive data </cloud-service/archive-data/index>`.

Canceling a trial
-----------------

When you cancel a trial, its environment is deleted right away.

#. In the sidebar, under **Wazuh Cloud**, select **Environments**.

#. Open the options menu (**⋮**) of the trial and select **Cancel**.

#. Confirm the cancellation.

Canceling a paid environment
----------------------------

When you cancel a paid environment, its subscription doesn't renew. The environment stays available until the end of the current billing period. Then it stops, and you can't access it or its data.

#. In the sidebar, under **Wazuh Cloud**, select **Environments**.

#. Open the options menu of the environment and select **Cancel**.

#. Confirm the cancellation.

The environment shows a **Cancels** pill with the date when it stops.

You can also go to **Billing** > **Subscriptions** > **Cloud Subscriptions**, open the options menu of the subscription, and select **Unsubscribe**.

You can't cancel a subscription while it has a payment pending. Pay the amount due first.

Resuming a subscription
-----------------------

Before the billing period ends, you can undo the cancellation.

#. In the sidebar, under **Wazuh Cloud**, select **Environments**.

#. Open the options menu of the environment and select **Resume subscription**.

You can also select **Resume subscription** in the options menu of the subscription under **Billing** > **Subscriptions** > **Cloud Subscriptions**.

Deleting a canceled environment
-------------------------------

A canceled paid environment stays available until its **Cancels** date. To delete it before that date:

#. In the sidebar, under **Wazuh Cloud**, select **Environments**.

#. Open the options menu of the environment and select **Delete**.

#. Confirm that you want to delete the environment now, without waiting for the period to end.

You don't get a refund for the remaining days. You can't delete an environment while its subscription has a payment pending.
