.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Google Workspace is a collection of cloud computing, productivity, and collaboration tools. Learn about its administrator role.

Google Workspace
================

`Google Workspace <https://workspace.google.com/>`_, developed and marketed by Google, is a collection of cloud computing, productivity, and collaboration tools. In this guide, we integrate Google Workspace IdP to authenticate users into the Wazuh platform.

Learn how to create administrator and read-only roles on Google Workspace and map them with Wazuh in the sections below.

.. contents::
   :local:
   :depth: 1
   :backlinks: none

Set up Google Workspace single sign-on with administrator role
--------------------------------------------------------------

Follow these steps to give Google Workspace users the administrator role in Wazuh:

#. :ref:`configuration_google_admin`
#. :ref:`indexer_configuration_google_admin`
#. :ref:`dashboard_configuration_google_admin`

.. _configuration_google_admin:

Google Workspace configuration
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

#. Create an account in Google Workspace.

   A Google Workspace account is required for this configuration. Request a free trial if you don't have a paid license.

#. Go to https://admin.google.com/ac/apps/unified and sign in with your Google Admin account.
#. Create an app with **Add custom SAML app**.

   #. Go to **Apps** > **Web and mobile apps** > **Add App**, then **Add custom SAML app**. Enter an **App name** and click **CONTINUE**.

      .. thumbnail:: /images/single-sign-on/google/01-go-to-apps-web-mobile-apps.png
         :title: Go to Apps > Website and mobile apps
         :alt: Go to Apps > Website and mobile apps | Google Admin console, Add custom SAML app, App details step with the Wazuh app name and Continue button
         :align: center
         :width: 80%

   #. Take note of the following parameters, as they will be used during the Wazuh indexer configuration:

      -  **Entity ID**: This will be used later as the ``idp.entity_id``
      -  Select **DOWNLOAD METADATA** and place the metadata file in the ``configuration`` directory of the Wazuh indexer. The path to the directory is ``/etc/wazuh-indexer/wazuh-indexer-security/``.

      .. thumbnail:: /images/single-sign-on/google/02-take-note-of-parameters.png
         :title: Take note of the parameters
         :alt: Take note of the parameters | Google Identity Provider details page with the Entity ID and the Download metadata button
         :align: center
         :width: 80%

   #. Select **CONTINUE** and configure the following:

      -  **ACS URL**: ``https://<WAZUH_DASHBOARD_URL>/_opendistro/_security/saml/acs``. Replace the Wazuh dashboard URL field with the appropriate URL or IP address.
      -  **Entity ID**: Use any name here. This will be the ``sp.entity_id`` in the Wazuh indexer configuration file. In our case, the value is ``wazuh-saml``.

      .. thumbnail:: /images/single-sign-on/google/03-select-continue-and-configure.png
         :title: Select CONTINUE and configure
         :alt: Select CONTINUE and configure | Google Workspace custom SAML app, Service provider details with the ACS URL and Entity ID fields
         :align: center
         :width: 80%

   #. Leave the remaining parameters with their default values, then select **CONTINUE**.

   #. Click **ADD MAPPING**, under Employee details, choose **Department**, under App attributes, type **Roles** and select **FINISH**.

      This example uses the **Department** attribute to carry the role, because Google Workspace doesn't send group membership in the SAML assertion. The attribute is sent as ``Roles``, the ``roles_key`` in the Wazuh indexer configuration.

      .. thumbnail:: /images/single-sign-on/google/04-click-add-mapping-employee-details.png
         :title: Click on ADD MAPPING under Employee details
         :alt: Click on ADD MAPPING under Employee details | Google Workspace custom SAML app, Attribute mapping page with Department mapped to the Roles app attribute
         :align: center
         :width: 80%

#. Turn ON access for everyone.

   #. Select the recently created app and click **User access**.

      .. thumbnail:: /images/single-sign-on/google/05-turn-on-access-for-everyone.png
         :title: Turn ON access for everyone
         :alt: Turn ON access for everyone | Google Admin console, custom SAML app page with the User access section
         :align: center
         :width: 80%

   #. Select **ON for everyone** and click **SAVE**.

      .. thumbnail:: /images/single-sign-on/google/06-select-on-for-everyone-save.png
         :title: Select ON for everyone and click SAVE
         :alt: Select ON for everyone and click SAVE | Google Admin console, Wazuh app Service status page with ON for everyone selected and the Save button
         :align: center
         :width: 80%

