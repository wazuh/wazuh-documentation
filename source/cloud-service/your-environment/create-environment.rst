.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Create a paid Wazuh Cloud environment in Wazuh Console and learn about the Environments page.

Create an environment
=====================

A paid environment runs with the settings and support plan you choose, billed monthly or yearly. To try Wazuh Cloud at no cost first, see :doc:`Starting a trial </cloud-service/getting-started/start-trial>`.

You need the **Editor** role to create an environment.

.. _cloud_create_environment_creating_a_paid_environment:

Creating a paid environment
---------------------------

#. In the sidebar, under **Wazuh Cloud**, select **Create Environment**.

   The **Create Cloud Environment** dialog opens.

#. Enter a name and select a **Region**. You can't change the region later.

#. Choose the size settings and the **Support Plan**.

   Wazuh Console suggests values for three settings. It works out **EPS** from your number of agents, and **Indexed Data Capacity** from EPS and **Indexed Data Retention**. **Archive Data Retention** is always suggested at 12 months. You can set EPS and Indexed Data Capacity below the suggestion, but not below half of it. See :doc:`Settings </cloud-service/your-environment/settings>` for what each setting means and the values you can choose.

#. Optionally, enter a **Discount code** and select **Validate**.

#. Select **Monthly** or **Yearly**.

#. Select the checkbox to accept the `terms and conditions <https://wazuh.com/legal-resources/>`__ of the Wazuh Cloud services.

#. Select **Continue to payment**.

#. Select a saved card, or add a new one.

#. Select **Confirm purchase**.

#. When the dialog shows **Environment ready**, select **Go to environment**. If you close the dialog, Wazuh keeps creating the environment.

To manage your saved cards, see :doc:`Payment methods </cloud-service/account-billing/payment-methods>`.

.. note::

   If the payment goes through but the environment can't be created, the **Environments** page shows a message. Your subscription stays active, so you don't need to pay again. Wazuh keeps retrying and the Wazuh team is notified. If you prefer not to wait, or if the message says retries have stopped, write to `cs@wazuh.com <mailto:cs@wazuh.com>`__.

.. thumbnail:: /images/cloud-service/create-cloud-environment-dialog.jpg
   :title: Create Cloud Environment dialog
   :alt: Create Cloud Environment dialog with the name, region, settings, discount code, and pricing options.
   :align: center
   :width: 80%

Prefilled links from Wazuh sales
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The Wazuh sales team can send you a link that opens **Create Cloud Environment** with the settings filled in. Review them before you continue.

The Environments page
---------------------

In the sidebar, select **Environments** to see all your environments.

Use the icons at the top to switch between cards and a table. Select **Hide terminated and cancelled environments** to hide old ones.

Each card shows the status, version, region, and settings of an environment.

**Open XDR** opens the Wazuh dashboard. **See detail** opens the details page. **Buy** turns a trial into a paid environment.

.. thumbnail:: /images/cloud-service/environments-page.jpg
   :title: Environments page
   :alt: Environments page showing the card of an environment with its status, settings, and the Open XDR and Buy buttons.
   :align: center
   :width: 80%

Options menu
^^^^^^^^^^^^

The options menu (**⋮**) lists what you can do with an active environment. Viewers see fewer options. On a canceled paid environment, **Resume subscription** undoes the cancellation and **Delete** removes it before the end of the billing period.

.. thumbnail:: /images/cloud-service/environment-options-menu.png
   :title: Environment options menu
   :alt: Options menu of a trial environment card with See credentials, Edit trial, and Cancel.
   :align: center
   :width: 80%
