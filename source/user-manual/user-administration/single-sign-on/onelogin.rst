.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: OneLogin is a cloud-based identity and access management provider. Learn more about it and the administrator role in this section of the Wazuh documentation.

OneLogin
========

`OneLogin <https://www.onelogin.com>`__ is a cloud-based identity and access management provider that provides a unified access management platform to enterprise-level businesses and organizations. In this guide, we integrate the OneLogin SSO to authenticate users into the Wazuh platform.

Learn how to create administrator and read-only roles on OneLogin and map them with Wazuh in the sections below.

.. contents::
   :local:
   :depth: 1
   :backlinks: none

Set up OneLogin single sign-on with administrator role
------------------------------------------------------

Follow these steps to give OneLogin users the administrator role in Wazuh:

#. :ref:`configuration_onelogin_admin`
#. :ref:`indexer_configuration_onelogin_admin`
#. :ref:`dashboard_configuration_onelogin_admin`

.. _configuration_onelogin_admin:

OneLogin configuration
^^^^^^^^^^^^^^^^^^^^^^

#. Create an account in OneLogin. Request a free trial if you don't have a paid license.
#. Add the OneLogin extension in your browser.
#. Create a new user.

   #. Log in to **OneLogin** web console, select **Administration** > **Users** > **New User**.

      .. thumbnail:: /images/single-sign-on/onelogin/01-log-in-web-console.png
         :title: Log in to OneLogin web console
         :alt: OneLogin Users page with the New User button.
         :align: center
         :width: 80%

   #. Complete the mandatory fields, and assign a value in the **Department** field and click **Save User**. In our case, this is ``wazuh-admins``. This field will be used later in the Wazuh indexer configuration as the backend role.

      .. thumbnail:: /images/single-sign-on/onelogin/02-complete-mandatory-fields.png
         :title: Complete the mandatory fields
         :alt: OneLogin New User form with wazuh-admins in the Department field and the Save User button.
         :align: center
         :width: 80%

   #. Select the user, navigate to **More Actions** and click **Change Password** to assign a password to the user.

      .. thumbnail:: /images/single-sign-on/onelogin/03-change-user-password.png
         :title: Click on Save User
         :alt: OneLogin user page with wazuh-admins as the department and the More Actions menu open on Change Password.
         :align: center
         :width: 80%

#. Create a new app using the **SAML Custom Connector (Advanced)** template and configure the SAML settings.

   #. Go to **Applications** tab > **Applications** and then click **Add app**.

      .. thumbnail:: /images/single-sign-on/onelogin/04-add-new-app.png
         :title: Create a new app using the SAML Custom Connector (Advanced)
         :alt: Create a new app using the SAML Custom Connector (Advanced) | OneLogin Applications page with the Add App button
         :align: center
         :width: 80%

   #. Search for **SAML Custom Connector (Advanced)** application. In **Display Name**, assign a name, in our case, we assigned the name ``Wazuh``. Navigate to the **Configuration** tab and fill in the information:

      - **Audience (EntityID)**: ``wazuh-saml``
      - **Recipient**: ``https://<WAZUH_DASHBOARD_URL>/_opendistro/_security/saml/acs``
      - **ACS (Consumer) URL Validator**: ``https://<WAZUH_DASHBOARD_URL>/_opendistro/_security/saml/acs``
      - **ACS (Consumer) URL**: ``https://<WAZUH_DASHBOARD_URL>/_opendistro/_security/saml/acs``
      - **Login URL**: ``https://<WAZUH_DASHBOARD_URL>/``
      - **SAML initiator**: ``Service Provider``
      - **SAML nameID format**: ``Unspecified``
      - **SAML issuer type**: ``Specific``
      - **SAML signature element**: ``Response``

      Replace the ``<WAZUH_DASHBOARD_URL>`` field with the corresponding URL of your Wazuh dashboard instance.

      The configuration must be similar to the highlighted blue rectangles:

      .. thumbnail:: /images/single-sign-on/onelogin/05-saml-connector-audience-recipient-acs.png
         :title: Search for SAML Custom Connector (Advanced) application
         :alt: Search for SAML Custom Connector (Advanced) application | OneLogin SAML Custom Connector (Advanced), Configuration tab with the Audience, Recipient and ACS URL fields
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/onelogin/06-saml-connector-initiator-nameid.png
         :title: Search for SAML Custom Connector (Advanced) application
         :alt: Search for SAML Custom Connector (Advanced) application | OneLogin SAML Custom Connector (Advanced), Configuration tab with SAML initiator, nameID format and signature element
         :align: center
         :width: 80%

   #. Go to the **Parameters** tab and click **+** to add a new parameter to the app:

      .. thumbnail:: /images/single-sign-on/onelogin/07-parameters-tab.png
         :title: Go to the Parameters tab
         :alt: Go to the Parameters tab | OneLogin app, Parameters tab with the Add parameter button
         :align: center
         :width: 80%

   #. Edit the parameter details. In our own case, we named the new parameter as **Roles**, then we selected the value **Department** and marked the **Include in SAML assertion** checkbox. The rest of the app configuration is left as default.

      .. thumbnail:: /images/single-sign-on/onelogin/08-roles-parameter.png
         :title: We named the new parameter as Roles
         :alt: We named the new parameter as Roles | OneLogin Edit Field Roles dialog with Department as the value and Include in SAML assertion selected
         :align: center
         :width: 80%

   #. Click **Save** to apply the configuration.

