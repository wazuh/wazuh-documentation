.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: PingOne is a platform that enables enterprises to give users federated access to applications. Learn about its administrator role.

PingOne
=======

`PingOne for Enterprise <https://www.pingidentity.com/>`_ is an identity-as-a-service (IDaaS) and single sign-on (SSO) platform. It allows enterprises to give their users federated access to applications. In this guide, we integrate the PingOne IdP to authenticate users into the Wazuh platform.

Learn how to create administrator and read-only roles on PingOne and map them with Wazuh in the sections below.

.. contents::
   :local:
   :depth: 1
   :backlinks: none

Set up PingOne single sign-on with administrator role
-----------------------------------------------------

Follow these steps to give PingOne users the administrator role in Wazuh:

#. :ref:`configuration_pingone_admin`
#. :ref:`indexer_configuration_pingone_admin`
#. :ref:`dashboard_configuration_pingone_admin`

.. _configuration_pingone_admin:

PingOne configuration
^^^^^^^^^^^^^^^^^^^^^

#. Create an account in Ping Identity. Request a free trial if you don't have a paid license.
#. Go to `PingOne <https://admin.pingone.com/>`_ and sign in with your Ping Identity account.
#. Create an application.

   #. Navigate to **Applications** > **Applications** > **Add Application** and give it a name. In our case, the name is **wazuh-sso**.

   #. Proceed to the **Choose Application Type** section, select **SAML Application** > **Configure**.

      .. thumbnail:: /images/single-sign-on/pingone/01-proceed-choose-application-type-section.png
         :title: Proceed to the Choose Application Type section
         :alt: Proceed to the Choose Application Type section | PingOne Add Application pane with the SAML Application type selected and the Configure button
         :align: center
         :width: 80%

   #. Select **Manually Enter** on the **SAML Configuration** section and add the following configuration, replacing ``<WAZUH_DASHBOARD_URL>`` with the corresponding value:

      -  ACS URLs: ``https://<WAZUH_DASHBOARD_URL>/_opendistro/_security/saml/acs``
      -  Entity ID: ``wazuh-saml``

      .. thumbnail:: /images/single-sign-on/pingone/02-select-manually-enter-provide-app-metadata.png
         :title: Select Manually Enter on the Provide App Metadata
         :alt: Select Manually Enter on the Provide App Metadata | PingOne Add Application wizard, Provide App Metadata with the Manually Enter option
         :align: center
         :width: 80%

   #. On the **Configuration** tab, click the edit icon and add the following information:

      -  SLO ENDPOINT: ``https://<WAZUH_DASHBOARD_URL>/``
      -  SLO BINDING: ``HTTP Redirect``
      -  ASSERTION VALIDITY DURATION: ``3600`` (for 1 hour token validity)
      -  VERIFICATION CERTIFICATE: Upload a certificate containing a public key that is associated with a private key to be used for signing. If you do not have a certificate signed by a trusted Certificate Authority, you may use a self-signed certificate.

      Run the command below on the Wazuh indexer node. It generates an unencrypted 2048‑bit RSA private key and a self‑signed certificate valid for 365 days.

      .. code-block:: console

         # openssl req -x509 -newkey rsa:2048 -keyout private.key -out certificate.pem -days 365 -nodes

      Upload the ``certificate.pem`` file as the **VERIFICATION CERTIFICATE** in PingOne. The full path of the ``private.key`` will be used later in the Wazuh indexer configuration file ``/etc/wazuh-indexer/wazuh-indexer-security/config.yml`` as the ``sp.signature_private_key_filepath`` parameter. This is necessary as all the logout requests must be signed.

      .. thumbnail:: /images/single-sign-on/pingone/03-on-the-configuration-tab.png
         :title: On the Configuration tab
         :alt: PingOne wazuh-sso Edit Configuration panel with the SLO endpoint, the HTTP Redirect binding, an assertion validity of 3600 seconds, and the Wazuh verification certificate.
         :align: center
         :width: 80%

   #. Click the **Attribute Mappings** tab, select the edit icon, click **Add** and insert the following configuration:

      ``Roles`` = ``Group Names``

      .. thumbnail:: /images/single-sign-on/pingone/04-click-attribute-mappings-tab.png
         :title: Click on the Attribute Mappings tab
         :alt: Click on the Attribute Mappings tab | PingOne Edit Attribute Mappings pane with the Roles attribute mapped to Group Names
         :align: center
         :width: 80%

      The ``Roles`` attribute will be used later as the ``roles_key`` in the Wazuh indexer configuration file.

   #. Click **Required** checkbox, and click **Save**.