#. Define the attribute for users.

   #. Go to **Directory** then **Users**.

      .. thumbnail:: /images/single-sign-on/google/07-define-attribute-for-users.png
         :title: Define the attribute for users
         :alt: Define the attribute for users | Google Admin console, Directory > Users page with the list of users
         :align: center
         :width: 80%

   #. Select a user, go to **User information**, then edit **Employee information**.

      .. thumbnail:: /images/single-sign-on/google/08-select-a-user.png
         :title: Select a user
         :alt: Select a user | Google Admin console, user page with the User information section
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/google/09-edit-employee-information.png
         :title: Edit Employee information
         :alt: Edit Employee information | Google Admin console, user information with the Employee information section in edit mode
         :align: center
         :width: 80%

   #. Add a value to the **Department** field, in this example, we add ``Wazuh_access``, click **SAVE**. You use this value in the ``/etc/wazuh-indexer/wazuh-indexer-security/roles_mapping.yml`` file.

      .. thumbnail:: /images/single-sign-on/google/10-add-value-department-field.png
         :title: Add a value to the Department field
         :alt: Add a value to the Department field | Google Admin console, Employee information form with Wazuh_access in the Department field
         :align: center
         :width: 80%

.. _indexer_configuration_google_admin:

Wazuh indexer configuration
^^^^^^^^^^^^^^^^^^^^^^^^^^^

Edit the Wazuh indexer security configuration files.

#. Back up the Wazuh indexer security configuration files, then export the configuration that the Wazuh indexer is using. The export overwrites these files with the active configuration, including changes made in the Wazuh dashboard:

   .. code-block:: console

      # cp -a /etc/wazuh-indexer/wazuh-indexer-security /root/opensearch-security-backup-$(date +%Y%m%d%H%M%S)
      # /usr/share/wazuh-indexer/bin/indexer-security-init.sh --options "-backup /etc/wazuh-indexer/wazuh-indexer-security -icl -nhnv"

#. Generate a 64-character long random key using the following command.

   .. code-block:: console

      # openssl rand -hex 32

   The output will be used as the ``exchange_key`` in the ``/etc/wazuh-indexer/wazuh-indexer-security/config.yml`` file.

#. Place the ``Google_Metadata.xml`` file within the ``/etc/wazuh-indexer/wazuh-indexer-security/`` directory. Set the file ownership to root:wazuh-indexer and the permissions to 640 using the following commands:

   .. code-block:: console

      # chown root:wazuh-indexer /etc/wazuh-indexer/wazuh-indexer-security/Google_Metadata.xml
      # chmod 640 /etc/wazuh-indexer/wazuh-indexer-security/Google_Metadata.xml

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
                    metadata_file: '/etc/wazuh-indexer/wazuh-indexer-security/Google_Metadata.xml'
                    entity_id: 'https://accounts.google.com/o/saml2?idpid=C02…'
                  sp:
                    entity_id: wazuh-saml
                  kibana_url: https://<WAZUH_DASHBOARD_URL>
                  roles_key: Roles
                  exchange_key: 'b1d6dd32753374557dcf92e241.......'
              authentication_backend:
                type: noop

   Change the following parameters to their corresponding value:

   -  ``idp.metadata_file``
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

#. Edit the ``/etc/wazuh-indexer/wazuh-indexer-security/roles_mapping.yml`` file and change the following values:

   Map the ``Department`` field value that was obtained in Google IdP to the ``all_access`` role in the Wazuh indexer:

   .. code-block:: console
      :emphasize-lines: 7

      all_access:
        hosts: []
        users: []
        reserved: false
        hidden: false
        backend_roles:
        - "Wazuh_access"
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