#. Add the created user to the new app.

   #. Go to **Users** and select the created user. Go to **Applications** and click **+**, select the **Allow the user to sign in** checkbox, and click **Save**:

      .. thumbnail:: /images/single-sign-on/onelogin/09-add-user-to-app.png
         :title: Add the created user to the new app
         :alt: OneLogin Edit Wazuh login dialog with Allow the user to sign in selected and wazuh-admins as the role.
         :align: center
         :width: 80%

#. Get the required parameters from the application.

   #. Go to **Applications** > **Applications** then select the **Wazuh** app. Click **More Actions** and then select **SAML Metadata**.

      .. thumbnail:: /images/single-sign-on/onelogin/10-saml-metadata.png
         :title: Click on More Actions and then select SAML Metadata
         :alt: Click on More Actions and then select SAML Metadata | OneLogin app, More Actions menu with the SAML Metadata option
         :align: center
         :width: 80%

   #. Save the file as ``XML``. This will be the ``idp.metadata_file`` in the Wazuh indexer security configuration.

   #. The **Issuer URL** will be the ``idp.entity_id`` in the Wazuh indexer security configuration.

      .. thumbnail:: /images/single-sign-on/onelogin/11-issuer-url.png
         :title: Save the file as XML
         :alt: OneLogin SAML Custom Connector (Advanced) SSO page with the Issuer URL highlighted.
         :align: center
         :width: 80%

   #. The **Audience (EntityID)** will be the ``sp.entity_id`` in the Wazuh indexer configuration.

      .. thumbnail:: /images/single-sign-on/onelogin/12-audience-entity-id.png
         :title: The Audience (EntityID) will be the sp.entity_id in the Wazuh indexer security configuration
         :alt: The Audience (EntityID) will be the sp.entity_id in the Wazuh indexer security configuration | OneLogin app, Configuration tab with the Audience (EntityID) field
         :align: center
         :width: 80%


   #. The ``roles_key`` is the name of the parameter added in the **Wazuh** app. In our example, this is ``Roles``.

.. _indexer_configuration_onelogin_admin:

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

#. Place the ``onelogin_metadata.xml`` file within the ``/etc/wazuh-indexer/wazuh-indexer-security/`` directory. Set the file ownership to root:wazuh-indexer and the permissions to 640 using the following commands:

   .. code-block:: console

      # chown root:wazuh-indexer /etc/wazuh-indexer/wazuh-indexer-security/onelogin_metadata.xml
      # chmod 640 /etc/wazuh-indexer/wazuh-indexer-security/onelogin_metadata.xml

#. Edit the ``/etc/wazuh-indexer/wazuh-indexer-security/config.yml`` file and change the following values:

   - Set the ``order`` in ``basic_internal_auth_domain`` to ``0``, and ``challenge`` flag to ``false``.

   - Include a ``saml_auth_domain`` configuration under the ``authc`` section similar to the following:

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
                    metadata_file: '/etc/wazuh-indexer/wazuh-indexer-security/onelogin_metadata.xml'
                    entity_id: 'https://app.onelogin.com/saml/metadata/xxxxxxx'
                  sp:
                    entity_id: wazuh-saml
                  kibana_url: https://<WAZUH_DASHBOARD_URL>
                  roles_key: Roles
                  exchange_key: 'b1d6dd32753374557dcf92e241.......'
              authentication_backend:
                type: noop
            # ... other existing auth domains ...


   Change the following parameters to their corresponding value:

   - ``idp.metadata_file``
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

   To configure the ``roles_mapping.yml`` file, we map the ``Department`` field from step 3 to the ``all_access`` role on the Wazuh indexer. In this case, ``wazuh-admins``:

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

.. _dashboard_configuration_onelogin_admin:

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

      .. thumbnail:: /images/single-sign-on/onelogin/13-wazuh-role-mapping.png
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
      -  **Value:** Assign the value of the ``Department`` field in OneLogin configuration. In our case, this is ``wazuh-admins``.
      -  Click **Save role mapping** to save and map the backend role with Wazuh as *administrator*.

      .. thumbnail:: /images/single-sign-on/onelogin/14-create-wazuh-role-mapping.png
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

   To test the configuration, go to your Wazuh dashboard URL, click **Log in with single sign-on**, and log in with your OneLogin account.

   To confirm the administrator role, go to **Server management** > **API access control** > **Roles mapping**. The page shows **Create Role mapping**.