#. Create a group and assign users.

   #. Navigate to **Directory** > **Groups**, and click the **+** sign. Select the name of the **Group**, in this case, ``wazuh-admins``.

      .. thumbnail:: /images/single-sign-on/pingone/05-navigate-identities-groups.png
         :title: Navigate to Identities > Groups
         :alt: Navigate to Identities > Groups | PingOne Directory > Groups page, Add Group pane with the wazuh-admins group name
         :align: center
         :width: 80%

   #. To assign users, open the created **Group**, go to the **Users** tab and select **Add Individually**. Add all the members that must log in to the Wazuh dashboard, and click **Save** when done.

      .. thumbnail:: /images/single-sign-on/pingone/06-assign-users-group-page.png
         :title: Assign users
         :alt: Assign users | PingOne group page, Users tab with the Add Individually button
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/pingone/07-assign-users-edit-users.png
         :title: Assign users
         :alt: Assign users | PingOne Edit Users pane with users selected for the wazuh-admins group and the Save button
         :align: center
         :width: 80%

#. Activate the application and note the necessary parameters.

   #. Navigate to **Application** > **Applications** and enable the application.

      .. thumbnail:: /images/single-sign-on/pingone/08-navigate-to-connections.png
         :title: Navigate to Connections
         :alt: Navigate to Connections | PingOne Applications page with the wazuh-sso application and its enable toggle
         :align: center
         :width: 80%

   #. Take note of the following parameters from the overview page of the application, this will be used in the next step:

      -  **ISSUER ID**: It'll be in the form "\https://auth.pingone.com/...."
      -  **IDP METADATA URL**: It'll be in the form "\https://auth.pingone.com/...."

      .. thumbnail:: /images/single-sign-on/pingone/09-take-note-of-parameters.png
         :title: Take note of parameters from the configuration page
         :alt: PingOne wazuh-sso Overview with the Issuer ID and the IDP Metadata URL highlighted under Connection Details.
         :align: center
         :width: 80%

.. _indexer_configuration_pingone_admin:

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

#. Place the private key file within the ``/etc/wazuh-indexer/wazuh-indexer-security/`` directory. Set the file ownership to root:wazuh-indexer and the permissions to 640 using the following commands. Replace ``<PRIVATE_KEY>`` with your private key:

   .. code-block:: console

      # chown root:wazuh-indexer /etc/wazuh-indexer/wazuh-indexer-security/<PRIVATE_KEY>
      # chmod 640 /etc/wazuh-indexer/wazuh-indexer-security/<PRIVATE_KEY>

#. Edit the ``/etc/wazuh-indexer/wazuh-indexer-security/config.yml`` file and change the following values:

   -  Set the ``order`` in ``basic_internal_auth_domain`` to ``0``, and ``challenge`` flag to ``false``.
   -  Include a ``saml_auth_domain`` configuration under the ``authc`` section similar to the following:

   .. code-block:: yaml
      :emphasize-lines: 7,10,22,23,25,26,27,28,29,30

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
                    metadata_url: IDP METADATA URL
                    entity_id: ISSUER ID
                  sp:
                    entity_id: wazuh-saml
                    signature_private_key_filepath: /etc/wazuh-indexer/wazuh-indexer-security/<PRIVATE_KEY>
                    forceAuthn: true
                  kibana_url: https://<WAZUH_DASHBOARD_URL>
                  roles_key: Roles
                  exchange_key: 'b1d6dd32753374557dcf92e241.......'
              authentication_backend:
                type: noop

   Change the following parameters to their corresponding value:

   -  ``idp.metadata_url``
   -  ``idp.entity_id``
   -  ``sp.entity_id``
   -  ``sp.signature_private_key_filepath``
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

   Map the Group (wazuh-admins) that is in PingOne to the ``all_access`` role in the Wazuh indexer:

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

.. _dashboard_configuration_pingone_admin:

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

   .. thumbnail:: /images/single-sign-on/pingone/10-wazuh-role-mapping.png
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
      -  **Value:** Assign the group name in PingOne configuration, in our case, this is ``wazuh-admins``.
      -  Click **Save role mapping** to save and map the backend role with Wazuh as *administrator*.

      .. thumbnail:: /images/single-sign-on/pingone/11-create-wazuh-role-mapping.png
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

   To test the configuration, go to your Wazuh dashboard URL, click **Log in with single sign-on**, and log in with your PingOne account.

   To confirm the administrator role, go to **Server management** > **API access control** > **Roles mapping**. The page shows **Create Role mapping**.