.. _dashboard_configuration_google_admin:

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

   .. thumbnail:: /images/single-sign-on/google/11-wazuh-role-mapping.png
      :title: Wazuh role mapping
      :alt: Wazuh dashboard API access control, Roles mapping tab with the Create Role mapping button.
      :align: center
      :width: 80%

   #. Click **Create Role mapping** and complete the empty fields with the following parameters:

      -  **Role mapping name**: Assign a name to the role mapping.
      -  **Roles**: Select ``administrator``.
      -  **Custom rules**: Click **Add new rule** to expand this field.
      -  **Auth context field:** ``backend_roles``
      -  **Search operation:** ``FIND``
      -  **Value:** Assign the ``Department`` field value that was obtained in Google IdP, in our case, this is ``Wazuh_access``.
      -  Click **Save role mapping** to save and map the backend role with Wazuh as *administrator*.

      .. thumbnail:: /images/single-sign-on/google/12-create-wazuh-role-mapping.png
         :title: Create Wazuh role mapping
         :alt: Wazuh dashboard Create new role mapping panel with the SSO-ADMIN name, the administrator role, and a backend_roles FIND Wazuh_access rule.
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

   To test the configuration, go to your Wazuh dashboard URL, click **Log in with single sign-on**, and log in with your Google Workspace account.

   To confirm the administrator role, go to **Server management** > **API access control** > **Roles mapping**. The page shows **Create Role mapping**.

Set up Google Workspace single sign-on with read-only role
----------------------------------------------------------

Follow these steps to give Google Workspace users the read-only role in Wazuh:

#. :ref:`configuration_google_ro`
#. :ref:`indexer_configuration_google_ro`
#. :ref:`dashboard_configuration_google_ro`

.. _configuration_google_ro:

Google Workspace configuration
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

#. Create an account in Google Workspace.

   A Google Workspace account is required for this configuration. Request a free trial if you don't have a paid license.

#. Go to https://admin.google.com/ac/apps/unified and sign in with your Google Admin account.
#. Create an app with **Add custom SAML app**.

   #. Go to **Apps** > **Web and mobile apps** > **Add App**, then **Add custom SAML app**. Enter an **App name** and click **CONTINUE**.

      .. thumbnail:: /images/single-sign-on/google/01-go-to-apps-web-mobile-apps.png
         :title: Go to Apps > Website and mobile apps
         :alt: Go to Apps > Website and mobile apps | Google Admin console, Add custom SAML app, App details step with the Wazuh app name and Continue button
         :align: center
         :width: 80%

   #. Take note of the following parameters, as they will be used during the Wazuh indexer configuration:

      -  **Entity ID**: This will be used later as the ``idp.entity_id``
      -  Select **DOWNLOAD METADATA** and place the metadata file in the ``configuration`` directory of the Wazuh indexer. The path to the directory is ``/etc/wazuh-indexer/wazuh-indexer-security/``.

      .. thumbnail:: /images/single-sign-on/google/02-take-note-of-parameters.png
         :title: Take note of the parameters
         :alt: Take note of the parameters | Google Identity Provider details page with the Entity ID and the Download metadata button
         :align: center
         :width: 80%

   #. Select **CONTINUE** and configure the following:

      -  **ACS URL**: ``https://<WAZUH_DASHBOARD_URL>/_opendistro/_security/saml/acs``. Replace the Wazuh dashboard URL field with the appropriate URL or IP address.
      -  **Entity ID**: Use any name here. This will be the ``sp.entity_id`` in the Wazuh indexer configuration file. In our case, the value is ``wazuh-saml``.

      .. thumbnail:: /images/single-sign-on/google/03-select-continue-and-configure.png
         :title: Select CONTINUE and configure
         :alt: Select CONTINUE and configure | Google Workspace custom SAML app, Service provider details with the ACS URL and Entity ID fields
         :align: center
         :width: 80%

   #. Leave the remaining parameters with their default values, then select **CONTINUE**.

   #. Click **ADD MAPPING**, under Employee details, choose **Department**, under App attributes, type **Roles** and select **FINISH**.

      This example uses the **Department** attribute to carry the role, because Google Workspace doesn't send group membership in the SAML assertion. The attribute is sent as ``Roles``, the ``roles_key`` in the Wazuh indexer configuration.

      .. thumbnail:: /images/single-sign-on/google/04-click-add-mapping-employee-details.png
         :title: Click on ADD MAPPING under Employee details
         :alt: Click on ADD MAPPING under Employee details | Google Workspace custom SAML app, Attribute mapping page with Department mapped to the Roles app attribute
         :align: center
         :width: 80%

#. Turn ON access for everyone.

   #. Select the recently created app and click **User access**.

      .. thumbnail:: /images/single-sign-on/google/05-turn-on-access-for-everyone.png
         :title: Turn ON access for everyone
         :alt: Turn ON access for everyone | Google Admin console, custom SAML app page with the User access section
         :align: center
         :width: 80%

   #. Select **ON for everyone** and click **SAVE**.

      .. thumbnail:: /images/single-sign-on/google/06-select-on-for-everyone-save.png
         :title: Select ON for everyone and click SAVE
         :alt: Select ON for everyone and click SAVE | Google Admin console, Wazuh app Service status page with ON for everyone selected and the Save button
         :align: center
         :width: 80%

