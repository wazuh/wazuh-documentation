.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: authentik is an open source Identity Provider (IdP) for modern SSO. Learn about its integration with Wazuh roles.

authentik
=========

`authentik <https://goauthentik.io/>`_ is an open source Identity Provider (IdP) for modern SSO. It supports SAML, OAuth2/OIDC, LDAP, RADIUS, and more. In this guide, we integrate the authentik IdP to authenticate users into the Wazuh platform.

Learn how to create administrator and read-only roles on authentik and map them to Wazuh roles in the sections below. These steps use authentik 2026.8.

.. contents::
   :local:
   :depth: 1
   :backlinks: none

Set up authentik single sign-on with administrator role
-------------------------------------------------------

Follow these steps to give authentik users the administrator role in Wazuh:

#. :ref:`configuration_authentik_admin`
#. :ref:`indexer_configuration_authentik_admin`
#. :ref:`dashboard_configuration_authentik_admin`

.. _configuration_authentik_admin:

authentik configuration
^^^^^^^^^^^^^^^^^^^^^^^

#. Log in to authentik as an administrator and open the authentik **Admin interface**.
#. Create a new user.

   #. Navigate to **Directory** > **Users** and click **New User**.
   #. Select **Internal User**, then set the **Username**, **Display Name** and **Email Address** of the user.
   #. Leave the other options as default and click **Create**.

      .. thumbnail:: /images/single-sign-on/authentik/01-create-user-form.png
         :title: Create user
         :alt: authentik Create New User dialog, Internal User Details step with the wazuh-admin username, display name, and email address.
         :align: center
         :width: 80%

   #. Select the newly created user, click **Set password** to assign a password to the user.

      .. thumbnail:: /images/single-sign-on/authentik/02-set-user-password.png
         :title: Set password
         :alt: authentik user page for wazuh-admin with the Set password button under Recovery.
         :align: center
         :width: 80%

#. Create a user group in authentik.

   #. Navigate to **Directory** > **Groups** and click **New Group**
   #. Set a name for the group (for example, ``wazuh-administrators``) and click **Create Group**.

      .. thumbnail:: /images/single-sign-on/authentik/03-create-group.png
         :title: Create Group
         :alt: authentik New Group dialog with the wazuh-administrators group name and the Create Group button.
         :align: center
         :width: 80%

   #. Click the name of the newly created group and navigate to the **Users** tab.
   #. Click **Add Existing User**, select the previously created user, confirm the selection, and click **Assign**.

      .. thumbnail:: /images/single-sign-on/authentik/04-add-existing-user.png
         :title: Assign user to group - Step 1
         :alt: authentik wazuh-administrators group, Users tab with the Add Existing User button.
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/authentik/05-select-existing-user.png
         :title: Assign user to group - Step 2
         :alt: authentik Select users dialog with the wazuh-admin user selected and the Confirm button.
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/authentik/06-assign-additional-user.png
         :title: Assign user to group - Step 3
         :alt: authentik Assign Additional Users dialog with wazuh-admin added and the Assign button.
         :align: center
         :width: 80%

#. Create a property mapping in authentik.

   Navigate to **Customization** > **Property Mappings** and click **New Property Mapping**. Select **SAML Provider Property Mapping** and configure the following settings:

   #. **Mapping Name**: Choose a descriptive name
   #. **SAML Attribute Name**: Roles
   #. **Friendly Name**: Leave blank.
   #. **Expression**: Add the expression below, replace ``<ADMIN_GROUP_NAME>`` with the group name of the Administrator users, in our case, this is ``wazuh-administrators``. The yield value (``wazuh-admins``) will be used later as the backend role in the Wazuh indexer configuration.

      .. code-block:: python3

         if ak_is_group_member(request.user, name="<ADMIN_GROUP_NAME>"):
            yield "wazuh-admins"

   #. Click **Create**.

      .. thumbnail:: /images/single-sign-on/authentik/07-property-mapping-admin.png
         :title: Property Mapping Configuration
         :alt: authentik SAML Provider Property Mapping form with the Roles attribute name and an expression that yields wazuh-admins for the wazuh-administrators group.
         :align: center
         :width: 80%

