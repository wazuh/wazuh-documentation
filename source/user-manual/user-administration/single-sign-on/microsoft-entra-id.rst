.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Microsoft Entra ID is a cloud-based identity and access management service by Microsoft. Learn about its administrator role.

Microsoft Entra ID
==================

`Microsoft Entra ID <https://portal.azure.com/>`_ is a cloud-based identity and access management service by Microsoft. It provides single sign-on, multifactor authentication, and access to internal and cloud developed applications. In this guide, we integrate the Microsoft Entra ID IdP to authenticate users into the Wazuh platform.

Learn how to create administrator and read-only roles on Microsoft Entra ID and map them with Wazuh in the sections below.

.. contents::
   :local:
   :depth: 1
   :backlinks: none

Set up Microsoft Entra ID single sign-on with administrator role
----------------------------------------------------------------

Follow these steps to give Microsoft Entra ID users the administrator role in Wazuh:

#. :ref:`configuration_entra_id_admin`
#. :ref:`indexer_configuration_entra_id_admin`
#. :ref:`dashboard_configuration_entra_id_admin`

.. note::

   Request a Microsoft Entra ID free trial if you don't have a paid license.

.. _configuration_entra_id_admin:

Microsoft Entra ID configuration
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

#. Go to `Microsoft Azure Portal <https://portal.azure.com/>`__, sign up or sign in if you already have an Azure Portal account.

#. Create an app in **Microsoft Entra ID**:

   #. Go to **Microsoft Entra ID** > **Enterprise applications** > **New application** and **create your own application**:

   #. Select **Integrate any other application you don't find in the gallery**. Give a name to your application and click **Add**. In our case, we name this application ``wazuh-sso``.

      .. thumbnail:: /images/single-sign-on/azure-active-directory/01-create-app-own-application.png
         :title: Create an app in Microsoft Entra ID
         :alt: Create an app in Microsoft Entra ID | Microsoft Entra ID Create your own application pane with the app name and non-gallery option
         :align: center
         :width: 80%

#. Create a role for your application.

   #. Go back to **Microsoft Entra ID** and click **App registrations**:

      .. thumbnail:: /images/single-sign-on/azure-active-directory/02-app-registrations-page.png
         :title: Click on App registrations
         :alt: Microsoft Entra ID App registrations page listing the wazuh-sso application.
         :align: center
         :width: 80%

   #. Select your new app under **All applications** and click **App roles** > **Create app role**.

      .. thumbnail:: /images/single-sign-on/azure-active-directory/03-app-roles-create-app-role.png
         :title: Select your new app
         :alt: Select your new app | Microsoft Entra ID app, App roles page with the Create app role button
         :align: center
         :width: 80%

   #. Add the following details to your app role:

      -  **Display name**: This can be any value that you want. In our case this is ``Wazuh_role``.
      -  **Allowed member types**: Select ``Users/Groups``.
      -  **Value**: defines the name of the role. In this case ``Wazuh_role``, which will be the backend role for Wazuh role mapping.
      -  **Description**: This can be any value that you want. In our case this is ``Wazuh Admin Role``.
      -  **Do you want to enable this app role**: Click the checkmark to enable the role.

      .. thumbnail:: /images/single-sign-on/azure-active-directory/04-create-app-role-admin.png
         :title: Add a new role to your application's Manifest
         :alt: Add a new role to your application's Manifest | Microsoft Entra ID Create app role pane with the Wazuh admin role name, value and Apply button
         :align: center
         :width: 80%

   #. Click **Apply** to save the changes and proceed to the next step.

