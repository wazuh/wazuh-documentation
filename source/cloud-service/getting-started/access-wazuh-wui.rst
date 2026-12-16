.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Open the Wazuh dashboard of your Wazuh Cloud environment, get its default credentials, and change the default password.

Accessing the Wazuh dashboard
=============================

Each Wazuh Cloud environment includes a Wazuh dashboard, the web interface where you monitor your endpoints, investigate findings, and configure Wazuh.

Opening the Wazuh dashboard
---------------------------

The environment must be **Active** to open its Wazuh dashboard.

#. Log in to `Wazuh Console <https://console.cloud.wazuh.com>`__.

#. In the sidebar, under **Wazuh Cloud**, select **Environments**.

#. Select **Open XDR** on the environment.

The Wazuh dashboard opens in a new browser tab.

You can also open the Wazuh dashboard directly at ``https://<CLOUD_ID>.cloud.wazuh.com``, where ``<CLOUD_ID>`` is the identifier of your environment. To use your own domain name, see :doc:`Custom DNS </cloud-service/your-environment/custom-dns>`.

Getting the default credentials
-------------------------------

Wazuh creates a default user with super user access for each environment. To see its credentials:

#. In the sidebar, under **Wazuh Cloud**, select **Environments**.

#. Open the environment and select **See credentials**.

#. In the **Default Credentials** window, copy the **Username** and **Password**.

#. Select **Close**.

Any member of your organization can see them.

.. note::

   Your Wazuh Console account doesn't give you access to the Wazuh dashboard. Log in to the Wazuh dashboard with the default credentials or with a Wazuh dashboard user you create. To use single sign-on (SSO) for the Wazuh dashboard, contact Wazuh support.

.. thumbnail:: /images/cloud-service/default-credentials-dialog.jpg
   :title: Default Credentials dialog
   :alt: Default Credentials dialog showing the username and a hidden password of the environment.
   :align: center
   :width: 80%

Changing the default password
-----------------------------

The default user has full access. Change its password the first time you log in.

#. Open the Wazuh dashboard and log in with the default credentials.

#. Select the user icon in the upper-right corner and select **Reset password**.

#. Enter the **Current password**, then enter and confirm the password you want to use.

#. Select **Reset**.

Also create a Wazuh dashboard user for each person, instead of sharing the default user. See :doc:`Authentication and authorization </cloud-service/your-environment/manage-auth>`.

Next steps
----------

Your environment is ready. :doc:`Enroll Wazuh agents </cloud-service/getting-started/enroll-agents>` on the endpoints you want to monitor.