Set up PingOne single sign-on with read-only role
-------------------------------------------------

Follow these steps to give PingOne users the read-only role in Wazuh:

#. :ref:`configuration_pingone_ro`
#. :ref:`indexer_configuration_pingone_ro`
#. :ref:`dashboard_configuration_pingone_ro`

.. _configuration_pingone_ro:

PingOne configuration
^^^^^^^^^^^^^^^^^^^^^

#. Create an account in Ping Identity. Request a free trial if you don't have a paid license.
#. Go to `PingOne <https://admin.pingone.com/>`_ and sign in with your Ping Identity account.
#. Create an application.

   #. Navigate to **Applications** > **Applications** > **Add Application** and give it a name. In our case, the name is **wazuh-sso**.

   #. Proceed to the **Choose Application Type** section, select **SAML Application** > **Configure**.

      .. thumbnail:: /images/single-sign-on/pingone/01-proceed-choose-application-type-section.png
         :title: Proceed to the Choose Application Type section
         :alt: Proceed to the Choose Application Type section | PingOne Add Application pane with the SAML Application type selected and the Configure button
         :align: center
         :width: 80%

   #. Select **Manually Enter** on the **SAML Configuration** section and add the following configuration, replacing ``<WAZUH_DASHBOARD_URL>`` with the corresponding value:

      -  ACS URLs: ``https://<WAZUH_DASHBOARD_URL>/_opendistro/_security/saml/acs``
      -  Entity ID: ``wazuh-saml``

      .. thumbnail:: /images/single-sign-on/pingone/02-select-manually-enter-provide-app-metadata.png
         :title: Select Manually Enter on the Provide App Metadata
         :alt: Select Manually Enter on the Provide App Metadata | PingOne Add Application wizard, Provide App Metadata with the Manually Enter option
         :align: center
         :width: 80%

   #. On the **Configuration** tab, click the edit icon and add the following information:

      -  SLO ENDPOINT: ``https://<WAZUH_DASHBOARD_URL>/``
      -  SLO BINDING: ``HTTP Redirect``
      -  ASSERTION VALIDITY DURATION: ``3600`` (for 1 hour token validity)
      -  VERIFICATION CERTIFICATE: Upload a certificate containing a public key that is associated with a private key to be used for signing. If you do not have a certificate signed by a trusted Certificate Authority, you may use a self-signed certificate.

      Run the command below on the Wazuh indexer node. It generates an unencrypted 2048‑bit RSA private key and a self‑signed certificate valid for 365 days.

      .. code-block:: console

         # openssl req -x509 -newkey rsa:2048 -keyout private.key -out certificate.pem -days 365 -nodes

      Upload the ``certificate.pem`` file as the **VERIFICATION CERTIFICATE** in PingOne. The full path of the ``private.key`` will be used later in the Wazuh indexer configuration file ``/etc/wazuh-indexer/wazuh-indexer-security/config.yml`` as the ``sp.signature_private_key_filepath`` parameter. This is necessary as all the logout requests must be signed.

      .. thumbnail:: /images/single-sign-on/pingone/03-on-the-configuration-tab.png
         :title: On the Configuration tab
         :alt: PingOne wazuh-sso Edit Configuration panel with the SLO endpoint, the HTTP Redirect binding, an assertion validity of 3600 seconds, and the Wazuh verification certificate.
         :align: center
         :width: 80%

   #. Click the **Attribute Mappings** tab, select the edit icon, click **Add** and insert the following configuration:

      ``Roles`` = ``Group Names``

      .. thumbnail:: /images/single-sign-on/pingone/04-click-attribute-mappings-tab.png
         :title: Click on the Attribute Mappings tab
         :alt: Click on the Attribute Mappings tab | PingOne Edit Attribute Mappings pane with the Roles attribute mapped to Group Names
         :align: center
         :width: 80%

      The ``Roles`` attribute will be used later as the ``roles_key`` in the Wazuh indexer configuration file.

   #. Click **Required** checkbox, and click **Save**.

