.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Add, delete, and choose the default payment method of your organization in Wazuh Console.

Payment methods
===============

Your organization pays with a credit or debit card.

Prices are in US dollars. Stripe processes payments and stores your card details. Charges show as "Wazuh Inc." on your statement.

You need the **Editor** role.

Viewing your payment methods
----------------------------

#. In the sidebar, under **Billing**, select **Subscriptions**.

#. Select the **Payment Methods** tab.

The tab lists your cards. Wazuh charges the **Default** card. An **Expired** card can't be charged.

.. thumbnail:: /images/cloud-service/payment-methods-tab.png
   :title: Payment Methods tab
   :alt: Payment Methods tab of the Subscriptions and Payments page with the New Payment Method button.
   :align: center
   :width: 80%

If you don't choose a default, the newest card is used.

Adding a payment method
-----------------------

#. In the sidebar, under **Billing**, select **Subscriptions**.

#. Select the **Payment Methods** tab.

#. Select **New Payment Method**.

#. Fill in the billing details and the card details. Enter **Country** as a two-letter code, such as US or ES. **State** is optional.

#. Select **Save**.

   .. thumbnail:: /images/cloud-service/new-payment-method-dialog.png
      :title: New Payment Method dialog
      :alt: New Payment Method dialog with the billing details and card number fields.
      :align: center
      :width: 80%

If your bank asks for extra verification, follow its steps.

You can also add a card when you buy something or pay an amount due.

Setting the default payment method
----------------------------------

#. In the sidebar, under **Billing**, select **Subscriptions**.

#. Select the **Payment Methods** tab.

#. Open the options menu of the card and select **Set as default**.

Deleting a payment method
-------------------------

Deleting a card can't be undone.

#. In the sidebar, under **Billing**, select **Subscriptions**.

#. Select the **Payment Methods** tab.

#. Open the options menu of the card and select **Delete**.

#. Select **Delete card**.

If you delete the default card, the newest remaining card becomes the default.

.. warning::

   Keep at least one valid card while your organization has active paid subscriptions. If a renewal payment fails, the subscription becomes past due. See :doc:`Subscriptions </cloud-service/account-billing/subscriptions>`.