#. Navigate to **Applications** > **Applications** and click **New Application** > **with New Provider** to create an application and provider pair.

   #. **Application**: Provide a descriptive **Application Name** (for example, ``Wazuh``) and use the following required configuration. Replace ``<WAZUH_DASHBOARD_URL>`` with the corresponding value.

      -  **Slug**: Provide a name or accept the auto-provided name.
      -  **Policy engine mode**: ``ANY``.
      -  **Launch URL** (under **UI Settings**): ``https://<WAZUH_DASHBOARD_URL>``
      -  Leave other values as default and click **Next** to proceed to the next step.

   #. **Choose a Provider type**: Select **SAML Provider** as the provider type.
   #. **Configure Provider**: Provide a name or accept the auto-provided name. Select an authorization flow, for example, ``default-provider-authorization-explicit-consent``, and add the following required configurations. Replace ``<WAZUH_DASHBOARD_URL>`` with the corresponding value.

      -  **ACS URL**: ``https://<WAZUH_DASHBOARD_URL>/_opendistro/_security/saml/acs``
      -  **Audience**: ``wazuh-saml``
      -  Expand **Advanced protocol settings** and configure the following:

         -  **Property Mappings**: add the Property Mapping you created in the previous section.
         -  **NameID Property Mapping**: select ``authentik default SAML Mapping: Username``. Wazuh uses this value as the username.
         -  **EntityID/Issuer override**: ``wazuh-saml``. This value must match ``idp.entity_id`` in ``/etc/wazuh-indexer/wazuh-indexer-security/config.yml``.
         -  **Service Provider Binding**: **Post**. authentik then sends the SAML response to the Wazuh dashboard with HTTP POST. Leave other values as default and click **Next** to proceed to the next step.

   #. **Configure Bindings**: Leave as default and click **Next** to proceed to the next step.
   #. **Review and Submit Application**: Review the configuration and click **Create Application**, then click **Finish**.

      .. thumbnail:: /images/single-sign-on/authentik/08-application-setup-step-1.png
         :title: Application Setup - Step 1
         :alt: authentik New application wizard, Application step with the Wazuh application name and the wazuh slug.
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/authentik/09-application-setup-step-2.png
         :title: Application Setup - Step 2
         :alt: authentik New application wizard, Application step with the ANY policy engine mode and the Launch URL under UI Settings.
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/authentik/10-application-setup-step-3.png
         :title: Application Setup - Step 3
         :alt: authentik New application wizard, Choose a Provider step with SAML Provider selected.
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/authentik/11-application-setup-step-4.png
         :title: Application Setup - Step 4
         :alt: authentik New application wizard, Configure Provider step with the authorization flow, the ACS URL, and the wazuh-saml audience.
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/authentik/12-application-setup-step-5.png
         :title: Application Setup - Step 5
         :alt: authentik New application wizard, Configure Provider step with Wazuh_Property_Map in the selected property mappings.
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/authentik/13-application-setup-step-6.png
         :title: Application Setup - Step 6
         :alt: authentik New application wizard, Configure Provider step with the Username mapping as the NameID property mapping.
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/authentik/14-application-setup-step-7.png
         :title: Application Setup - Step 7
         :alt: authentik New application wizard, Configure Provider step with wazuh-saml as the EntityID/Issuer override.
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/authentik/15-application-setup-step-8.png
         :title: Application Setup - Step 8
         :alt: authentik New application wizard, Review and Submit Application step with the Create Application button.
         :align: center
         :width: 80%

#. Download metadata file

   #. Navigate to **Applications** > **Providers** and click the name of the provider that you created in the previous section (for example, ``Provider for Wazuh``).
   #. Under **Related objects** > **Metadata**, click **Download**. Save the file as ``wazuh_authentik_meta.xml``. This downloaded file is your SAML Metadata file and it will be required in the next section.

      .. thumbnail:: /images/single-sign-on/authentik/16-download-provider-metadata.png
         :title: Download Metadata
         :alt: authentik Provider for Wazuh page with the metadata Download button under Related objects.
         :align: center
         :width: 80%

.. _indexer_configuration_authentik_admin:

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