Set up OneLogin single sign-on with read-only role
--------------------------------------------------

Follow these steps to integrate OneLogin IdP with Wazuh for single sign-on and grant read-only role to the authenticated OneLogin users on the Wazuh platform:

#. :ref:`configuration_onelogin_ro`
#. :ref:`indexer_configuration_onelogin_ro`
#. :ref:`dashboard_configuration_onelogin_ro`

.. _configuration_onelogin_ro:

OneLogin configuration
^^^^^^^^^^^^^^^^^^^^^^

#. Create an account in OneLogin. Request a free trial if you don't have a paid license.
#. Add the OneLogin extension in your browser.
#. Create a new user.

   #. Log in to **OneLogin** web console, select **Administration** > **Users** > **New User**.

      .. thumbnail:: /images/single-sign-on/onelogin/01-log-in-web-console.png
         :title: Log in to OneLogin web console
         :alt: OneLogin Users page with the New User button.
         :align: center
         :width: 80%

   #. Complete the mandatory fields, and assign a value in the **Department** field and click **Save User**. In our case, this is ``wazuh-readonly``. This field will be used later in the Wazuh indexer configuration as the backend role.

      .. thumbnail:: /images/single-sign-on/onelogin/15-complete-mandatory-fields-read-only.png
         :title: Complete the mandatory fields
         :alt: OneLogin New User form with wazuh-readonly in the Department field and the Save User button.
         :align: center
         :width: 80%

   #. Select the user, navigate to **More Actions** and click **Change Password** to assign a password to the user.

      .. thumbnail:: /images/single-sign-on/onelogin/16-change-password-read-only.png
         :title: Click on Save User
         :alt: OneLogin user page with wazuh-readonly as the department and the More Actions menu open on Change Password.
         :align: center
         :width: 80%

#. Create a new app using the **SAML Custom Connector (Advanced)** template and configure the SAML settings.

   #. Go to **Applications** tab > **Applications** and then click **Add app**.

      .. thumbnail:: /images/single-sign-on/onelogin/04-add-new-app.png
         :title: Create a new app using the SAML Custom Connector (Advanced)
         :alt: Create a new app using the SAML Custom Connector (Advanced) | OneLogin Applications page with the Add App button
         :align: center
         :width: 80%

   #. Search for **SAML Custom Connector (Advanced)** application. In **Display Name**, assign a name, in our case, we assigned the name ``Wazuh``. Navigate to the **Configuration** tab and fill in the information:

      - **Audience (EntityID)**: ``wazuh-saml``
      - **Recipient**: ``https://<WAZUH_DASHBOARD_URL>/_opendistro/_security/saml/acs``
      - **ACS (Consumer) URL Validator**: ``https://<WAZUH_DASHBOARD_URL>/_opendistro/_security/saml/acs``
      - **ACS (Consumer) URL**: ``https://<WAZUH_DASHBOARD_URL>/_opendistro/_security/saml/acs``
      - **Login URL**: ``https://<WAZUH_DASHBOARD_URL>``
      - **SAML initiator**: ``Service Provider``
      - **SAML nameID format**: ``Unspecified``
      - **SAML issuer type**: ``Specific``
      - **SAML signature element**: ``Response``

      Replace the ``<WAZUH_DASHBOARD_URL>`` field with the corresponding URL of your Wazuh dashboard instance.

      The configuration must be similar to the highlighted blue rectangles:

      .. thumbnail:: /images/single-sign-on/onelogin/05-saml-connector-audience-recipient-acs.png
         :title: Search for SAML Custom Connector (Advanced) application
         :alt: Search for SAML Custom Connector (Advanced) application | OneLogin SAML Custom Connector (Advanced), Configuration tab with the Audience, Recipient and ACS URL fields
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/onelogin/06-saml-connector-initiator-nameid.png
         :title: Search for SAML Custom Connector (Advanced) application
         :alt: Search for SAML Custom Connector (Advanced) application | OneLogin SAML Custom Connector (Advanced), Configuration tab with SAML initiator, nameID format and signature element
         :align: center
         :width: 80%

   #. Go to the **Parameters** tab and click **+** to add a new parameter to the app:

      .. thumbnail:: /images/single-sign-on/onelogin/07-parameters-tab.png
         :title: Go to the Parameters tab
         :alt: Go to the Parameters tab | OneLogin app, Parameters tab with the Add parameter button
         :align: center
         :width: 80%

   #. Edit the parameter details. In our own case, we named the new parameter as **Roles**, then we selected the value **Department** and marked the **Include in SAML assertion** checkbox. The rest of the app configuration is left as default.

      .. thumbnail:: /images/single-sign-on/onelogin/08-roles-parameter.png
         :title: We named the new parameter as Roles
         :alt: We named the new parameter as Roles | OneLogin Edit Field Roles dialog with Department as the value and Include in SAML assertion selected
         :align: center
         :width: 80%

   #. Click **Save** to apply the configuration.

