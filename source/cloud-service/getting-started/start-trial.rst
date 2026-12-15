.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Start a free 14-day Wazuh Cloud trial, edit or buy it, and learn what happens when the trial ends.

Starting a trial
================

A trial gives you a free Wazuh Cloud environment for 14 days. You need the **Editor** role.

Trial conditions
----------------

You don't need a payment method, and we don't charge you during the trial. AI reports aren't included.

Connect at least one agent within 4 days, or the trial is canceled.

You can have one trial at a time. You can start another one 90 days after the last one started.

If you see **All trial slots are in use right now**, try again later.

Creating a trial
----------------

#. In the sidebar, under **Wazuh Cloud**, select **Environments**.

#. Select **Create Trial**, or **Start free 14-day trial** if you have no environments yet.

   The **Create Trial** dialog opens.

#. Enter a name and select the **Region** closest to your endpoints. You can't change the region later.

   Choose the size settings, or keep the defaults. See :doc:`Settings </cloud-service/your-environment/settings>`.

#. Optionally, under **Apply discount code**, enter your **Discount code** and select **Validate**.

#. Select **Monthly** or **Yearly**. You pay this price only if you keep the environment after the trial.

#. Select **Proceed to Confirmation**. The **Confirm Trial** dialog opens.

#. Optionally, add a payment method. You can also add it later.

#. Review the **Selected Settings** and the **Price**.

#. Select **I accept the terms and conditions of the Wazuh Cloud services.**

#. Select **Create Trial**.

Wazuh Console creates your environment and emails you when it's ready. Select **Go to environment** to follow its status.

When the environment is active, :doc:`access the Wazuh dashboard </cloud-service/getting-started/access-wazuh-wui>` and :doc:`enroll your agents </cloud-service/getting-started/enroll-agents>`.

.. thumbnail:: /images/cloud-service/create-trial-dialog.jpg
   :title: Create Trial dialog
   :alt: Create Trial dialog with the environment name, region, settings, discount code, and pricing options.
   :align: center
   :width: 80%

.. thumbnail:: /images/cloud-service/trial-ready-dialog.jpg
   :title: Trial ready dialog
   :alt: Trial ready dialog confirming that the trial environment is being created, with the Go to environment button.
   :align: center
   :width: 80%

.. _cloud_start_trial_editing_a_trial:

Editing a trial
---------------

You can change the settings of an active trial. You can't change its region.

#. In the sidebar, under **Wazuh Cloud**, select **Environments**.

#. Open the trial environment and select **Manage** > **Edit trial**.

#. Change the settings. The new price shows on the right.

   .. thumbnail:: /images/cloud-service/edit-trial-dialog.png
      :title: Edit Trial dialog
      :alt: Edit Trial dialog with the current settings, the current price, and the updated price.
      :align: center
      :width: 80%

#. Select **Proceed to Confirmation**.

#. Optionally, add a payment method.

#. Select the checkbox to accept the terms and conditions, and select **Save Changes**.

If you keep the environment after the trial, you pay the new price.

.. _cloud_start_trial_buying_a_trial:

Buying a trial
--------------

You can turn a trial into a paid environment before the trial ends. The environment keeps its name, region, and data.

#. In the sidebar, under **Wazuh Cloud**, select **Environments**.

#. Open the trial environment and select **Buy**.

#. In the **Buy Trial** window, review the settings and select **Monthly** or **Yearly**.

   .. thumbnail:: /images/cloud-service/buy-trial-dialog.png
      :title: Buy Trial dialog
      :alt: Buy Trial dialog with the environment settings, the Monthly and Yearly prices, and the terms checkbox.
      :align: center
      :width: 80%

#. Select the checkbox to accept the terms and conditions, and select **Continue to payment**.

#. In the **Confirm Cloud Environment** window, under **Payment Information**, select a card from **Existing Payment Method** or add one in **New Payment Method**.

#. Select **Confirm purchase**.

When the payment goes through, the trial becomes a paid environment.

When the trial ends
-------------------

We email you 7 days and 2 days before the trial ends. Then:

+----------------------------------+-----------------------------------------------------------------------+
| **Situation**                    | **Result**                                                            |
+==================================+=======================================================================+
| With a payment method            | The trial becomes a paid environment with the settings, billing       |
|                                  | period, and discount code you chose. We charge the payment method. If |
|                                  | the payment fails, complete it from |cloud_doc_subscriptions|. If it  |
|                                  | remains unpaid, the environment is terminated.                        |
+----------------------------------+-----------------------------------------------------------------------+
| Without a payment method         | The trial ends and the environment and its data are deleted.          |
+----------------------------------+-----------------------------------------------------------------------+
| No agent connected within 4 days | The trial is canceled and the environment is terminated, even before  |
|                                  | the 14 days end.                                                      |
+----------------------------------+-----------------------------------------------------------------------+

To keep your environment, :ref:`buy it <cloud_start_trial_buying_a_trial>` or add a payment method with **Edit trial** before the trial ends.

To end a trial early, open it and select **Manage** > **Cancel trial**. The environment is deleted right away. See :doc:`Cancel an environment </cloud-service/your-environment/cancel-environment>`.

Requesting assistance
---------------------

To ask our team for help with your trial, open the trial environment and select **Manage** > **Request assistance**. Then follow the steps in :ref:`Requesting assistance under Support <cloud_support_requesting_assistance>`.

.. thumbnail:: /images/cloud-service/request-assistance-dialog.png
   :title: Request assistance dialog
   :alt: Request assistance dialog with the Cloud environment selector and the Message field.
   :align: center
   :width: 80%

Our team contacts you by email. To talk to sales, see :doc:`Support </cloud-service/support>`.


.. |cloud_doc_subscriptions| replace:: :doc:`Subscriptions </cloud-service/account-billing/subscriptions>`