#. Assign a user to the app.

   #. In **Microsoft Entra ID**, go to **Enterprise applications** and select your application. Click **Assign users and groups**, or **Users and Groups** in the left panel:

      .. thumbnail:: /images/single-sign-on/azure-active-directory/05-users-and-groups-add-user.png
         :title: Assign a user to the app
         :alt: Assign a user to the app | Microsoft Entra ID enterprise application, Users and groups page with the Add user/group button
         :align: center
         :width: 80%

   #. Go to **Add user/group**, assign a **user** and select the role we created in **App roles**. Click **Assign** to save the configuration.

      .. thumbnail:: /images/single-sign-on/azure-active-directory/06-add-assignment-admin-role.png
         :title: Click on Add user/group
         :alt: Click on Add user/group | Microsoft Entra ID Add Assignment page with the Wazuh admin role selected and the Assign button
         :align: center
         :width: 80%

#. Configure Single sign-on.

   #. Go to **Enterprise applications**, select your application and then click **Set up single sign on** > **SAML**

      .. thumbnail:: /images/single-sign-on/azure-active-directory/07-enterprise-app-overview-sso.png
         :title: Configure Single sign-on
         :alt: Microsoft Entra ID wazuh-sso enterprise application Overview with the Set up single sign on card highlighted.
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/azure-active-directory/08-single-sign-on-saml-method.png
         :title: Set up single sign-on > SAML
         :alt: Set up single sign-on > SAML | Microsoft Entra ID Single sign-on page with the SAML method selected
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/azure-active-directory/09-saml-sign-on-basic-config.png
         :title: Set up single sign-on > SAML
         :alt: Set up single sign-on > SAML | Microsoft Entra ID SAML-based sign-on page, Basic SAML Configuration and Attributes & Claims sections
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/azure-active-directory/10-saml-certificates-set-up-section.png
         :title: Set up single sign-on > SAML
         :alt: Microsoft Entra ID wazuh-sso SAML-based Sign-on page with the SAML certificates, the login and identifier URLs, and the Test section.
         :align: center
         :width: 80%

   #. In option 1, under **Basic SAML Configuration**, click **edit**. Set ``wazuh-saml`` as **Identifier (Entity ID)**, ``https://<WAZUH_DASHBOARD_URL>/_opendistro/_security/saml/acs`` as **Reply URL (Assertion Consumer Service URL)**, and ``https://<WAZUH_DASHBOARD_URL>`` as **Sign on URL (Optional)**. Replace ``<WAZUH_DASHBOARD_URL>`` with the corresponding value. Save and proceed to the next step.

      .. thumbnail:: /images/single-sign-on/azure-active-directory/11-basic-saml-configuration-edited.png
         :title: Click edit and set wazuh-saml
         :alt: Click edit and set wazuh-saml | Microsoft Entra ID Basic SAML Configuration edited with the wazuh-saml identifier
         :align: center
         :width: 80%

   #. In option 2 under **Attributes & Claims**, click **edit** and select **Add new claim**. Select **Roles** as the name and **user.assignedroles** as **Source attribute**. This claim will be mapped with ``roles_key`` on the Wazuh indexer configuration.

      .. thumbnail:: /images/single-sign-on/azure-active-directory/12-manage-claim-roles.png
         :title: Click edit and select Add new claim
         :alt: Click edit and select Add new claim | Microsoft Entra ID Manage claim page with the Roles claim and the user.assignedroles source attribute
         :align: center
         :width: 80%

#. Note the necessary parameters.

   In the **Enterprise applications** menu, select your application and then click **Single sign-on**. Note some parameters that will be used in the Wazuh indexer configuration.

   -  In option 3 **SAML Certificate**, the **App Federation Metadata Url** will be the ``idp.metadata_url`` in the Wazuh indexer configuration file.
   -  In option 4 **Set up <YOUR APPLICATION>**, the **Microsoft Entra ID Identifier** will be our ``idp.entity_id``.

.. _indexer_configuration_entra_id_admin:

Wazuh indexer configuration
^^^^^^^^^^^^^^^^^^^^^^^^^^^

Run these steps on one Wazuh indexer node. The ``securityadmin`` script loads the changes on every node.