#. Define the attribute for users.

   #. Go to **Directory** then **Users**.

      .. thumbnail:: /images/single-sign-on/google/07-define-attribute-for-users.png
         :title: Define the attribute for users
         :alt: Define the attribute for users | Google Admin console, Directory > Users page with the list of users
         :align: center
         :width: 80%

   #. Select a user, go to **User information**, then edit **Employee information**.

      .. thumbnail:: /images/single-sign-on/google/08-select-a-user.png
         :title: Select a user
         :alt: Select a user | Google Admin console, user page with the User information section
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/google/09-edit-employee-information.png
         :title: Edit Employee information
         :alt: Edit Employee information | Google Admin console, user information with the Employee information section in edit mode
         :align: center
         :width: 80%

   #. Add a value to the **Department** field, in this example, we add ``wazuh-readonly``, click **SAVE**. This value will be used as the backend role in the Wazuh dashboard configuration.

      .. thumbnail:: /images/single-sign-on/google/13-add-value-department-field.png
         :title: Add a value to the Department field
         :alt: Add a value to the Department field | Google Admin console, Employee information form with wazuh-readonly in the Department field
         :align: center
         :width: 80%

.. _indexer_configuration_google_ro:

Wazuh indexer configuration
^^^^^^^^^^^^^^^^^^^^^^^^^^^

Edit the Wazuh indexer security configuration files.

#. Back up the Wazuh indexer security configuration files, then export the configuration that the Wazuh indexer is using. The export overwrites these files with the active configuration, including changes made in the Wazuh dashboard:

   .. code-block:: console

      # cp -a /etc/wazuh-indexer/wazuh-indexer-security /root/opensearch-security-backup-$(date +%Y%m%d%H%M%S)
      # /usr/share/wazuh-indexer/bin/indexer-security-init.sh --options "-backup /etc/wazuh-indexer/wazuh-indexer-security -icl -nhnv"

#. Generate a 64-character long random key using the following command.

   .. code-block:: console

      # openssl rand -hex 32

   The output will be used as the ``exchange_key`` in the ``/etc/wazuh-indexer/wazuh-indexer-security/config.yml`` file.

#. Place the ``Google_Metadata.xml`` file within the ``/etc/wazuh-indexer/wazuh-indexer-security/`` directory. Set the file ownership to root:wazuh-indexer and the permissions to 640 using the following commands:

   .. code-block:: console

      # chown root:wazuh-indexer /etc/wazuh-indexer/wazuh-indexer-security/Google_Metadata.xml
      # chmod 640 /etc/wazuh-indexer/wazuh-indexer-security/Google_Metadata.xml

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
                    metadata_file: '/etc/wazuh-indexer/wazuh-indexer-security/Google_Metadata.xml'
                    entity_id: 'https://accounts.google.com/o/saml2?idpid=C02…'
                  sp:
                    entity_id: wazuh-saml
                  kibana_url: https://<WAZUH_DASHBOARD_URL>
                  roles_key: Roles
                  exchange_key: 'b1d6dd32753374557dcf92e241.......'
              authentication_backend:
                type: noop

   Change the following parameters to their corresponding value:

   -  ``idp.metadata_file``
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

.. _dashboard_configuration_google_ro:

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
   #. Under **Backend roles**, add the value of the **Department** field you created in Google Workspace and click **Map** to confirm the action. In our case, the backend role is ``wazuh-readonly``.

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

      .. thumbnail:: /images/single-sign-on/google/11-wazuh-role-mapping.png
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
      -  **Value:** Assign the value of the **Department** field you created in Google Workspace. In our case, the backend role is ``wazuh-readonly``.
      -  Click **Save role mapping** to save and map the backend role with Wazuh as *read-only*.

      .. thumbnail:: /images/single-sign-on/google/14-create-wazuh-role-mapping.png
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

   To test the configuration, go to your Wazuh dashboard URL, click **Log in with single sign-on**, and log in with your Google Workspace account.

   To confirm the read-only role, go to **Agents management** > **Summary**. The page lists the agents, and **Deploy new agent** is unavailable.
