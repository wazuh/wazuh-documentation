.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: JumpCloud is a Unified Device and Identity Access Management platform. Learn more about it and the administrator role in this section of the Wazuh documentation.

JumpCloud
=========

`JumpCloud <https://jumpcloud.com/>`__ is a Unified Device and Identity Access Management platform that provides services such as Multi-Factor Authentication (MFA), Single Sign-On, password management and cloud directory. In this guide, we integrate the JumpCloud SSO to authenticate users into the Wazuh platform.

Learn how to create administrator and read-only roles on JumpCloud and map them with Wazuh in the sections below.

.. contents::
   :local:
   :depth: 1
   :backlinks: none

Set up JumpCloud single sign-on with administrator role
-------------------------------------------------------

Follow these steps to give JumpCloud users the administrator role in Wazuh:

#. :ref:`configuration_jumpcloud_admin`
#. :ref:`indexer_configuration_jumpcloud_admin`
#. :ref:`dashboard_configuration_jumpcloud_admin`

.. _configuration_jumpcloud_admin:

JumpCloud configuration
^^^^^^^^^^^^^^^^^^^^^^^

#. Create an account in JumpCloud. Request a free trial if you don't have a paid license.
#. Create a new user. To test, you can skip this step and use your JumpCloud ``admin`` user.

   #. Go to **User Management** and click **Users** > **+ Users** > **Manual User Creation**. Fill in the user information, activate the user, and click **Save user**.

      .. thumbnail:: /images/single-sign-on/jumpcloud/01-go-user-management-users.png
         :title: Go to User Management and click on Users
         :alt: Go to User Management and click on Users | JumpCloud Users page with the Users menu open and Manual User Creation highlighted
         :align: center
         :width: 80%

#. Create a new group and assign the user.

   #. Go to **User Management** > **User Groups** > **(+)** and give a name to the group. In our case, this is ``wazuh-admins``.

      .. thumbnail:: /images/single-sign-on/jumpcloud/02-user-groups-page.png
         :title: Go to User Management - User Groups
         :alt: Go to User Management - User Groups | JumpCloud admin console, User Management > User Groups page
         :align: center
         :width: 80%

      The group name will be used as the ``backend_roles`` for Wazuh role mapping.

   #. In the selected **User Groups**,  go to the **Users** tab, select the newly created user and click **Save Group**.

      .. thumbnail:: /images/single-sign-on/jumpcloud/03-users-tab-select-user.png
         :title: Go to the Users tab and select the newly created user
         :alt: Go to the Users tab and select the newly created user | JumpCloud user group, Users tab with the newly created user selected
         :align: center
         :width: 80%

#. Create a new app. Configure the SAML settings while you create the app.

   #. Under **Access**, go to **SSO Applications** > **Get Started** and select **Custom Application**.

      .. thumbnail:: /images/single-sign-on/jumpcloud/04-add-sso-application.png
         :title: Add new SSO application
         :alt: Add new SSO application | JumpCloud SSO Applications page with the Get Started button to add the first application
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/jumpcloud/05-select-custom-application.png
         :title: Select custom application
         :alt: Select custom application | JumpCloud Create New Application Integration page with the Custom Application tile highlighted
         :align: center
         :width: 80%

   #. Complete the **Create New Application Integration** page with the appropriate information.

      -  Click **Next** on the **Select Application** page.
      -  Check the **Manage Single Sign-On (SSO)** and **Configure SSO with SAML** options on the **Select Options** page. Click **Next** to proceed to the next step.
      -  Assign a **Display Label** to the application, and click the **Show this application in User Portal** checkbox on the **Enter General Info** page. Click **Save Application** to apply the settings.
      -  Click **Configure Application** on the **Review** page.

      .. thumbnail:: /images/single-sign-on/jumpcloud/06-custom-application-selected.png
         :title: Custom application selected
         :alt: Custom application selected | JumpCloud Create New Application Integration, Custom Application selected with the Next button
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/jumpcloud/07-configure-sso-options.png
         :title: Configure SSO options
         :alt: Configure SSO options | JumpCloud Select Options step with Manage Single Sign-On (SSO) and Configure SSO with SAML selected
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/jumpcloud/08-enter-general-info.png
         :title: Enter general info
         :alt: Enter general info | JumpCloud Create New Application Integration, Enter General Info step with the wazuh-sso display label
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/jumpcloud/09-confirm-application-integration.png
         :title: Confirm new application integration
         :alt: Confirm new application integration | JumpCloud Create New Application Integration, Review step with wazuh-sso added and Configure Application button
         :align: center
         :width: 80%

   #. Complete the SSO tab with the appropriate information.

      -  **IdP Entity ID**: ``wazuh`` (this will be the ``idp.entity_id`` in our Wazuh indexer configuration).
      -  **SP Entity ID**: ``wazuh-saml`` (this will be the ``sp.entity_id`` in our Wazuh indexer configuration).
      -  **ACS URL**: ``https://<WAZUH_DASHBOARD_URL>/_opendistro/_security/saml/acs``
      -  Check **Assertion** under **Sign.**
      -  Check **Declare Redirect Endpoint**.
      -  Check **include group attribute** and add **Roles** as the attribute. This will be used later in the Wazuh indexer configuration file.
      -  Leave the rest of the options as their default values and click **Save**.

      .. thumbnail:: /images/single-sign-on/jumpcloud/10-sso-tab-entity-ids-acs.png
         :title: Complete the SSO tab
         :alt: Complete the SSO tab | JumpCloud custom application, SSO tab with the IdP Entity ID, SP Entity ID, and ACS URL fields
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/jumpcloud/11-sso-tab-sign-assertion-group.png
         :title: Complete the SSO tab
         :alt: Complete the SSO tab | JumpCloud custom application, SSO tab with the Sign Assertion, Declare Redirect Endpoint, and group attribute options
         :align: center
         :width: 80%

   #. On the **User Groups** tab, select the **Group** created previously and click **Save**.

      .. thumbnail:: /images/single-sign-on/jumpcloud/12-user-groups-tab-select-group.png
         :title: On the User Groups tab, select the Group created previously
         :alt: On the User Groups tab, select the Group created previously | JumpCloud custom application, User Groups tab with the previously created group selected
         :align: center
         :width: 80%