#. Back up the Wazuh indexer security configuration files, then export the configuration that the Wazuh indexer is using. The export overwrites these files with the active configuration, including changes made in the Wazuh dashboard:

   .. code-block:: console

      # cp -a /etc/wazuh-indexer/wazuh-indexer-security /root/opensearch-security-backup-$(date +%Y%m%d%H%M%S)
      # /usr/share/wazuh-indexer/bin/indexer-security-init.sh --options "-backup /etc/wazuh-indexer/wazuh-indexer-security -icl -nhnv"

#. Generate a 64-character long random key using the following command.

   .. code-block:: console

      # openssl rand -hex 32

   The output will be used as the ``exchange_key`` in the ``/etc/wazuh-indexer/wazuh-indexer-security/config.yml`` file.

#. Edit the ``/etc/wazuh-indexer/wazuh-indexer-security/config.yml`` file and change the following values:

   -  Set the ``order`` in ``basic_internal_auth_domain`` to ``0``, and ``challenge`` flag to ``false``.
   -  Include a ``saml_auth_domain`` configuration under the ``authc`` section similar to the following:

   .. code-block:: yaml
      :emphasize-lines: 7,10,22,23,25,26,27,28

          authc:
            # ... other existing auth domains ...
            basic_internal_auth_domain:
              description: "Authenticate via HTTP Basic against internal users database"
              http_enabled: true
              transport_enabled: true
              order: 0
              http_authenticator:
                type: "basic"
                challenge: false
              authentication_backend:
                type: "intern"
            saml_auth_domain:
              http_enabled: true
              transport_enabled: false
              order: 1
              http_authenticator:
                type: saml
                challenge: true
                config:
                  idp:
                    metadata_url: https://login.microsoftonline.com/...
                    entity_id: https://sts.windows.net/...
                  sp:
                    entity_id: wazuh-saml
                  kibana_url: https://<WAZUH_DASHBOARD_URL>
                  roles_key: Roles
                  exchange_key: 'b1d6dd32753374557dcf92e241.......'
              authentication_backend:
                type: noop

   Change the following parameters to their corresponding value:

   -  ``idp.metadata_url``
   -  ``idp.entity_id``
   -  ``sp.entity_id``
   -  ``kibana_url``
   -  ``roles_key``
   -  ``exchange_key``

#. Run the ``securityadmin`` script to load the configuration changes made in the ``config.yml`` file.

   .. code-block:: console

      # export JAVA_HOME=/usr/share/wazuh-indexer/jdk/ && bash /usr/share/wazuh-indexer/plugins/wazuh-indexer-security/tools/securityadmin.sh -f /etc/wazuh-indexer/wazuh-indexer-security/config.yml -icl -key /etc/wazuh-indexer/certs/admin-key.pem -cert /etc/wazuh-indexer/certs/admin.pem -cacert /etc/wazuh-indexer/certs/root-ca.pem -h localhost -nhnv

   The ``-h`` flag sets the address of the Wazuh indexer node. On an all-in-one deployment, the Wazuh indexer listens on ``127.0.0.1``, so keep ``localhost``. On a distributed deployment, replace ``localhost`` with the ``network.host`` value in ``/etc/wazuh-indexer/opensearch.yml``.

   The command output must be similar to the following:

   .. code-block:: console
      :class: output

      Security Admin v7
      Will connect to localhost:9200 ... done
      Connected as "CN=admin,OU=Wazuh,O=Wazuh,L=California,C=US"
      OpenSearch Version: 3.6.0
      Contacting opensearch cluster 'opensearch' and wait for YELLOW clusterstate ...
      Clustername: wazuh-cluster
      Clusterstate: GREEN
      Number of nodes: 1
      Number of data nodes: 1
      .opendistro_security index already exists, so we do not need to create one.
      Populate config from /home/wazuh
      Will update '/config' with /etc/wazuh-indexer/wazuh-indexer-security/config.yml
         SUCC: Configuration for 'config' created or updated
      SUCC: Expected 1 config types for node {"updated_config_types":["config"],"updated_config_size":1,"message":null} is 1 (["config"]) due to: null
      Done with success