#. Add the created user to the new app.

   #. Go to **Users** and select the created user. Go to **Applications** and click **+**, select the **Allow the user to sign in** checkbox, and click **Save**:

      .. thumbnail:: /images/single-sign-on/onelogin/17-add-user-to-app-read-only.png
         :title: Add the created user to the new app
         :alt: OneLogin Edit Wazuh login dialog with Allow the user to sign in selected and wazuh-readonly as the role.
         :align: center
         :width: 80%

#. Get the required parameters from the application.

   #. Go to **Applications** > **Applications** then select the **Wazuh** app. Click **More Actions** and then select **SAML Metadata**.

      .. thumbnail:: /images/single-sign-on/onelogin/10-saml-metadata.png
         :title: Click on More Actions and then select SAML Metadata
         :alt: Click on More Actions and then select SAML Metadata | OneLogin app, More Actions menu with the SAML Metadata option
         :align: center
         :width: 80%

   #. Save the file as ``XML``. This will be the ``idp.metadata_file`` in the Wazuh indexer security configuration.

   #. The **Issuer URL** will be the ``idp.entity_id`` in the Wazuh indexer security configuration.

      .. thumbnail:: /images/single-sign-on/onelogin/11-issuer-url.png
         :title: Save the file as XML
         :alt: OneLogin SAML Custom Connector (Advanced) SSO page with the Issuer URL highlighted.
         :align: center
         :width: 80%

   #. The **Audience (EntityID)** will be the ``sp.entity_id`` in the Wazuh indexer configuration.

      .. thumbnail:: /images/single-sign-on/onelogin/18-audience-entity-id-read-only.png
         :title: The Audience (EntityID) will be the sp.entity_id in the Wazuh indexer security configuration
         :alt: The Audience (EntityID) will be the sp.entity_id in the Wazuh indexer security configuration | OneLogin app, Configuration tab with the Audience (EntityID) field
         :align: center
         :width: 80%

   #. The ``roles_key`` is the name of the parameter added in the **Wazuh** app. In our example, this is ``Roles``.

.. _indexer_configuration_onelogin_ro:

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

#. Place the ``onelogin_metadata.xml`` file within the ``/etc/wazuh-indexer/wazuh-indexer-security/`` directory. Set the file ownership to root:wazuh-indexer and the permissions to 640 using the following commands:

   .. code-block:: console

      # chown root:wazuh-indexer /etc/wazuh-indexer/wazuh-indexer-security/onelogin_metadata.xml
      # chmod 640 /etc/wazuh-indexer/wazuh-indexer-security/onelogin_metadata.xml

#. Edit the ``/etc/wazuh-indexer/wazuh-indexer-security/config.yml`` file and change the following values:

   - Set the ``order`` in ``basic_internal_auth_domain`` to ``0``, and ``challenge`` flag to ``false``.

   - Include a ``saml_auth_domain`` configuration under the ``authc`` section similar to the following:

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
                    metadata_file: '/etc/wazuh-indexer/wazuh-indexer-security/onelogin_metadata.xml'
                    entity_id: 'https://app.onelogin.com/saml/metadata/xxxxxxx'
                  sp:
                    entity_id: wazuh-saml
                  kibana_url: https://<WAZUH_DASHBOARD_URL>
                  roles_key: Roles
                  exchange_key: 'b1d6dd32753374557dcf92e241.......'
              authentication_backend:
                type: noop
            # ... other existing auth domains ...

   Change the following parameters to their corresponding value:

   - ``idp.metadata_file``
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

.. _dashboard_configuration_onelogin_ro:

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
   #. Under **Backend roles**, add the value of the ``Department`` field in OneLogin configuration and click **Map** to confirm the action. In our case, the backend role is ``wazuh-readonly``.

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

      .. thumbnail:: /images/single-sign-on/onelogin/13-wazuh-role-mapping.png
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
      -  **Value:** Assign the value of the ``Department`` field in OneLogin configuration. In our case, the backend role is ``wazuh-readonly``.
      -  Click **Save role mapping** to save and map the backend role with Wazuh as *read-only*.

      .. thumbnail:: /images/single-sign-on/onelogin/19-create-wazuh-role-mapping-read-only.png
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

   To test the configuration, go to your Wazuh dashboard URL, click **Log in with single sign-on**, and log in with your OneLogin account.

   To confirm the read-only role, go to **Agents management** > **Summary**. The page lists the agents, and **Deploy new agent** is unavailable.