#. Place the ``wazuh_authentik_meta.xml`` file within the ``/etc/wazuh-indexer/wazuh-indexer-security/`` directory. Set the file ownership to root:wazuh-indexer and the permissions to 640 using the following commands:

   .. code-block:: console

      # chown root:wazuh-indexer /etc/wazuh-indexer/wazuh-indexer-security/wazuh_authentik_meta.xml
      # chmod 640 /etc/wazuh-indexer/wazuh-indexer-security/wazuh_authentik_meta.xml

#. Edit the ``/etc/wazuh-indexer/wazuh-indexer-security/config.yml`` file and change the following values:

   -  Set the ``order`` in ``basic_internal_auth_domain`` to ``0``, and set the ``challenge`` flag to ``false``.
   -  Include a ``saml_auth_domain`` configuration under the ``authc`` section similar to the following:

   .. code-block:: yaml
      :emphasize-lines: 7,10,22,23,25-28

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
                    metadata_file: '/etc/wazuh-indexer/wazuh-indexer-security/wazuh_authentik_meta.xml'
                    entity_id: 'wazuh-saml'
                  sp:
                    entity_id: 'wazuh-saml'
                  kibana_url: https://<WAZUH_DASHBOARD_URL>
                  roles_key: Roles
                  exchange_key: 'b1d6dd32753374557dcf92e241.......'
              authentication_backend:
                type: noop

   Change the following parameters to their corresponding value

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

   .. code-block:: none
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

   Configure the ``roles_mapping.yml`` file to map the authentik property mapping to a Wazuh indexer role. In this example, it maps to the ``all_access`` role.

   .. code-block:: yaml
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

   .. code-block:: none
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

.. _dashboard_configuration_authentik_admin:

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

   #. Click **☰** to open the menu, and go to **Server management** > **API access control** > **Roles mapping**

      .. thumbnail:: /images/single-sign-on/authentik/17-wazuh-navigate-roles-mapping.png
         :title: Navigate to Server Management - Roles Mapping
         :alt: Wazuh dashboard API access control, Roles mapping tab with the Create Role mapping button.
         :align: center
         :width: 80%

   #. Click **Create Role mapping** and complete the empty fields with the following parameters:

      -  **Role mapping name**: Assign a name to the role mapping.
      -  **Roles**: Select ``administrator``.
      -  **Custom rules**: Click **Add new rule** to expand this field.
      -  **Auth context field:** ``backend_roles``
      -  **Search operation:** ``FIND``
      -  **Value:** Assign the yield value configured in the authentik property mapping configuration. In our case, this is ``wazuh-admins``.
      -  Click **Save role mapping** to save and map the backend role with Wazuh as *administrator*. If another identity provider already maps this backend role, the Wazuh dashboard rejects the new role mapping with error ``4005`` because the rule already exists. The existing role mapping also applies to authentik users.

      .. thumbnail:: /images/single-sign-on/authentik/18-wazuh-create-role-mapping-admin.png
         :title: Create Wazuh role mapping
         :alt: Wazuh dashboard Create new role mapping panel with the SSO-ADMIN name, the administrator role, and a backend_roles FIND wazuh-admins rule.
         :align: center
         :width: 80%

#. Edit the Wazuh dashboard configuration file.

   Add these configurations to ``/etc/wazuh-dashboard/opensearch_dashboards.yml``. We recommend that you back up this file before you carry out the configuration.

   .. code-block:: yaml

      opensearch_security.auth.multiple_auth_enabled: true
      opensearch_security.auth.type: ["basicauth","saml"]
      server.xsrf.allowlist: ["/_opendistro/_security/saml/acs", "/_opendistro/_security/saml/logout", "/_opendistro/_security/saml/acs/idpinitiated"]

#. Restart the Wazuh dashboard service using this command:

   .. code-block:: console

      # systemctl restart wazuh-dashboard

#. To test the configuration, go to your Wazuh dashboard URL, click **Log in with single sign-on**, and log in with your authentik account.

   To confirm the administrator role, go to **Server management** > **API access control** > **Roles mapping**. The page shows **Create Role mapping**.