#. Edit the ``/etc/wazuh-indexer/wazuh-indexer-security/roles_mapping.yml`` file and change the following values:

   Configure the ``roles_mapping.yml`` file to map the Microsoft Entra ID role to a Wazuh indexer role. In this example, it maps to the ``all_access`` role:

   .. code-block:: console
      :emphasize-lines: 7

      all_access:
        hosts: []
        users: []
        reserved: false
        hidden: false
        backend_roles:
        - "Wazuh_role"
        - "admin"
        and_backend_roles: []
        description: "Maps admin to all_access"

#. Run the ``securityadmin`` script to load the configuration changes made in the ``roles_mapping.yml`` file.

   .. code-block:: console

      # export JAVA_HOME=/usr/share/wazuh-indexer/jdk/ && bash /usr/share/wazuh-indexer/plugins/wazuh-indexer-security/tools/securityadmin.sh -f /etc/wazuh-indexer/wazuh-indexer-security/roles_mapping.yml -icl -key /etc/wazuh-indexer/certs/admin-key.pem -cert /etc/wazuh-indexer/certs/admin.pem -cacert /etc/wazuh-indexer/certs/root-ca.pem -h localhost -nhnv

   The command output must be similar to the following:

   .. code-block:: console
      :class: output

      Security Admin v7
      Will connect to localhost:9200 ... done
      Connected as "CN=admin,OU=Wazuh,O=Wazuh,L=California,C=US"
      OpenSearch Version: 3.6.0
      Contacting opensearch cluster 'opensearch' and wait for YELLOW clusterstate ...
      Clustername: wazuh-cluster
      Clusterstate: GREEN
      Number of nodes: 1
      Number of data nodes: 1
      .opendistro_security index already exists, so we do not need to create one.
      Populate config from /home/wazuh-user
      Will update '/rolesmapping' with /etc/wazuh-indexer/wazuh-indexer-security/roles_mapping.yml
         SUCC: Configuration for 'rolesmapping' created or updated
      SUCC: Expected 1 config types for node {"updated_config_types":["rolesmapping"],"updated_config_size":1,"message":null} is 1 (["rolesmapping"]) due to: null
      Done with success

.. _dashboard_configuration_entra_id_admin:

Wazuh dashboard configuration
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

#. The ``run_as`` value is enabled by default, but verify that ``wazuh_core.hosts.default.run_as`` is set to ``true`` in the ``/etc/wazuh-dashboard/opensearch_dashboards.yml`` configuration file. Without it, the Wazuh manager API ignores the role mapping that you create next.

   .. code-block:: yaml
      :emphasize-lines: 6

      wazuh_core.hosts:
        default:
          url: https://localhost
          port: 55000
          username: wazuh-internal-client
          run_as: true
          ca: '/etc/wazuh-dashboard/certs/manager-ca.pem'

#. Click **☰** to open the menu, and go to **Server management** > **API access control** > **Roles mapping**.

   .. thumbnail:: /images/single-sign-on/azure-active-directory/13-wazuh-role-mapping-page.png
      :title: Wazuh role mapping
      :alt: Wazuh dashboard API access control, Roles mapping tab with the Create Role mapping button.
      :align: center
      :width: 80%

   #. Click **Create Role mapping** and complete the empty fields with the following parameters:

      -  **Role mapping name**: Assign a name to the role mapping.
      -  **Roles**: Select ``administrator``.
      -  **Custom rules**: Click **Add new rule** to expand this field.
      -  **Auth context field**: ``backend_roles``
      -  **Search operation**: ``FIND``
      -  **Value**: Assign the backend role from the Microsoft Entra ID configuration, in our case, this is ``Wazuh_role``.
      -  Click **Save role mapping** to save and map the backend role with Wazuh as *administrator*.

      .. thumbnail:: /images/single-sign-on/azure-active-directory/14-create-wazuh-role-mapping-admin.png
         :title: Create Wazuh role mapping
         :alt: Wazuh dashboard Create new role mapping panel with the SSO-ADMIN name, the administrator role, and a backend_roles FIND Wazuh_role rule.
         :align: center
         :width: 80%