#. Note the necessary parameters from the SAML settings of the new app.

   The parameters already obtained during the integration are:

   -  ``idp.entity_id``: ``wazuh``
   -  ``sp.entity_id``: ``wazuh-saml``
   -  ``roles_key``: ``Roles``
   -  ``backend_roles``: ``wazuh-admins``
   -  ``kibana_url``: ``https://<WAZUH_DASHBOARD_URL>``

   To obtain the remaining parameter, open the recently created application, go to the **SSO** tab and copy the Metadata URL.

   .. thumbnail:: /images/single-sign-on/jumpcloud/13-export-metadata.png
      :title: Go to the SSO tab and select Export Metadata
      :alt: Go to the SSO tab and select Export Metadata | JumpCloud SAML2.0 app, SSO tab with the Export Metadata and Copy Metadata URL buttons
      :align: center
      :width: 80%

.. _indexer_configuration_jumpcloud_admin:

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

   - Set the ``order`` in ``basic_internal_auth_domain`` to ``0``, and ``challenge`` flag to ``false``.

   - Include a ``saml_auth_domain`` configuration under the ``authc`` section similar to the following:

   .. code-block:: yaml
      :emphasize-lines: 7,10,22,23,25,26,27,28,29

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
                    metadata_url: 'https://sso.jumpcloud.com/saml2/metadata/.....'
                    entity_id: wazuh
                  sp:
                    entity_id: wazuh-saml
                    forceAuthn: true
                  kibana_url: https://<WAZUH_DASHBOARD_URL>
                  roles_key: Roles
                  exchange_key: 'b1d6dd32753374557dcf92e241.......'
              authentication_backend:
                type: noop

   Change the following parameters to their corresponding value:

      - ``idp.metadata_url``
      - ``idp.entity_id``
      - ``sp.entity_id``
      - ``kibana_url``
      - ``roles_key``
      - ``exchange_key``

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

#. Edit the ``/etc/wazuh-indexer/wazuh-indexer-security/roles_mapping.yml`` file and change the following values:

   Configure the ``roles_mapping.yml`` file to map the JumpCloud user group to the appropriate Wazuh indexer role. In our case, we map the ``wazuh-admins`` group to the ``all_access`` role:

   .. code-block:: console
      :emphasize-lines: 7

      all_access:
        hosts: []
        users: []
        reserved: false
        hidden: false
        backend_roles:
        - "wazuh-admins"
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

.. _dashboard_configuration_jumpcloud_admin:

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

      .. thumbnail:: /images/single-sign-on/jumpcloud/14-wazuh-role-mapping.png
         :title: Wazuh role mapping
         :alt: Wazuh dashboard API access control, Roles mapping tab with the Create Role mapping button.
         :align: center
         :width: 80%

   #. Click **Create Role mapping** and complete the empty fields with the following parameters:

      - **Role mapping name**: Assign a name to the role mapping.
      - **Roles**: Select ``administrator``.
      - **Custom rules**: Click **Add new rule** to expand this field.
      - **Auth context field:** ``backend_roles``
      - **Search operation:** ``FIND``
      - **Value:** Assign the name of the JumpCloud user group. In our case, this is ``wazuh-admins``.
      - Click **Save role mapping** to save and map the backend role with Wazuh as *administrator*.

      .. thumbnail:: /images/single-sign-on/jumpcloud/15-create-wazuh-role-mapping.png
         :title: Create Wazuh role mapping
         :alt: Wazuh dashboard Create new role mapping panel with the SSO-ADMIN name, the administrator role, and a backend_roles FIND wazuh-admins rule.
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

   To test the configuration, go to your Wazuh dashboard URL, click **Log in with single sign-on**, and log in with your JumpCloud account.

   To confirm the administrator role, go to **Server management** > **API access control** > **Roles mapping**. The page shows **Create Role mapping**.

