.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Review and download the invoices issued to your organization in Wazuh Console.

Invoices
========

The **Invoices** page lists all invoices of your organization.

You need the **Editor** role to open this page.

Viewing your invoices
---------------------

#. In the sidebar, under **Billing**, select **Invoices**.

   .. thumbnail:: /images/cloud-service/invoices-page.jpg
      :title: Invoices page
      :alt: Invoices page, which shows No invoices found when the organization has no invoices.
      :align: center
      :width: 80%

Invoice statuses
^^^^^^^^^^^^^^^^

+----------------------+-----------------------------------------------------------------+
| **Status**           | **Description**                                                 |
+======================+=================================================================+
| **Draft**            | The invoice is being prepared and isn't final yet.              |
+----------------------+-----------------------------------------------------------------+
| **Awaiting payment** | The invoice is issued and waiting to be paid.                   |
+----------------------+-----------------------------------------------------------------+
| **Overdue**          | The invoice is waiting to be paid, and its due date has passed. |
+----------------------+-----------------------------------------------------------------+
| **Paid**             | The invoice is paid.                                            |
+----------------------+-----------------------------------------------------------------+
| **Written off**      | The invoice is considered uncollectible.                        |
+----------------------+-----------------------------------------------------------------+
| **Voided**           | The invoice is canceled and isn't payable.                      |
+----------------------+-----------------------------------------------------------------+

To pay an overdue amount, see :doc:`Subscriptions </cloud-service/account-billing/subscriptions>`.

Downloading an invoice
----------------------

#. In the sidebar, under **Billing**, select **Invoices**.

#. Select the download icon of the invoice.

The invoice downloads as a PDF.
