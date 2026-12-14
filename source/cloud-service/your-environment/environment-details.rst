.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn about the environment details page, the Manage menu, the environment statuses, and the suspension of an environment for non-payment.

Environment details
===================

The details page shows how to reach an environment, its settings, its usage, and its events.

To open the details page:

#. In the sidebar, under **Wazuh Cloud**, select **Environments**.

#. Select **See detail** on the environment.

**See credentials** shows the default Wazuh dashboard login. See :doc:`Accessing the Wazuh dashboard </cloud-service/getting-started/access-wazuh-wui>`.

**Manage** opens the actions menu. **Open XDR** opens the Wazuh dashboard. On the **Information** card, select the copy icon next to the **ID** to copy it. Wazuh support asks for this ID when you open a ticket.

.. thumbnail:: /images/cloud-service/environment-details-page.jpg
   :title: Environment details page
   :alt: Environment details page with the Information and Settings cards and the usage metrics.
   :align: center
   :width: 80%

Manage menu
-----------

You need the **Editor** role. The items depend on whether the environment is a trial. **Cancel trial** cancels the trial and deletes its environment right away.

.. thumbnail:: /images/cloud-service/environment-manage-menu.jpg
   :title: Manage menu
   :alt: Manage menu of a trial environment with Edit name, Edit trial, Disable AI Report, Request assistance, and Cancel Trial.
   :align: center
   :width: 80%

Environment statuses
--------------------

The **Status** of an environment appears on the **Environments** page and on the **Information** card.

+-------------------------------+-----------------------------------------------------------------------+
| **Status**                    | **Meaning**                                                           |
+===============================+=======================================================================+
| **Pending**, **Provisioning** | The environment is being created.                                     |
+-------------------------------+-----------------------------------------------------------------------+
| **Configuring**               | The configuration of the environment is being applied.                |
+-------------------------------+-----------------------------------------------------------------------+
| **Active**                    | The environment is ready to use.                                      |
+-------------------------------+-----------------------------------------------------------------------+
| **Scaling**, **Configchange** | Changes to the environment, such as updated settings or a custom DNS, |
|                               | are being applied.                                                    |
+-------------------------------+-----------------------------------------------------------------------+
| **Maintenance**               | The environment is under maintenance. It is available again when      |
|                               | maintenance finishes.                                                 |
+-------------------------------+-----------------------------------------------------------------------+
| **Recovering**                | The environment is recovering from a problem.                         |
+-------------------------------+-----------------------------------------------------------------------+
| **Impaired**                  | The environment has a problem and might be unavailable.               |
+-------------------------------+-----------------------------------------------------------------------+
| **Suspended**                 | You can't access the environment. See                                 |
|                               | |cloud_ref_suspension_and_termination_for_non_p|.                     |
+-------------------------------+-----------------------------------------------------------------------+
| **Decommissioning**           | The environment is being removed.                                     |
+-------------------------------+-----------------------------------------------------------------------+
| **Terminated**                | The environment is removed and its data is permanently deleted.       |
+-------------------------------+-----------------------------------------------------------------------+
| **Cancelled**                 | The environment has stopped and isn't available. A canceled trial     |
|                               | stops right away, and a canceled paid environment stops at the end of |
|                               | its billing period.                                                   |
+-------------------------------+-----------------------------------------------------------------------+

A **Trial** pill marks a trial. A **Cancels** pill shows when a canceled environment stops.

.. _cloud_environment_details_suspension_and_termination_for_non_payment:

Suspension and termination for non-payment
------------------------------------------

If a payment fails, the environment is suspended for 7 days (monthly billing) or 14 days (yearly billing). If it's still unpaid after that, the environment and all its data are deleted.

Every member gets an email when the environment is suspended and when it's deleted.

To reactivate it, pay the amount due under **Billing** > **Subscriptions**. See :doc:`Invoices </cloud-service/account-billing/invoices>` and :doc:`Payment methods </cloud-service/account-billing/payment-methods>`.

If it's suspended for another reason, contact sales at `cs@wazuh.com <mailto:cs@wazuh.com>`__.

While a payment is due, you can't cancel the subscription or delete the environment. If you need more time to pay, contact Wazuh sales.


.. |cloud_ref_suspension_and_termination_for_non_p| replace:: :ref:`Suspension and termination for non-payment <cloud_environment_details_suspension_and_termination_for_non_payment>`