Set up JumpCloud single sign-on with read-only role
---------------------------------------------------

Follow these steps to give JumpCloud users the read-only role in Wazuh:

#. :ref:`configuration_jumpcloud_ro`
#. :ref:`indexer_configuration_jumpcloud_ro`
#. :ref:`dashboard_configuration_jumpcloud_ro`

.. _configuration_jumpcloud_ro:

JumpCloud configuration
^^^^^^^^^^^^^^^^^^^^^^^

#. Create an account in JumpCloud. Request a free trial if you don't have a paid license.
#. Create a new user. To test, you can skip this step and use your JumpCloud ``admin`` user.

   #. Go to **User Management** and click **Users** > **+ Users** > **Manual User Creation**. Fill in the user information, activate the user, and click **Save user**.

      .. thumbnail:: /images/single-sign-on/jumpcloud/01-go-user-management-users.png
         :title: Go to User Management and click on Users
         :alt: Go to User Management and click on Users | JumpCloud Users page with the Users menu open and Manual User Creation highlighted
         :align: center
         :width: 80%

#. Create a new group and assign the user.

   #. Go to **User Management** > **User Groups** > **(+)** and give a name to the group. In our case, this is ``wazuh-readonly``.

      .. thumbnail:: /images/single-sign-on/jumpcloud/02-user-groups-page.png
         :title: Go to User Management - User Groups
         :alt: Go to User Management - User Groups | JumpCloud admin console, User Management > User Groups page
         :align: center
         :width: 80%

      The group name will be used as the ``backend_roles`` for Wazuh role mapping.

   #. In the selected **User Groups**,  go to the **Users** tab, select the newly created user and click **Save Group**.

      .. thumbnail:: /images/single-sign-on/jumpcloud/16-users-tab-select-user-read-only.png
         :title: Go to the Users tab and select the newly created user
         :alt: JumpCloud wazuh-readonly user group, Users tab with a member selected and the Save Group button.
         :align: center
         :width: 80%

#. Create a new app. Configure the SAML settings while you create the app.

   #. Under **Access**, go to **SSO Applications** > **Get Started** and select **Custom Application**.

      .. thumbnail:: /images/single-sign-on/jumpcloud/04-add-sso-application.png
         :title: Add new SSO application
         :alt: Add new SSO application | JumpCloud SSO Applications page with the Get Started button to add the first application
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/jumpcloud/05-select-custom-application.png
         :title: Select custom application
         :alt: Select custom application | JumpCloud Create New Application Integration page with the Custom Application tile highlighted
         :align: center
         :width: 80%

   #. Complete the **Create New Application Integration** page with the appropriate information.

      -  Click **Next** on the **Select Application** page.
      -  Check the **Manage Single Sign-On (SSO)** and **Configure SSO with SAML** options on the **Select Options** page. Click **Next** to proceed to the next step.
      -  Assign a **Display Label** to the application, and click the **Show this application in User Portal** checkbox on the **Enter General Info** page. Click **Save Application** to apply the settings.
      -  Click **Configure Application** on the **Review** page.

      .. thumbnail:: /images/single-sign-on/jumpcloud/06-custom-application-selected.png
         :title: Custom application selected
         :alt: Custom application selected | JumpCloud Create New Application Integration, Custom Application selected with the Next button
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/jumpcloud/07-configure-sso-options.png
         :title: Configure SSO options
         :alt: Configure SSO options | JumpCloud Select Options step with Manage Single Sign-On (SSO) and Configure SSO with SAML selected
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/jumpcloud/08-enter-general-info.png
         :title: Enter general info
         :alt: Enter general info | JumpCloud Create New Application Integration, Enter General Info step with the wazuh-sso display label
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/jumpcloud/09-confirm-application-integration.png
         :title: Confirm new application integration
         :alt: Confirm new application integration | JumpCloud Create New Application Integration, Review step with wazuh-sso added and Configure Application button
         :align: center
         :width: 80%

   #. Complete the SSO tab with the appropriate information.

      - **IdP Entity ID**: ``wazuh`` (this will be the ``idp.entity_id`` in our Wazuh indexer configuration).
      - **SP Entity ID**: ``wazuh-saml`` (this will be the ``sp.entity_id`` in our Wazuh indexer configuration).
      - **ACS URL**: ``https://<WAZUH_DASHBOARD_URL>/_opendistro/_security/saml/acs``
      - Check **Assertion** under **Sign.**
      - Check **Declare Redirect Endpoint**.
      - Check **include group attribute** and add **Roles** as the attribute. This will be used later in the Wazuh indexer configuration file.
      - Leave the rest of the options as their default values and click **Save**.

      .. thumbnail:: /images/single-sign-on/jumpcloud/10-sso-tab-entity-ids-acs.png
         :title: Complete the SSO tab
         :alt: Complete the SSO tab | JumpCloud custom application, SSO tab with the IdP Entity ID, SP Entity ID, and ACS URL fields
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/jumpcloud/11-sso-tab-sign-assertion-group.png
         :title: Complete the SSO tab
         :alt: Complete the SSO tab | JumpCloud custom application, SSO tab with the Sign Assertion, Declare Redirect Endpoint, and group attribute options
         :align: center
         :width: 80%

   #. On the **User Groups** tab, select the **Group** created previously and click **Save**.

      .. thumbnail:: /images/single-sign-on/jumpcloud/17-user-groups-tab-read-only-group.png
         :title: On the User Groups tab, select the Group created previously
         :alt: On the User Groups tab, select the Group created previously | JumpCloud custom application, User Groups tab with the read-only group selected
         :align: center
         :width: 80%