#. Create a group and assign users.

   #. Navigate to **Directory** > **Groups**, and click the **+** sign. Select the name of the **Group**, in this case, ``wazuh-readonly``.

      .. thumbnail:: /images/single-sign-on/pingone/12-navigate-identities-groups.png
         :title: Navigate to Identities > Groups
         :alt: Navigate to Identities > Groups | PingOne Directory > Groups page, Add Group pane with the wazuh-readonly group name
         :align: center
         :width: 80%

   #. To assign users, open the created **Group**, go to the **Users** tab and select **Add Individually**. Add all the members that must log in to the Wazuh dashboard, and click **Save** when done.

      .. thumbnail:: /images/single-sign-on/pingone/06-assign-users-group-page.png
         :title: Assign users
         :alt: Assign users | PingOne group page, Users tab with the Add Individually button
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/pingone/13-assign-users-edit-users.png
         :title: Assign users
         :alt: Assign users | PingOne Edit Users pane with users selected for the wazuh-readonly group and the Save button
         :align: center
         :width: 80%

#. Activate the application and note the necessary parameters.

   #. Navigate to **Application** > **Applications** and enable the application.

      .. thumbnail:: /images/single-sign-on/pingone/08-navigate-to-connections.png
         :title: Navigate to Connections
         :alt: Navigate to Connections | PingOne Applications page with the wazuh-sso application and its enable toggle
         :align: center
         :width: 80%

   #. Take note of the following parameters from the overview page of the application, this will be used in the next step:

      -  **ISSUER ID**: It'll be in the form "\https://auth.pingone.com/...."
      -  **IDP METADATA URL**: It'll be in the form "\https://auth.pingone.com/...."

      .. thumbnail:: /images/single-sign-on/pingone/09-take-note-of-parameters.png
         :title: Take note of parameters from the configuration page
         :alt: PingOne wazuh-sso Overview with the Issuer ID and the IDP Metadata URL highlighted under Connection Details.
         :align: center
         :width: 80%

.. _indexer_configuration_pingone_ro:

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

#. Place the private key file within the ``/etc/wazuh-indexer/wazuh-indexer-security/`` directory. Set the file ownership to root:wazuh-indexer and the permissions to 640 using the following commands. Replace ``<PRIVATE_KEY>`` with your private key:

   .. code-block:: console

      # chown root:wazuh-indexer /etc/wazuh-indexer/wazuh-indexer-security/<PRIVATE_KEY>
      # chmod 640 /etc/wazuh-indexer/wazuh-indexer-security/<PRIVATE_KEY>

#. Edit the ``/etc/wazuh-indexer/wazuh-indexer-security/config.yml`` file and change the following values:

   -  Set the ``order`` in ``basic_internal_auth_domain`` to ``0``, and ``challenge`` flag to ``false``.
   -  Include a ``saml_auth_domain`` configuration under the ``authc`` section similar to the following:

   .. code-block:: yaml
      :emphasize-lines: 7,10,22,23,25,26,27,28,29,30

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
                    metadata_url: IDP METADATA URL
                    entity_id: ISSUER ID
                  sp:
                    entity_id: wazuh-saml
                    signature_private_key_filepath: /etc/wazuh-indexer/wazuh-indexer-security/<PRIVATE_KEY>
                    forceAuthn: true
                  kibana_url: https://<WAZUH_DASHBOARD_URL>
                  roles_key: Roles
                  exchange_key: 'b1d6dd32753374557dcf92e241.......'
              authentication_backend:
                type: noop

   Change the following parameters to their corresponding value:

   -  ``idp.metadata_url``
   -  ``idp.entity_id``
   -  ``sp.entity_id``
   -  ``sp.signature_private_key_filepath``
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

.. _dashboard_configuration_pingone_ro:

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
   #. Under **Backend roles**, add the name of the group you created in PingOne and click **Map** to confirm the action. In our case, the backend role is ``wazuh-readonly``.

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

      .. thumbnail:: /images/single-sign-on/pingone/10-wazuh-role-mapping.png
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
      -  **Value:** Assign the group name in PingOne configuration, in our case, this is ``wazuh-readonly``.
      -  Click **Save role mapping** to save and map the backend role with Wazuh as *read-only*.

      .. thumbnail:: /images/single-sign-on/pingone/14-create-wazuh-role-mapping.png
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

   To test the configuration, go to your Wazuh dashboard URL, click **Log in with single sign-on**, and log in with your PingOne account.

   To confirm the read-only role, go to **Agents management** > **Summary**. The page lists the agents, and **Deploy new agent** is unavailable.