#. Edit the Wazuh dashboard configuration file.

   Add these configurations to ``/etc/wazuh-dashboard/opensearch_dashboards.yml``. We recommend that you back up this file before you carry out the configuration.

   .. code-block:: console

      opensearch_security.auth.multiple_auth_enabled: true
      opensearch_security.auth.type: ["basicauth","saml"]
      server.xsrf.allowlist: ["/_opendistro/_security/saml/acs", "/_opendistro/_security/saml/logout", "/_opendistro/_security/saml/acs/idpinitiated"]

#. Restart the Wazuh dashboard service using this command:

   .. code-block:: console

      # systemctl restart wazuh-dashboard

#. Test the configuration.

   To test the configuration, go to your Wazuh dashboard URL, click **Log in with single sign-on**, and log in with your Microsoft account.

   To confirm the administrator role, go to **Server management** > **API access control** > **Roles mapping**. The page shows **Create Role mapping**.

Set up Microsoft Entra ID single sign-on with read-only role
------------------------------------------------------------

Follow these steps to give Microsoft Entra ID users the read-only role in Wazuh:

#. :ref:`configuration_entra_id_ro`
#. :ref:`indexer_configuration_entra_id_ro`
#. :ref:`dashboard_configuration_entra_id_ro`

.. note::

   Request a Microsoft Entra ID free trial if you don't have a paid license.

.. _configuration_entra_id_ro:

Microsoft Entra ID configuration
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

#. Go to `Microsoft Azure Portal <https://portal.azure.com/>`__, sign up or sign in if you already have an Azure Portal account.

#. Create an app in **Microsoft Entra ID**:

   #. Go to **Microsoft Entra ID** > **Enterprise applications** > **New application** and **create your own application**:

   #. Select **Integrate any other application you don't find in the gallery**. Give a name to your application and click **Add**. In our case, we name this application ``wazuh-sso``.

      .. thumbnail:: /images/single-sign-on/azure-active-directory/15-create-app-own-application-readonly.png
         :title: Create an app in Microsoft Entra ID
         :alt: Create an app in Microsoft Entra ID | Microsoft Entra ID Create your own application pane with the app name and non-gallery option
         :align: center
         :width: 80%

#. Create a role for your application.

   #. Go back to **Microsoft Entra ID** and click **App registrations**:

      .. thumbnail:: /images/single-sign-on/azure-active-directory/16-app-registrations-page-readonly.png
         :title: Click on App registrations
         :alt: Microsoft Entra ID App registrations page listing the wazuh-sso application.
         :align: center
         :width: 80%

   #. Select your new app under **All applications** and click **App roles** > **Create app role**.

      .. thumbnail:: /images/single-sign-on/azure-active-directory/03-app-roles-create-app-role.png
         :title: Select your new app
         :alt: Select your new app | Microsoft Entra ID app, App roles page with the Create app role button
         :align: center
         :width: 80%

   #. Add the following details to your app role:

      -  **Display name**: This can be any value that you want. In our case this is ``Wazuh Read Only Role``.
      -  **Allowed member types**: Select ``Users/Groups``.
      -  **Value**: defines the name of the role. In this case ``wazuh-readonly``, which will be the backend role for Wazuh role mapping.
      -  **Description**: This can be any value that you want. In our case this is ``Wazuh Read Only Role``.
      -  **Do you want to enable this app role**: Click the checkmark to enable the role.

      .. thumbnail:: /images/single-sign-on/azure-active-directory/17-create-app-role-readonly.png
         :title: Create app role
         :alt: Create app role | Microsoft Entra ID app, App roles page with the Create app role pane for the Wazuh read-only role
         :align: center
         :width: 80%

   #. Click **Apply** to save the changes and proceed to the next step.