Set up authentik single sign-on with read-only role
---------------------------------------------------

Follow these steps to give authentik users the read-only role in Wazuh:

#. :ref:`configuration_authentik_readonly`
#. :ref:`indexer_configuration_authentik_readonly`
#. :ref:`dashboard_configuration_authentik_readonly`

.. _configuration_authentik_readonly:

authentik configuration
^^^^^^^^^^^^^^^^^^^^^^^

#. Log in to authentik as an administrator and open the authentik **Admin interface**.
#. Create a new user

   #. Navigate to **Directory** > **Users** and click **New User**.
   #. Select **Internal User**, then set the **Username**, **Display Name** and **Email Address** of the user.
   #. Leave the other options as default and click **Create**.

      .. thumbnail:: /images/single-sign-on/authentik/19-create-user-form-readonly.png
         :title: Create user
         :alt: authentik Create New User dialog, Internal User Details step with the wazuh-readonly username, display name, and email address.
         :align: center
         :width: 80%

   #. Select the newly created user, click **Set password** to assign a password to the user.

      .. thumbnail:: /images/single-sign-on/authentik/20-set-user-password-readonly.png
         :title: Set password
         :alt: authentik user page for wazuh-readonly with the Set password button under Recovery.
         :align: center
         :width: 80%

#. Create a user group in authentik

   #. Navigate to **Directory** > **Groups** and click **New Group**
   #. Set a name for the group (for example, ``wazuh-ro-group``) and click **Create Group**.

      .. thumbnail:: /images/single-sign-on/authentik/21-create-group-readonly.png
         :title: Create Group
         :alt: authentik New Group dialog with the wazuh-ro-group group name and the Create Group button.
         :align: center
         :width: 80%

   #. Click the name of the newly created group and navigate to the **Users** tab.
   #. Click **Add Existing User**, select the previously created user, confirm the selection, and click **Assign**.

      .. thumbnail:: /images/single-sign-on/authentik/22-add-existing-user-readonly.png
         :title: Assign user to group - Step 1
         :alt: authentik wazuh-ro-group group, Users tab with the Add Existing User button.
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/authentik/23-select-existing-user-readonly.png
         :title: Assign user to group - Step 2
         :alt: authentik Select users dialog with the wazuh-readonly user selected and the Confirm button.
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/authentik/24-assign-additional-user-readonly.png
         :title: Assign user to group - Step 3
         :alt: authentik Assign Additional Users dialog with wazuh-readonly added and the Assign button.
         :align: center
         :width: 80%

#. Create a property mapping in authentik

   Navigate to **Customization** > **Property Mappings** and click **New Property Mapping**. Select **SAML Provider Property Mapping** and configure the following settings. If you have previously configured authentik with Wazuh administrator role, edit the existing **SAML Provider Property Mapping** instead:

   #. **Mapping Name**: Choose a descriptive name
   #. **SAML Attribute Name**: Roles
   #. **Friendly Name**: Leave blank.
   #. **Expression**: If you have previously configured authentik with Wazuh administrator role, add the expression below and click **Save Changes**. The yield value (``wazuh-readonly``) will be used later as the backend role in the Wazuh indexer configuration.

      .. code-block:: python3

         if ak_is_group_member(request.user, name="<ADMIN_GROUP_NAME>"):
            yield "wazuh-admins"
         elif ak_is_group_member(request.user, name="<READONLY_GROUP_NAME>"):
            yield "wazuh-readonly"

      If you are setting up authentik with Wazuh read-only role only, add the expression below and click **Create**. The yield value (``wazuh-readonly``) will be used later as the backend role in the Wazuh indexer configuration.

      .. code-block:: python3

         if ak_is_group_member(request.user, name="<READONLY_GROUP_NAME>"):
            yield "wazuh-readonly"

      Where

      -  ``<ADMIN_GROUP_NAME>`` is the group name of the administrator users.
      -  ``<READONLY_GROUP_NAME>`` is the group name of the read-only users.

      .. thumbnail:: /images/single-sign-on/authentik/25-property-mapping-readonly.png
         :title: Property Mapping Configuration
         :alt: authentik Edit SAML Provider Property Mapping dialog with an expression that yields wazuh-admins for wazuh-administrators and wazuh-readonly for wazuh-ro-group.
         :align: center
         :width: 80%

