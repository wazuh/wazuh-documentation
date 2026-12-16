.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Review your subscriptions in Wazuh Console, pay pending amounts, and cancel or resume subscriptions.

Subscriptions
=============

The **Subscriptions and Payments** page shows what your organization pays for.

You need the **Editor** role to open this page.

#. In the sidebar, under **Billing**, select **Subscriptions**.

**Deployment Subscriptions** lists the Wazuh Cyber Threat Intelligence (CTI) feed subscriptions of your self-hosted Wazuh deployments. Every organization has a free **Open** subscription.

**Cloud Subscriptions** lists your Wazuh Cloud environments. **Payment Methods** lists your cards.

Reading a subscription
----------------------

A **<AMOUNT> due** badge in the **State** column means that a payment is pending.

.. thumbnail:: /images/cloud-service/deployment-subscriptions-tab.jpg
   :title: Deployment Subscriptions tab
   :alt: Deployment Subscriptions tab showing the free Open subscription and the Buy Feed Subscription button.
   :align: center
   :width: 80%

Subscription states
^^^^^^^^^^^^^^^^^^^

+---------------+------------------------------------------------------------------------+
| **State**     | **Description**                                                        |
+===============+========================================================================+
| **Pending**   | The subscription is waiting for its first payment to be confirmed.     |
+---------------+------------------------------------------------------------------------+
| **Trialing**  | The Wazuh Cloud environment is in its free trial.                      |
+---------------+------------------------------------------------------------------------+
| **Active**    | The subscription is paid and renews automatically at the end of each   |
|               | billing period.                                                        |
+---------------+------------------------------------------------------------------------+
| **Canceling** | The subscription is canceled. It stays active until the end of the     |
|               | current billing period and doesn't renew.                              |
+---------------+------------------------------------------------------------------------+
| **Past due**  | A payment failed. The Wazuh Cloud environment is suspended until you   |
|               | pay the pending amount.                                                |
+---------------+------------------------------------------------------------------------+
| **Suspended** | Wazuh suspended the subscription for a reason other than a failed      |
|               | payment. Its environment is suspended; contact Wazuh sales at          |
|               | `cs@wazuh.com <mailto:cs@wazuh.com>`__.                                |
+---------------+------------------------------------------------------------------------+
| **Canceled**  | The subscription ended, either because you canceled it and its billing |
|               | period ran out, or because a payment was still unpaid when the         |
|               | suspension ended. You can't resume it.                                 |
+---------------+------------------------------------------------------------------------+
| **Expired**   | The first payment was never confirmed, so the subscription never       |
|               | started.                                                               |
+---------------+------------------------------------------------------------------------+

Paying a pending amount
-----------------------

When a payment fails, the subscription shows a **<AMOUNT> due** badge and its environment is suspended. Pay it soon, or the environment and its data are deleted. See :ref:`Suspension and termination for non-payment <cloud_environment_details_suspension_and_termination_for_non_payment>`.

To pay:

#. In the sidebar, under **Billing**, select **Subscriptions**.

#. Select the **Deployment Subscriptions** or **Cloud Subscriptions** tab.

#. Select the **<AMOUNT> due** badge of the subscription.

#. Choose a saved card or add a new one. See :doc:`Payment methods </cloud-service/account-billing/payment-methods>`.

#. Select **Pay <AMOUNT>**.

The subscription is active again. If you need more time, contact Wazuh. See :doc:`Support </cloud-service/support>`.

Canceling a subscription
------------------------

A canceled subscription stays active until the end of the billing period, then stops.

#. In the sidebar, under **Billing**, select **Subscriptions**.

#. Select the **Deployment Subscriptions** or **Cloud Subscriptions** tab.

#. Open the options menu of the subscription and select **Unsubscribe**.

#. Select **Unsubscribe** to confirm.

The state changes to **Canceling**.

To cancel a Wazuh Cloud environment from its own page, see :doc:`Cancel an environment </cloud-service/your-environment/cancel-environment>`.

Resuming a subscription
-----------------------

While a subscription is **Canceling**, you can undo the cancellation.

#. In the sidebar, under **Billing**, select **Subscriptions**.

#. Select the **Deployment Subscriptions** or **Cloud Subscriptions** tab.

#. Open the options menu of the subscription and select **Resume subscription**.

#. Select **Resume subscription** to confirm.

The subscription renews as usual.

When no action is available
---------------------------

If you can't change a subscription, its options menu says why:

+---------------------------------------------------------------------+------------------------------------------------------------------------+
| **Message**                                                         | **Meaning**                                                            |
+=====================================================================+========================================================================+
| **Waiting for the first payment to be confirmed.**                  | The first payment is being processed.                                  |
+---------------------------------------------------------------------+------------------------------------------------------------------------+
| **Nothing to do until the trial ends.**                             | The environment is in its free trial. To cancel the trial or buy the   |
|                                                                     | environment, use its environment page.                                 |
+---------------------------------------------------------------------+------------------------------------------------------------------------+
| **This subscription has ended.**                                    | The subscription is canceled.                                          |
+---------------------------------------------------------------------+------------------------------------------------------------------------+
| **This subscription has expired.**                                  | The first payment was never confirmed, so the subscription never       |
|                                                                     | started.                                                               |
+---------------------------------------------------------------------+------------------------------------------------------------------------+
| **This subscription is not billed, so there is nothing to cancel.** | The subscription has no charges, for example, the **Open**             |
|                                                                     | subscription or the Professional Feed seat included with a Wazuh Cloud |
|                                                                     | environment.                                                           |
+---------------------------------------------------------------------+------------------------------------------------------------------------+
| **Nothing to do on this subscription.**                             | No action applies to the subscription in its current state.            |
+---------------------------------------------------------------------+------------------------------------------------------------------------+