#. Assign a user to the app.

   #. In **Microsoft Entra ID**, go to **Enterprise applications** and select your application. Click **Assign users and groups**, or **Users and Groups** in the left panel:

      .. thumbnail:: /images/single-sign-on/azure-active-directory/18-users-and-groups-add-user-readonly.png
         :title: Assign a user to the app
         :alt: Assign a user to the app | Microsoft Entra ID enterprise application, Users and groups page with the Add user/group button
         :align: center
         :width: 80%

   #. Go to **Add user/group**, assign a **user** and select the role we created in **App roles**. Click **Assign** to save the configuration.

      .. thumbnail:: /images/single-sign-on/azure-active-directory/19-add-assignment-readonly-role.png
         :title: Click on Add user/group
         :alt: Click on Add user/group | Microsoft Entra ID Add Assignment page with the Wazuh read-only role selected and the Assign button
         :align: center
         :width: 80%

#. Configure Single sign-on.

   #. Go to **Enterprise applications**, select your application and then click **Set up single sign on** > **SAML**

      .. thumbnail:: /images/single-sign-on/azure-active-directory/20-enterprise-app-overview-sso-readonly.png
         :title: Configure Single sign-on
         :alt: Configure Single sign-on | Microsoft Entra ID enterprise application Overview with the Set up single sign on tile
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/azure-active-directory/21-single-sign-on-saml-method-readonly.png
         :title: Set up single sign-on > SAML
         :alt: Set up single sign-on > SAML | Microsoft Entra ID Single sign-on page with the SAML method selected
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/azure-active-directory/22-saml-sign-on-basic-config-readonly.png
         :title: Set up single sign-on > SAML
         :alt: Set up single sign-on > SAML | Microsoft Entra ID SAML-based sign-on page, Basic SAML Configuration and Attributes & Claims sections
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/azure-active-directory/23-saml-certificates-set-up-readonly.png
         :title: Set up single sign-on > SAML
         :alt: Microsoft Entra ID wazuh-sso SAML-based Sign-on page with the token signing certificate and the login, identifier, and logout URLs.
         :align: center
         :width: 80%

   #. In option 1, under **Basic SAML Configuration**, click **edit**. Set ``wazuh-saml`` as **Identifier (Entity ID)**, ``https://<WAZUH_DASHBOARD_URL>/_opendistro/_security/saml/acs`` as **Reply URL (Assertion Consumer Service URL)**, and ``https://<WAZUH_DASHBOARD_URL>`` as **Sign on URL (Optional)**. Replace ``<WAZUH_DASHBOARD_URL>`` with the corresponding value. Save and proceed to the next step.

      .. thumbnail:: /images/single-sign-on/azure-active-directory/11-basic-saml-configuration-edited.png
         :title: Click edit and set wazuh-saml
         :alt: Click edit and set wazuh-saml | Microsoft Entra ID Basic SAML Configuration edited with the wazuh-saml identifier
         :align: center
         :width: 80%

   #. In option 2 under **Attributes & Claims**, click **edit** and select **Add new claim**. Select **Roles** as the name and **user.assignedroles** as **Source attribute**. This claim will be mapped with ``roles_key`` on the Wazuh indexer configuration.

      .. thumbnail:: /images/single-sign-on/azure-active-directory/12-manage-claim-roles.png
         :title: Click edit and select Add new claim
         :alt: Click edit and select Add new claim | Microsoft Entra ID Manage claim page with the Roles claim and the user.assignedroles source attribute
         :align: center
         :width: 80%

#. Note the necessary parameters.

   In the **Enterprise applications** menu, select your application and then click **Single sign-on**. Note some parameters that will be used in the Wazuh indexer configuration.

   -  In option 3 **SAML Certificate**, the **App Federation Metadata Url** will be the ``idp.metadata_url`` in the Wazuh indexer configuration file.
   -  In option 4 **Set up <YOUR APPLICATION>**, the **Microsoft Entra ID Identifier** will be our ``idp.entity_id``.

.. _indexer_configuration_entra_id_ro:

Wazuh indexer configuration
^^^^^^^^^^^^^^^^^^^^^^^^^^^