#. Navigate to **Applications** > **Applications** and click **New Application** > **with New Provider** to create an application and provider pair. Skip this step if you have previously configured authentik with Wazuh administrator role.

   #. **Application**: Provide a descriptive **Application Name** (for example, ``Wazuh``) and use the following required configuration. Replace ``<WAZUH_DASHBOARD_URL>`` with the corresponding value.

      -  **Slug**: Provide a name or accept the auto-provided name.
      -  **Policy engine mode**: ``ANY``.
      -  **Launch URL** (under **UI Settings**): ``https://<WAZUH_DASHBOARD_URL>``
      -  Leave other values as default and click **Next** to proceed to the next step.

   #. **Choose a Provider type**: Select SAML Provider as the provider type.
   #. **Configure Provider**: Provide a name or accept the auto-provided name. Select an authorization flow, for example, ``default-provider-authorization-explicit-consent``, and add the following required configurations. Replace ``<WAZUH_DASHBOARD_URL>`` with the corresponding value.

      -  **ACS URL**: ``https://<WAZUH_DASHBOARD_URL>/_opendistro/_security/saml/acs``
      -  **Audience**: ``wazuh-saml``
      -  Expand **Advanced protocol settings** and configure the following:

         -  **Property Mappings**: add the Property Mapping you created in the previous section.
         -  **NameID Property Mapping**: select ``authentik default SAML Mapping: Username``. Wazuh uses this value as the username.
         -  **EntityID/Issuer override**: ``wazuh-saml``. This value must match ``idp.entity_id`` in ``/etc/wazuh-indexer/wazuh-indexer-security/config.yml``.
         -  **Service Provider Binding**: **Post**. authentik then sends the SAML response to the Wazuh dashboard with HTTP POST. Leave other values as default and click **Next** to proceed to the next step.

   #. **Configure Bindings**: Leave as default and click **Next** to proceed to the next step.
   #. **Review and Submit Application**: Review the configuration and click **Create Application**, then click **Finish**.

      .. thumbnail:: /images/single-sign-on/authentik/08-application-setup-step-1.png
         :title: Application Setup - Step 1
         :alt: authentik New application wizard, Application step with the Wazuh application name and the wazuh slug.
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/authentik/09-application-setup-step-2.png
         :title: Application Setup - Step 2
         :alt: authentik New application wizard, Application step with the ANY policy engine mode and the Launch URL under UI Settings.
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/authentik/10-application-setup-step-3.png
         :title: Application Setup - Step 3
         :alt: authentik New application wizard, Choose a Provider step with SAML Provider selected.
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/authentik/11-application-setup-step-4.png
         :title: Application Setup - Step 4
         :alt: authentik New application wizard, Configure Provider step with the authorization flow, the ACS URL, and the wazuh-saml audience.
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/authentik/12-application-setup-step-5.png
         :title: Application Setup - Step 5
         :alt: authentik New application wizard, Configure Provider step with Wazuh_Property_Map in the selected property mappings.
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/authentik/13-application-setup-step-6.png
         :title: Application Setup - Step 6
         :alt: authentik New application wizard, Configure Provider step with the Username mapping as the NameID property mapping.
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/authentik/14-application-setup-step-7.png
         :title: Application Setup - Step 7
         :alt: authentik New application wizard, Configure Provider step with wazuh-saml as the EntityID/Issuer override.
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/authentik/15-application-setup-step-8.png
         :title: Application Setup - Step 8
         :alt: authentik New application wizard, Review and Submit Application step with the Create Application button.
         :align: center
         :width: 80%

#. Download metadata file

   #. Navigate to **Applications** > **Providers** and click the name of the provider that you created in the previous section (for example, ``Provider for Wazuh``).
   #. Under **Related objects** > **Metadata**, click **Download**. Save the file as ``wazuh_authentik_meta.xml``. This downloaded file is your SAML Metadata file and it will be required in the next section.

      .. thumbnail:: /images/single-sign-on/authentik/16-download-provider-metadata.png
         :title: Download Metadata
         :alt: authentik Provider for Wazuh page with the metadata Download button under Related objects.
         :align: center
         :width: 80%