#. Note the necessary parameters from the SAML settings of the new app.

   The parameters already obtained during the integration are:

   -  ``idp.entity_id``: ``wazuh``
   -  ``sp.entity_id``: ``wazuh-saml``
   -  ``roles_key``: ``Roles``
   -  ``backend_roles``: ``wazuh-readonly``
   -  ``kibana_url``: ``https://<WAZUH_DASHBOARD_URL>``

   To obtain the remaining parameter, open the recently created application, go to the **SSO** tab and copy the Metadata URL.

   .. thumbnail:: /images/single-sign-on/jumpcloud/13-export-metadata.png
      :title: Go to the SSO tab and select Export Metadata
      :alt: Go to the SSO tab and select Export Metadata | JumpCloud SAML2.0 app, SSO tab with the Export Metadata and Copy Metadata URL buttons
      :align: center
      :width: 80%

.. _indexer_configuration_jumpcloud_ro:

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

   - Set the ``order`` in ``basic_internal_auth_domain`` to ``0``, and ``challenge`` flag to ``false``.

   - Include a ``saml_auth_domain`` configuration under the ``authc`` section similar to the following:

   .. code-block:: yaml
      :emphasize-lines: 7,10,22,23,25,26,27,28,29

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
                    metadata_url: 'https://sso.jumpcloud.com/saml2/metadata/.....'
                    entity_id: wazuh
                  sp:
                    entity_id: wazuh-saml
                    forceAuthn: true
                  kibana_url: https://<WAZUH_DASHBOARD_URL>
                  roles_key: Roles
                  exchange_key: 'b1d6dd32753374557dcf92e241.......'
              authentication_backend:
                type: noop

   Change the following parameters to their corresponding value:

      - ``idp.metadata_url``
      - ``idp.entity_id``
      - ``sp.entity_id``
      - ``kibana_url``
      - ``roles_key``
      - ``exchange_key``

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

.. _dashboard_configuration_jumpcloud_ro:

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
   #. Under **Backend roles**, add the name of the group you created in JumpCloud and click **Map** to confirm the action. In our case, the backend role is ``wazuh-readonly``.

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

      .. thumbnail:: /images/single-sign-on/jumpcloud/14-wazuh-role-mapping.png
         :title: Wazuh role mapping
         :alt: Wazuh dashboard API access control, Roles mapping tab with the Create Role mapping button.
         :align: center
         :width: 80%

   #. Click **Create Role mapping** and complete the empty fields with the following parameters:

      -  **Role mapping name**: Assign a name to the role mapping.
      -  **Roles**: Select ``readonly``.
      -  **Custom rules**: Click **Add new rule** to expand this field.
      -  **Auth context field:** ``backend_roles``
      -  **Search operation:** ``FIND``
      -  **Value:** Assign the name of the group you created in JumpCloud. In our case, the backend role is ``wazuh-readonly``.
      -  Click **Save role mapping** to save and map the backend role with Wazuh as *read-only*.

      .. thumbnail:: /images/single-sign-on/jumpcloud/18-create-wazuh-role-mapping-read-only.png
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

   To test the configuration, go to your Wazuh dashboard URL, click **Log in with single sign-on**, and log in with your JumpCloud account.

   To confirm the read-only role, go to **Agents management** > **Summary**. The page lists the agents, and **Deploy new agent** is unavailable.