Run these steps on one Wazuh indexer node. The ``securityadmin`` script loads the changes on every node.

#. Back up the Wazuh indexer security configuration files, then export the configuration that the Wazuh indexer is using. The export overwrites these files with the active configuration, including changes made in the Wazuh dashboard:

   .. code-block:: console

      # cp -a /etc/wazuh-indexer/wazuh-indexer-security /root/opensearch-security-backup-$(date +%Y%m%d%H%M%S)
      # /usr/share/wazuh-indexer/bin/indexer-security-init.sh --options "-backup /etc/wazuh-indexer/wazuh-indexer-security -icl -nhnv"

#. Generate a 64-character long random key using the following command.

   .. code-block:: console

      # openssl rand -hex 32

   The output will be used as the ``exchange_key`` in the ``/etc/wazuh-indexer/wazuh-indexer-security/config.yml`` file.

#. Edit the ``/etc/wazuh-indexer/wazuh-indexer-security/config.yml`` file and change the following values:

   -  Set the ``order`` in ``basic_internal_auth_domain`` to ``0``, and ``challenge`` flag to ``false``.
   -  Include a ``saml_auth_domain`` configuration under the ``authc`` section similar to the following:

   .. code-block:: yaml
      :emphasize-lines: 7,10,22,23,25,26,27,28

          authc:
            # ... other existing auth domains ...
            basic_internal_auth_domain:
              description: "Authenticate via HTTP Basic against internal users database"
              http_enabled: true
              transport_enabled: true
              order: 0
              http_authenticator:
                type: "basic"
                challenge: false
              authentication_backend:
                type: "intern"
            saml_auth_domain:
              http_enabled: true
              transport_enabled: false
              order: 1
              http_authenticator:
                type: saml
                challenge: true
                config:
                  idp:
                    metadata_url: https://login.microsoftonline.com/...
                    entity_id: https://sts.windows.net/...
                  sp:
                    entity_id: wazuh-saml
                  kibana_url: https://<WAZUH_DASHBOARD_URL>
                  roles_key: Roles
                  exchange_key: 'b1d6dd32753374557dcf92e241.......'
              authentication_backend:
                type: noop

   Change the following parameters to their corresponding value:

   -  ``idp.metadata_url``
   -  ``idp.entity_id``
   -  ``sp.entity_id``
   -  ``kibana_url``
   -  ``roles_key``
   -  ``exchange_key``

#. Run the ``securityadmin`` script to load the configuration changes made in the ``config.yml`` file.

   .. code-block:: console

      # export JAVA_HOME=/usr/share/wazuh-indexer/jdk/ && bash /usr/share/wazuh-indexer/plugins/wazuh-indexer-security/tools/securityadmin.sh -f /etc/wazuh-indexer/wazuh-indexer-security/config.yml -icl -key /etc/wazuh-indexer/certs/admin-key.pem -cert /etc/wazuh-indexer/certs/admin.pem -cacert /etc/wazuh-indexer/certs/root-ca.pem -h localhost -nhnv

   The ``-h`` flag sets the address of the Wazuh indexer node. On an all-in-one deployment, the Wazuh indexer listens on ``127.0.0.1``, so keep ``localhost``. On a distributed deployment, replace ``localhost`` with the ``network.host`` value in ``/etc/wazuh-indexer/opensearch.yml``.

   The command output must be similar to the following:

   .. code-block:: console
      :class: output

      Security Admin v7
      Will connect to localhost:9200 ... done
      Connected as "CN=admin,OU=Wazuh,O=Wazuh,L=California,C=US"
      OpenSearch Version: 3.6.0
      Contacting opensearch cluster 'opensearch' and wait for YELLOW clusterstate ...
      Clustername: wazuh-cluster
      Clusterstate: GREEN
      Number of nodes: 1
      Number of data nodes: 1
      .opendistro_security index already exists, so we do not need to create one.
      Populate config from /home/wazuh-user
      Will update '/config' with /etc/wazuh-indexer/wazuh-indexer-security/config.yml
         SUCC: Configuration for 'config' created or updated
      SUCC: Expected 1 config types for node {"updated_config_types":["config"],"updated_config_size":1,"message":null} is 1 (["config"]) due to: null
      Done with success