.. _indexer_configuration_authentik_readonly:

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

#. Place the ``wazuh_authentik_meta.xml`` file within the ``/etc/wazuh-indexer/wazuh-indexer-security/`` directory. Set the file ownership to root:wazuh-indexer and the permissions to 640 using the following commands:

   .. code-block:: console

      # chown root:wazuh-indexer /etc/wazuh-indexer/wazuh-indexer-security/wazuh_authentik_meta.xml
      # chmod 640 /etc/wazuh-indexer/wazuh-indexer-security/wazuh_authentik_meta.xml

#. Edit the ``/etc/wazuh-indexer/wazuh-indexer-security/config.yml`` file and change the following values:

   -  Set the ``order`` in ``basic_internal_auth_domain`` to ``0``, and set the ``challenge`` flag to ``false``.
   -  Include a ``saml_auth_domain`` configuration under the ``authc`` section similar to the following:

   .. code-block:: yaml
      :emphasize-lines: 7,10,22,23,25-28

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
                    metadata_file: '/etc/wazuh-indexer/wazuh-indexer-security/wazuh_authentik_meta.xml'
                    entity_id: 'wazuh-saml'
                  sp:
                    entity_id: 'wazuh-saml'
                  kibana_url: https://<WAZUH_DASHBOARD_URL>
                  roles_key: Roles
                  exchange_key: 'b1d6dd32753374557dcf92e241.......'
              authentication_backend:
                type: noop

   Change the following parameters to their corresponding value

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

   .. code-block:: none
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

.. _dashboard_configuration_authentik_readonly:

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
   #. Under **Backend roles**, add the yield value in authentik configuration and click **Map** to confirm the action. In our case, the backend role is ``wazuh-readonly``.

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

      .. thumbnail:: /images/single-sign-on/authentik/17-wazuh-navigate-roles-mapping.png
         :title: Navigate to Server Management - Roles Mapping
         :alt: Wazuh dashboard API access control, Roles mapping tab with the Create Role mapping button.
         :align: center
         :width: 80%

   #. Click **Create Role mapping** and complete the empty fields with the following parameters:

      -  **Role mapping name**: Assign a name to the role mapping.
      -  **Roles**: Select ``readonly``.
      -  **Custom rules**: Click **Add new rule** to expand this field.
      -  **Auth context field:** ``backend_roles``
      -  **Search operation:** ``FIND``
      -  **Value:** Assign the yield value configured in the authentik property mapping configuration. In our case, this is ``wazuh-readonly``.
      -  Click **Save role mapping** to save and map the backend role with Wazuh as *read-only*. If another identity provider already maps this backend role, the Wazuh dashboard rejects the new role mapping with error ``4005`` because the rule already exists. The existing role mapping also applies to authentik users.

      .. thumbnail:: /images/single-sign-on/authentik/26-wazuh-create-role-mapping-readonly.png
         :title: Create Wazuh role mapping
         :alt: Wazuh dashboard Create new role mapping panel with the SSO-READONLY name, the readonly role, and a backend_roles FIND wazuh-readonly rule.
         :align: center
         :width: 80%

#. Edit the Wazuh dashboard configuration file.

   Add these configurations to ``/etc/wazuh-dashboard/opensearch_dashboards.yml``. We recommend that you back up this file before you carry out the configuration.

   .. code-block:: yaml

      opensearch_security.auth.multiple_auth_enabled: true
      opensearch_security.auth.type: ["basicauth","saml"]
      server.xsrf.allowlist: ["/_opendistro/_security/saml/acs", "/_opendistro/_security/saml/logout", "/_opendistro/_security/saml/acs/idpinitiated"]

#. Restart the Wazuh dashboard service using this command:

   .. code-block:: console

      systemctl restart wazuh-dashboard

#. To test the configuration, go to your Wazuh dashboard URL, click **Log in with single sign-on**, and log in with your authentik account.

   To confirm the read-only role, go to **Agents management** > **Summary**. The page lists the agents, and **Deploy new agent** is unavailable.
