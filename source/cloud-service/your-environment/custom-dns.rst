.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Use your own domain name to open the Wazuh dashboard of your Wazuh Cloud environment by creating a custom DNS in Wazuh Console.

Custom DNS
==========

By default, you open the Wazuh dashboard at a ``cloud.wazuh.com`` address. You can use your own domain instead.

You need the **Editor** role, and the environment must be **Active**.

.. note::

   Your environment remains accessible through its default URL after you configure a custom domain.

Certificate requirements
------------------------

You need a TLS certificate for your domain, in PEM format:

-  **Certificate**: signed with SHA-2, with an RSA key of 2048 bits or more, and your domain in the Common Name (CN) or Subject Alternative Name (SAN). If it uses Extended Key Usage, it must include TLS Web Server Authentication.

-  **Private key**: matches the certificate and has no passphrase.

-  **Certificate chain**: all intermediate certificates, signed by a trusted certificate authority.

Creating a custom DNS
---------------------

#. In the sidebar, under **Wazuh Cloud**, select **Environments** and open the details page of the environment.

#. On the **Custom DNS** card, select **Create Custom DNS**.

#. Enter your domain in **Custom domain name**, in lowercase, for example ``wazuh.example.com``.

   Paste the **Certificate**, **Private key**, and **Certificate chain**. Select **Allow wildcard domain** if you use a wildcard certificate.

   .. thumbnail:: /images/cloud-service/create-custom-dns-dialog.png
      :title: Create Custom DNS dialog
      :alt: Create Custom DNS dialog with the domain name, certificate, private key, and certificate chain fields.
      :align: center
      :width: 80%

#. Select **Save Custom DNS**.

   If the certificate doesn't meet the requirements, you get an error.

   The **Custom DNS** card then shows your domain and when the certificate expires.

#. In your DNS provider, create a ``CNAME`` record that points your custom domain name to the default host name of your environment, ``<CLOUD_ID>.cloud.wazuh.com``.

#. Open your custom domain in a browser, for example ``https://wazuh.example.com``, and check that the Wazuh dashboard login page loads without a certificate warning.

Updating a custom DNS
---------------------

Update it to replace a certificate or change the domain.

#. On the **Custom DNS** card, open the options menu of the configuration and select **Edit**.

#. In the **Update Custom DNS** dialog, change the fields.

#. Select **Save Custom DNS**.

Deleting a custom DNS
---------------------

#. On the **Custom DNS** card, open the options menu of the configuration and select **Delete**.

#. Confirm the deletion.

After you delete the configuration, the custom domain stops reaching your environment. Remove the ``CNAME`` record from your DNS provider.