.. _dashboard_configuration_entra_id_ro:

Wazuh dashboard configuration
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

#. Create a new role mapping for the backend role.

   Follow these steps to create a new role mapping, and grant read-only permissions to the backend role.

   #. Log into the Wazuh dashboard as administrator.
   #. Click **☰** to open the menu, and go to **Indexer management** > **Users and data access** > **Roles**.
   #. Click **Create role**, complete the empty fields with the following parameters, and then click **Create** to complete the task.

      -  **Name**: Assign a name to the role.
      -  **Cluster permissions**: ``cluster_composite_ops_ro``
      -  **Index**: ``*``
      -  **Index permissions**: ``read``

   #. Select the newly created role.
   #. Select the **Mapped users** tab and click **Manage mapping**.
   #. Under **Backend roles**, add the value attribute of the app role you created in Microsoft Entra ID and click **Map** to confirm the action. In our case, the backend role is ``wazuh-readonly``.

#. The ``run_as`` value is enabled by default, but verify that ``wazuh_core.hosts.default.run_as`` **is set to** ``true`` in the ``/etc/wazuh-dashboard/opensearch_dashboards.yml`` configuration file. Without it, the Wazuh manager API ignores the role mapping that you create next.

   .. code-block:: yaml
      :emphasize-lines: 6

      wazuh_core.hosts:
        default:
          url: https://localhost
          port: 55000
          username: wazuh-internal-client
          run_as: true
          ca: '/etc/wazuh-dashboard/certs/manager-ca.pem'

   #. Click **☰** to open the menu, and go to **Server management** > **API access control** > **Roles mapping**.

      .. thumbnail:: /images/single-sign-on/azure-active-directory/13-wazuh-role-mapping-page.png
         :title: Wazuh role mapping
         :alt: Wazuh dashboard API access control, Roles mapping tab with the Create Role mapping button.
         :align: center
         :width: 80%

   #. Click **Create Role mapping** and complete the empty fields with the following parameters:

      -  **Role mapping name**: Assign a name to the role mapping.
      -  **Roles**: Select ``readonly``.
      -  **Custom rules**: Click **Add new rule** to expand this field.
      -  **Auth context field**: ``backend_roles``
      -  **Search operation**: ``FIND``
      -  **Value**: Assign the value attribute of the app role you created in Microsoft Entra ID, in our case, this is ``wazuh-readonly``.
      -  Click **Save role mapping** to save and map the backend role with Wazuh as *read-only*.

      .. thumbnail:: /images/single-sign-on/azure-active-directory/24-create-wazuh-role-mapping-readonly.png
         :title: Create Wazuh role mapping
         :alt: Wazuh dashboard Create new role mapping panel with the SSO-READONLY name, the readonly role, and a backend_roles FIND wazuh-readonly rule.
         :align: center
         :width: 80%

#. Edit the Wazuh dashboard configuration file.

   Add these configurations to ``/etc/wazuh-dashboard/opensearch_dashboards.yml``. We recommend that you back up this file before you carry out the configuration.

   .. code-block:: console

      opensearch_security.auth.multiple_auth_enabled: true
      opensearch_security.auth.type: ["basicauth","saml"]
      server.xsrf.allowlist: ["/_opendistro/_security/saml/acs", "/_opendistro/_security/saml/logout", "/_opendistro/_security/saml/acs/idpinitiated"]

#. Restart the Wazuh dashboard service using this command:

   .. code-block:: console

      # systemctl restart wazuh-dashboard

#. Test the configuration.

   To test the configuration, go to your Wazuh dashboard URL, click **Log in with single sign-on**, and log in with your Microsoft account.

   To confirm the read-only role, go to **Agents management** > **Summary**. The page lists the agents, and **Deploy new agent** is unavailable.
