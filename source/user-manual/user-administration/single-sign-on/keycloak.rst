.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Keycloak is an open source identity and access management tool. Learn more about it and the administrator role in this section of the Wazuh documentation.

Keycloak
========

`Keycloak <https://www.keycloak.org/>`__ is an open source identity and access management tool. It provides user federation, strong authentication, user management, and fine-grained authorization for modern applications and services. In this guide, we integrate the Keycloak IdP to authenticate users into the Wazuh platform.

Learn how to create administrator and read-only roles on Keycloak and map them with Wazuh in the sections below.

.. contents::
   :local:
   :depth: 1
   :backlinks: none

.. _keycloak_admin_role_setup:

Set up Keycloak single sign-on with administrator role
------------------------------------------------------

Follow these steps to give Keycloak users the administrator role in Wazuh:

#. :ref:`configuration_keycloak_admin`
#. :ref:`indexer_configuration_keycloak_admin`
#. :ref:`dashboard_configuration_keycloak_admin`

.. _configuration_keycloak_admin:

Keycloak configuration
^^^^^^^^^^^^^^^^^^^^^^

#. Create a new realm.

   Log in to the Keycloak admin console and click **Manage realms** > **Create realm**. Enter a name in the **Realm name** field. In our case, the name is ``Wazuh``. Click **Create** to apply this configuration.

   .. thumbnail:: /images/single-sign-on/keycloak/01-create-realm-form.png
      :title: Create a new realm
      :alt: Keycloak admin console, Create realm form with the Wazuh realm name
      :align: center
      :width: 80%

#. Create a new client.

   In the newly created realm, navigate to **Clients** > **Create client** and  modify the following parameters:

   -  **Client type**: select ``SAML`` from the drop-down menu.
   -  **Client ID**: input ``wazuh-saml``. This is the ``SP Entity ID`` value which will be used later in the Wazuh indexer configuration.

   You can leave the rest of the values as default. Click **Next** and **Save** to apply the configuration.

   .. thumbnail:: /images/single-sign-on/keycloak/02-create-client-form.png
      :title: Create a new client
      :alt: Keycloak admin console, Create client form with SAML client type and the wazuh-saml client ID
      :align: center
      :width: 80%

#. Configure client settings:

   #. Navigate to **Clients** > **Settings** and turn on **Enabled**. Complete the section with these parameters:

      -  **Client ID**: ``wazuh-saml``
      -  **Name**: ``Wazuh SSO``
      -  **Valid redirect URIs**: ``https://<WAZUH_DASHBOARD_URL>/*``
      -  **IDP-Initiated SSO URL name**: ``wazuh-dashboard``
      -  **Name ID format**: ``username``
      -  **Force POST binding**: ``ON``
      -  **Include AuthnStatement**: ``ON``
      -  **Sign documents**: ``ON``
      -  **Sign assertions**: ``ON``
      -  **Signature algorithm**: ``RSA_SHA256``
      -  **SAML signature key name**: ``KEY_ID``
      -  **Canonicalization method**: ``EXCLUSIVE``
      -  **Front channel logout**: ``ON``

      Replace the ``<WAZUH_DASHBOARD_URL>`` field with the corresponding URL of your Wazuh dashboard instance.

      The configuration must be similar to the highlighted blue rectangles:

      .. thumbnail:: /images/single-sign-on/keycloak/03-client-settings-general-access.png
         :title: Configure client settings
         :alt: Keycloak client Settings tab with the general and access settings for wazuh-saml
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/keycloak/04-client-settings-saml-capabilities.png
         :title: Configure client settings
         :alt: Keycloak client Settings tab with the SAML capabilities options
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/keycloak/05-client-signature-encryption-settings.png
         :title: Configure client settings
         :alt: Keycloak client Signature and Encryption settings with Sign documents and Sign assertions on, EXCLUSIVE canonicalization
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/keycloak/06-client-logout-settings.png
         :title: Configure client settings
         :alt: Keycloak client Settings, Logout settings with Front channel logout turned on and the Save button
         :align: center
         :width: 80%

      You can leave the rest of the values as default. Click **Save** to apply the configuration.

   #. Navigate to **Clients** > **Keys** and complete the section with these parameters:

      -  **Client signature required**: ``Off``. Click **Yes** in the confirmation dialog.

      .. thumbnail:: /images/single-sign-on/keycloak/07-client-keys-signature-required.png
         :title: Client signature required
         :alt: Keycloak wazuh-saml client Keys tab with the Client signature required toggle off
         :align: center
         :width: 80%

   #. Navigate to **Clients** > **Advanced** > **Fine Grain SAML Endpoint Configuration** and complete the section with these parameters:

      -  **Assertion Consumer Service POST Binding URL**: ``https://<WAZUH_DASHBOARD_URL>/_opendistro/_security/saml/acs/idpinitiated``
      -  **Logout Service Redirect Binding URL**: ``https://<WAZUH_DASHBOARD_URL>``

      .. thumbnail:: /images/single-sign-on/keycloak/08-fine-grain-saml-endpoint.png
         :title: Fine Grain SAML Endpoint Configuration
         :alt: Keycloak client Fine Grain SAML Endpoint Configuration with the assertion consumer and logout URLs filled in
         :align: center
         :width: 80%

      You can leave the rest of the values as default. Click **Save** to apply the configuration.

#. Create a new role

   Navigate to **Realm roles** > **Create role** and complete the section with these parameters:

   -  **Role name**: Input ``wazuh-admins``. This will be our backend role in the Wazuh indexer configuration.

   .. thumbnail:: /images/single-sign-on/keycloak/09-create-wazuh-admins-role.png
      :title: Create a new role
      :alt: Keycloak Create role form with the wazuh-admins role name
      :align: center
      :width: 80%

   Click **Save** to apply the configuration.

#. Create a new user

   #. Navigate to **Users** > **Add user** and fill in the **Username**, **Email**, **First name**, and **Last name** fields. Keycloak asks for the email and name at the user's first sign-in if they're empty.

      .. thumbnail:: /images/single-sign-on/keycloak/10-create-user-form.png
         :title: Create a new user
         :alt: Keycloak Create user form with the wazuh-sso-admin username and the Create button
         :align: center
         :width: 80%

      Click **Create** to apply the configuration.

   #. Navigate to **Users** > **Credentials** > **Set password** and input a password for the newly created user. Turn **Temporary** off, so Keycloak doesn't ask the user to change the password at the first sign-in. You will use these credentials to log in to the Wazuh dashboard.

      .. thumbnail:: /images/single-sign-on/keycloak/11-user-credentials-set-password.png
         :title: Set password
         :alt: Keycloak user details, Credentials tab for wazuh-sso-admin with the Reset password button
         :align: center
         :width: 80%

      Click **Save** to apply the configuration.

#. Create a new group and assign the user.

   #. Go to **Groups** > **Create group** and assign a name to the group. In our case, this is **Wazuh-admins**. The group name can differ from the role name. The **Role list** mapper in step 7 sends the realm role, ``wazuh-admins``, not the group name.

      .. thumbnail:: /images/single-sign-on/keycloak/12-create-wazuh-admins-group.png
         :title: Create a new group
         :alt: Keycloak Create a group dialog with the Wazuh-admins group name and the Create button
         :align: center
         :width: 80%

   #. Click the newly created group, navigate to **Members** > **Add member** and select the user created in the previous step. Click **Add** to add it to the group.

      .. thumbnail:: /images/single-sign-on/keycloak/13-add-member-dialog.png
         :title: Add member
         :alt: Keycloak Add member dialog for the Wazuh-admins group with the wazuh-sso-admin user selected
         :align: center
         :width: 80%

   #. In the newly created group details, go to **Role Mapping** > **Assign role** > **Realm roles** and select the ``wazuh-admins`` role created in step 4. Click **Assign** to apply the configuration.

      .. thumbnail:: /images/single-sign-on/keycloak/14-role-list-mappers-tab.png
         :title: Assign role
         :alt: Keycloak role_list client scope, Mappers tab with no mappers and the Configure a new mapper button
         :align: center
         :width: 80%

#. Configure protocol mapper.

   #. Navigate to **Client scopes** > **role_list** > **Mappers**. Click the ⋮ icon on the **role list** row and select **Delete**. Keycloak sends the roles through only one Role list mapper per client, so the built-in mapper can replace the one you add next.

      .. thumbnail:: /images/single-sign-on/keycloak/15-delete-built-in-role-list-mapper.png
         :title: Delete the built-in role list mapper
         :alt: Keycloak admin console, role_list client scope Mappers tab with the Delete option for the built-in role list mapper
         :align: center
         :width: 80%

   #. Navigate to **Client scopes** > **role_list** > **Mappers** > **Configure a new mapper**.

      .. thumbnail:: /images/single-sign-on/keycloak/16-configure-new-mapper-button.png
         :title: Configure a new mapper
         :alt: Keycloak role_list client scope, Mappers tab with the Configure a new mapper button
         :align: center
         :width: 80%

   #. Select **Role list** from the list as seen below:

      .. thumbnail:: /images/single-sign-on/keycloak/17-select-role-list-mapper.png
         :title: Select Role list
         :alt: Keycloak Configure a new mapper dialog with the Role list mapper highlighted
         :align: center
         :width: 80%

   #. Complete the **Add mapper** section with these parameters:

      -  **Mapper type:** ``Role list``
      -  **Name:** ``wazuhRoleKey``. You can use any name here.
      -  **Role attribute name**: ``Roles``. This will be the ``roles_key`` on the Wazuh indexer configuration.
      -  **SAML Attribute NameFormat**: ``Basic``
      -  **Single Role Attribute**: ``On``

      .. thumbnail:: /images/single-sign-on/keycloak/18-add-mapper-form.png
         :title: Complete the Add mapper section
         :alt: Keycloak Add mapper form with the Role list type, wazuhRoleKey name and Roles attribute
         :align: center
         :width: 80%

      Click **Save** to apply the configuration.

#. Note the necessary parameters from the SAML settings of Keycloak.

   #. The parameters already obtained during the integration are:

      -  ``sp.entity_id``: ``wazuh-saml``
      -  ``roles_key``: ``Roles``
      -  ``kibana_url``: ``https://<WAZUH_DASHBOARD_URL>``
      -  ``backend_roles``: ``wazuh-admins``

   #. To obtain the remaining parameters

      #. Navigate to **Clients** and select the name of your client. In our case, this is **wazuh-saml**.
      #. Navigate to **Action** > **Download adapter config**, and ensure the Format option is **mod-auth-mellon**.
      #. Click **Download** to download the remaining files.

      .. thumbnail:: /images/single-sign-on/keycloak/19-download-adaptor-config-dialog.png
         :title: Download adaptor config
         :alt: Keycloak client Download adaptor configs dialog with the mod-auth-mellon format option and Download button
         :align: center
         :width: 80%

   #. The downloaded files contain the ``idp-metadata.xml`` file and the ``sp-metadata.xml`` file.

      -  The ``idp.entityID`` parameter is in the ``idp-metadata.xml`` file.

      .. code-block:: xml

         <?xml version="1.0" ?>
         <md:EntityDescriptor xmlns="urn:oasis:names:tc:SAML:2.0:metadata" xmlns:md="urn:oasis:names:tc:SAML:2.0:metadata" xmlns:saml="urn:oasis:names:tc:SAML:2.0:assertion" xmlns:ds="http://www.w3.org/2000/09/xmldsig#" entityID="http://192.168.71.1:8080/realms/Wazuh">
            <md:IDPSSODescriptor WantAuthnRequestsSigned="true" protocolSupportEnumeration="urn:oasis:names:tc:SAML:2.0:protocol">
               <md:KeyDescriptor use="signing">
                  <ds:KeyInfo>
                     <ds:KeyName>L_Lh54IIhaSgYbX-weMcBYd0qMhDDNLdyz9k38BzZOI</ds:KeyName>
                     <ds:X509Data>
                        <ds:X509Certificate>MIICmTCCAYECBgGhgW1RVDANBgkqhkiG9w0BAQsFADAQMQ4wDAYDVQQDDAVXYXp1aDAeFw0yNjEwMjgwNzMxMjdaFw0zNjEwMjgwNzMzMDdaMBAxDjAMBgNVBAMMBVdhenVoMIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAr430D4PxRaMrj7Wht1DyOO1Nd5SQMo1+4dYdnDK/xJ7coe94tBuCpLLs6FepcBluwe5RGMWaxsmIcE67SUXLfyKEX5ZfjEjnUh6qxJ15ahNwr/+Q0FRvpkgr/dY+1fgO6CRRKTFSg3YVV3e9LdsmEqMr8sz2PEDM7vmImnQHeVJq1tcUTotuY8nTJhGOOgvzo1AVvUAPUx9YsVeyRlVIQwDNluPbVFKejgRkC1QcUIIkwBYEpTfSj3g4T12u3c9A9ZUKFenRkh48pXJGY3m5lvOs13QRouTMaL8N2AmwNtIkNXfS4TsFOvJksKgNIbsIy2Gd+ndZEvU6komQK2t6PwIDAQABMA0GCSqGSIb3DQEBCwUAA4IBAQBQB8haXQXPlsCCM1d6ugRikJOfz7qNnD66QLQNWECGcs18GAV/F1nuh600ZvRBfO95x0PaSzVQifCQXnVRwgpWSNuuqZaK5+6ap3I9QJR5NM7z0z3X4YDfL9aSnq98/08i+5VX09uijIKHkVSIp6Tx/bqhkvkPArgBiR5+ZNu+c/BH+JTLNZcmkyYHuZQK6KEIfHUPnW8g/CtfqJ89VMUBK0M4MF7j2AI0nxaShN1QWlMLfQLCJUA2Iw35do4AKn2hbMtKH09Ucs+A5g6l7SXAeugloVB+WiGd+jKoyCZAPPaDYjcVtpO2AP8LZNmPB3J5NVHscQ7vaVMDdAvdAMrr</ds:X509Certificate>
                     </ds:X509Data>
                  </ds:KeyInfo>
               </md:KeyDescriptor>
               <md:ArtifactResolutionService Binding="urn:oasis:names:tc:SAML:2.0:bindings:SOAP" Location="http://192.168.71.1:8080/realms/Wazuh/protocol/saml/resolve" index="0"/>
               <md:SingleLogoutService Binding="urn:oasis:names:tc:SAML:2.0:bindings:HTTP-POST" Location="http://192.168.71.1:8080/realms/Wazuh/protocol/saml"/>
               <md:SingleLogoutService Binding="urn:oasis:names:tc:SAML:2.0:bindings:HTTP-Redirect" Location="http://192.168.71.1:8080/realms/Wazuh/protocol/saml"/>
               <md:SingleLogoutService Binding="urn:oasis:names:tc:SAML:2.0:bindings:HTTP-Artifact" Location="http://192.168.71.1:8080/realms/Wazuh/protocol/saml"/>
               <md:SingleLogoutService Binding="urn:oasis:names:tc:SAML:2.0:bindings:SOAP" Location="http://192.168.71.1:8080/realms/Wazuh/protocol/saml"/>
               <md:NameIDFormat>urn:oasis:names:tc:SAML:2.0:nameid-format:persistent</md:NameIDFormat>
               <md:NameIDFormat>urn:oasis:names:tc:SAML:2.0:nameid-format:transient</md:NameIDFormat>
               <md:NameIDFormat>urn:oasis:names:tc:SAML:1.1:nameid-format:unspecified</md:NameIDFormat>
               <md:NameIDFormat>urn:oasis:names:tc:SAML:1.1:nameid-format:emailAddress</md:NameIDFormat>
               <md:SingleSignOnService Binding="urn:oasis:names:tc:SAML:2.0:bindings:HTTP-POST" Location="http://192.168.71.1:8080/realms/Wazuh/protocol/saml"/>
               <md:SingleSignOnService Binding="urn:oasis:names:tc:SAML:2.0:bindings:HTTP-Redirect" Location="http://192.168.71.1:8080/realms/Wazuh/protocol/saml"/>
               <md:SingleSignOnService Binding="urn:oasis:names:tc:SAML:2.0:bindings:SOAP" Location="http://192.168.71.1:8080/realms/Wazuh/protocol/saml"/>
               <md:SingleSignOnService Binding="urn:oasis:names:tc:SAML:2.0:bindings:HTTP-Artifact" Location="http://192.168.71.1:8080/realms/Wazuh/protocol/saml"/>
            </md:IDPSSODescriptor>
         </md:EntityDescriptor>

.. _indexer_configuration_keycloak_admin:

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

#. Place the ``idp-metadata.xml`` and ``sp-metadata.xml`` files within the ``/etc/wazuh-indexer/wazuh-indexer-security/`` directory. Set the file ownership to root:wazuh-indexer and the permissions to 640 using the following commands:

   .. code-block:: console

      # chown root:wazuh-indexer /etc/wazuh-indexer/wazuh-indexer-security/idp-metadata.xml

      # chown root:wazuh-indexer /etc/wazuh-indexer/wazuh-indexer-security/sp-metadata.xml
      # chmod 640 /etc/wazuh-indexer/wazuh-indexer-security/idp-metadata.xml
      # chmod 640 /etc/wazuh-indexer/wazuh-indexer-security/sp-metadata.xml

#. Edit the ``/etc/wazuh-indexer/wazuh-indexer-security/config.yml`` file and change the following values:

   -  Set the ``order`` in ``basic_internal_auth_domain`` to ``0``, and set the ``challenge`` flag to ``false``.
   -  Include a ``saml_auth_domain`` configuration under the ``authc`` section similar to the following:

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
                    metadata_file: '/etc/wazuh-indexer/wazuh-indexer-security/idp-metadata.xml'
                    entity_id: 'http://<KEYCLOAK_URL>:<KEYCLOAK_PORT>/realms/Wazuh'
                  sp:
                    entity_id: wazuh-saml
                    metadata_file: /etc/wazuh-indexer/wazuh-indexer-security/sp-metadata.xml
                  kibana_url: https://<WAZUH_DASHBOARD_URL>
                  roles_key: Roles
                  exchange_key: 'b1d6dd32753374557dcf92e241.......'
              authentication_backend:
                type: noop

   Change the following parameters to their corresponding value

   -  ``idp.metadata_file``
   -  ``idp.entity_id``
   -  ``sp.entity_id``
   -  ``sp.metadata_file``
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

   Configure the ``roles_mapping.yml`` file to map the Keycloak realm role to a Wazuh indexer role. In this example, it maps to the ``all_access`` role.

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

.. _dashboard_configuration_keycloak_admin:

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

      .. thumbnail:: /images/single-sign-on/keycloak/20-wazuh-role-mapping.png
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
      -  **Value:** Assign the value of the realm role in Keycloak configuration. In our case, this is ``wazuh-admins``.
      -  Click **Save role mapping** to save and map the backend role with Wazuh as *administrator*.

      .. thumbnail:: /images/single-sign-on/keycloak/21-create-wazuh-role-mapping.png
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

   To test the configuration, go to your Wazuh dashboard URL, click **Log in with single sign-on**, and log in with your Keycloak account.

   To confirm the administrator role, go to **Server management** > **API access control** > **Roles mapping**. The page shows **Create Role mapping**.

Set up Keycloak single sign-on with read-only role
--------------------------------------------------

Follow these steps to give Keycloak users the read-only role in Wazuh:

If you already completed :ref:`keycloak_admin_role_setup`, use the same Wazuh realm and ``wazuh-saml`` client. Skip steps 1, 2, 3, 7, and 8 of :ref:`configuration_keycloak_ro`, and start at step 4, Create a new role. Skip :ref:`indexer_configuration_keycloak_ro`, because the ``saml_auth_domain`` is already in place. In :ref:`dashboard_configuration_keycloak_ro`, complete steps 1, 2, and 5.

#. :ref:`configuration_keycloak_ro`
#. :ref:`indexer_configuration_keycloak_ro`
#. :ref:`dashboard_configuration_keycloak_ro`

.. _configuration_keycloak_ro:

Keycloak configuration
^^^^^^^^^^^^^^^^^^^^^^

#. Create a new realm.

   Log in to the Keycloak admin console and click **Manage realms** > **Create realm**. Enter a name in the **Realm name** field. In our case, the name is ``Wazuh``. Click **Create** to apply this configuration.

   .. thumbnail:: /images/single-sign-on/keycloak/01-create-realm-form.png
      :title: Create a new realm
      :alt: Keycloak admin console, Create realm form with the Wazuh realm name
      :align: center
      :width: 80%

#. Create a new client.

   In the newly created realm, navigate to **Clients** > **Create client** and  modify the following parameters:

   -  **Client type**: select ``SAML`` from the drop-down menu.
   -  **Client ID**: input ``wazuh-saml``. This is the ``SP Entity ID`` value which will be used later in the Wazuh indexer configuration.

   You can leave the rest of the values as default. Click **Next** and **Save** to apply the configuration.

   .. thumbnail:: /images/single-sign-on/keycloak/02-create-client-form.png
      :title: Create a new client
      :alt: Keycloak admin console, Create client form with SAML client type and the wazuh-saml client ID
      :align: center
      :width: 80%

#. Configure client settings:

   #. Navigate to **Clients** > **Settings** and turn on **Enabled**. Complete the section with these parameters:

      -  **Client ID**: ``wazuh-saml``
      -  **Name**: ``Wazuh SSO``
      -  **Valid redirect URIs**: ``https://<WAZUH_DASHBOARD_URL>/*``
      -  **IDP-Initiated SSO URL name**: ``wazuh-dashboard``
      -  **Name ID format**: ``username``
      -  **Force POST binding**: ``ON``
      -  **Include AuthnStatement**: ``ON``
      -  **Sign documents**: ``ON``
      -  **Sign assertions**: ``ON``
      -  **Signature algorithm**: ``RSA_SHA256``
      -  **SAML signature key name**: ``KEY_ID``
      -  **Canonicalization method**: ``EXCLUSIVE``
      -  **Front channel logout**: ``ON``

      Replace the ``<WAZUH_DASHBOARD_URL>`` field with the corresponding URL of your Wazuh dashboard instance.

      The configuration must be similar to the highlighted blue rectangles:

      .. thumbnail:: /images/single-sign-on/keycloak/03-client-settings-general-access.png
         :title: Configure client settings
         :alt: Keycloak client Settings tab with the general and access settings for wazuh-saml
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/keycloak/04-client-settings-saml-capabilities.png
         :title: Configure client settings
         :alt: Keycloak client Settings tab with the SAML capabilities options
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/keycloak/05-client-signature-encryption-settings.png
         :title: Configure client settings
         :alt: Keycloak client Signature and Encryption settings with Sign documents and Sign assertions on, EXCLUSIVE canonicalization
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/keycloak/06-client-logout-settings.png
         :title: Configure client settings
         :alt: Keycloak client Settings, Logout settings with Front channel logout turned on and the Save button
         :align: center
         :width: 80%

      You can leave the rest of the values as default. Click **Save** to apply the configuration.

   #. Navigate to **Clients** > **Keys** and complete the section with these parameters:

      -  **Client signature required**: ``Off``. Click **Yes** in the confirmation dialog.

      .. thumbnail:: /images/single-sign-on/keycloak/07-client-keys-signature-required.png
         :title: Client signature required
         :alt: Keycloak wazuh-saml client Keys tab with the Client signature required toggle off
         :align: center
         :width: 80%

   #. Navigate to **Clients** > **Advanced** > **Fine Grain SAML Endpoint Configuration** and complete the section with these parameters:

      -  **Assertion Consumer Service POST Binding URL**: ``https://<WAZUH_DASHBOARD_URL>/_opendistro/_security/saml/acs/idpinitiated``
      -  **Logout Service Redirect Binding URL**: ``https://<WAZUH_DASHBOARD_URL>``

      .. thumbnail:: /images/single-sign-on/keycloak/08-fine-grain-saml-endpoint.png
         :title: Fine Grain SAML Endpoint Configuration
         :alt: Keycloak client Fine Grain SAML Endpoint Configuration with the ACS POST and Logout redirect URLs
         :align: center
         :width: 80%

      You can leave the rest of the values as default. Click **Save** to apply the configuration.

#. Create a new role

   Navigate to **Realm roles** > **Create role** and complete the section with these parameters:

   -  **Role name**: Input ``wazuh-readonly``. This will be our backend role in the Wazuh indexer configuration.

   .. thumbnail:: /images/single-sign-on/keycloak/22-create-wazuh-readonly-role.png
      :title: Create a new role
      :alt: Keycloak Create role form with the wazuh-admins role name
      :align: center
      :width: 80%

   Click **Save** to apply the configuration.

#. Create a new user

   #. Navigate to **Users** > **Add user** and fill in the **Username**, **Email**, **First name**, and **Last name** fields. Keycloak asks for the email and name at the user's first sign-in if they're empty.

      .. thumbnail:: /images/single-sign-on/keycloak/23-create-user-form-readonly.png
         :title: Create a new user
         :alt: Keycloak Create user form with the wazuh-sso-readonly username and the Create button
         :align: center
         :width: 80%

      Click **Create** to apply the configuration.

   #. Navigate to **Users** > **Credentials** > **Set password** and input a password for the newly created user. Turn **Temporary** off, so Keycloak doesn't ask the user to change the password at the first sign-in. You will use these credentials to log in to the Wazuh dashboard.

      .. thumbnail:: /images/single-sign-on/keycloak/24-user-credentials-readonly.png
         :title: Set password
         :alt: Keycloak user details, Credentials tab for wazuh-sso-readonly with the Reset password button
         :align: center
         :width: 80%

      Click **Save** to apply the configuration.

#. Create a new group and assign the user.

   #. Go to **Groups** > **Create group** and assign a name to the group. In our case, this is **Wazuh read only**. The group name can differ from the role name. The **Role list** mapper in step 7 sends the realm role, ``wazuh-readonly``, not the group name.

      .. thumbnail:: /images/single-sign-on/keycloak/25-create-wazuh-read-only-group.png
         :title: Create a new group
         :alt: Keycloak Create a group dialog with the Wazuh read only group name and the Create button
         :align: center
         :width: 80%

   #. Click the newly created group, navigate to **Members** > **Add member** and select the user created in the previous step. Click **Add** to add it to the group.

      .. thumbnail:: /images/single-sign-on/keycloak/26-add-member-readonly-group.png
         :title: Add member
         :alt: Keycloak Add member dialog for the Wazuh read only group with the wazuh-sso-readonly user selected
         :align: center
         :width: 80%

   #. In the newly created group details, go to **Role Mapping** > **Assign role** > **Realm roles** and select the ``wazuh-readonly`` role created in step 4. Click **Assign** to apply the configuration.

      .. thumbnail:: /images/single-sign-on/keycloak/27-role-list-mappers-tab-readonly.png
         :title: Assign role
         :alt: Keycloak role_list client scope, Mappers tab with no mappers and the Configure a new mapper button
         :align: center
         :width: 80%

#. Configure protocol mapper.

   #. Navigate to **Client scopes** > **role_list** > **Mappers**. Click the ⋮ icon on the **role list** row and select **Delete**. Keycloak sends the roles through only one Role list mapper per client, so the built-in mapper can replace the one you add next.

      .. thumbnail:: /images/single-sign-on/keycloak/15-delete-built-in-role-list-mapper.png
         :title: Delete the built-in role list mapper
         :alt: Keycloak admin console, role_list client scope Mappers tab with the Delete option for the built-in role list mapper
         :align: center
         :width: 80%

   #. Navigate to **Client scopes** > **role_list** > **Mappers** > **Configure a new mapper**.

      .. thumbnail:: /images/single-sign-on/keycloak/16-configure-new-mapper-button.png
         :title: Configure a new mapper
         :alt: Keycloak role_list client scope, Mappers tab with the Configure a new mapper button
         :align: center
         :width: 80%

   #. Select **Role list** from the list as seen below:

      .. thumbnail:: /images/single-sign-on/keycloak/17-select-role-list-mapper.png
         :title: Select Role list
         :alt: Keycloak Configure a new mapper dialog with the Role list mapper highlighted
         :align: center
         :width: 80%

   #. Complete the **Add mapper** section with these parameters:

      -  **Mapper type:** ``Role list``
      -  **Name:** ``wazuhRoleKey``. You can use any name here.
      -  **Role attribute name**: ``Roles``. This will be the ``roles_key`` on the Wazuh indexer configuration.
      -  **SAML Attribute NameFormat**: ``Basic``
      -  **Single Role Attribute**: ``On``

      .. thumbnail:: /images/single-sign-on/keycloak/18-add-mapper-form.png
         :title: Complete the Add mapper section
         :alt: Keycloak Add mapper form with the Role list type, wazuhRoleKey name and Roles attribute
         :align: center
         :width: 80%

      Click **Save** to apply the configuration.

#. Note the necessary parameters from the SAML settings of Keycloak.

   #. The parameters already obtained during the integration are:

      -  ``sp.entity_id``: ``wazuh-saml``
      -  ``roles_key``: ``Roles``
      -  ``kibana_url``: ``https://<WAZUH_DASHBOARD_URL>``
      -  ``backend_roles``: ``wazuh-readonly``

   #. To obtain the remaining parameters

      #. Navigate to **Clients** and select the name of your client. In our case, this is **wazuh-saml**.
      #. Navigate to **Action** > **Download adapter config**, and ensure the Format option is **mod-auth-mellon**.
      #. Click **Download** to download the remaining files.

      .. thumbnail:: /images/single-sign-on/keycloak/19-download-adaptor-config-dialog.png
         :title: Download adaptor config
         :alt: Keycloak client Download adaptor configs dialog with the mod-auth-mellon format option and Download button
         :align: center
         :width: 80%

   #. The downloaded files contain the ``idp-metadata.xml`` file and the ``sp-metadata.xml`` file.

      -  The ``idp.entityID`` parameter is in the ``idp-metadata.xml`` file.

      .. code-block:: xml

         <?xml version="1.0" ?>
         <md:EntityDescriptor xmlns="urn:oasis:names:tc:SAML:2.0:metadata" xmlns:md="urn:oasis:names:tc:SAML:2.0:metadata" xmlns:saml="urn:oasis:names:tc:SAML:2.0:assertion" xmlns:ds="http://www.w3.org/2000/09/xmldsig#" entityID="http://192.168.71.1:8080/realms/Wazuh">
            <md:IDPSSODescriptor WantAuthnRequestsSigned="true" protocolSupportEnumeration="urn:oasis:names:tc:SAML:2.0:protocol">
               <md:KeyDescriptor use="signing">
                  <ds:KeyInfo>
                     <ds:KeyName>L_Lh54IIhaSgYbX-weMcBYd0qMhDDNLdyz9k38BzZOI</ds:KeyName>
                     <ds:X509Data>
                        <ds:X509Certificate>MIICmTCCAYECBgGhgW1RVDANBgkqhkiG9w0BAQsFADAQMQ4wDAYDVQQDDAVXYXp1aDAeFw0yNjEwMjgwNzMxMjdaFw0zNjEwMjgwNzMzMDdaMBAxDjAMBgNVBAMMBVdhenVoMIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAr430D4PxRaMrj7Wht1DyOO1Nd5SQMo1+4dYdnDK/xJ7coe94tBuCpLLs6FepcBluwe5RGMWaxsmIcE67SUXLfyKEX5ZfjEjnUh6qxJ15ahNwr/+Q0FRvpkgr/dY+1fgO6CRRKTFSg3YVV3e9LdsmEqMr8sz2PEDM7vmImnQHeVJq1tcUTotuY8nTJhGOOgvzo1AVvUAPUx9YsVeyRlVIQwDNluPbVFKejgRkC1QcUIIkwBYEpTfSj3g4T12u3c9A9ZUKFenRkh48pXJGY3m5lvOs13QRouTMaL8N2AmwNtIkNXfS4TsFOvJksKgNIbsIy2Gd+ndZEvU6komQK2t6PwIDAQABMA0GCSqGSIb3DQEBCwUAA4IBAQBQB8haXQXPlsCCM1d6ugRikJOfz7qNnD66QLQNWECGcs18GAV/F1nuh600ZvRBfO95x0PaSzVQifCQXnVRwgpWSNuuqZaK5+6ap3I9QJR5NM7z0z3X4YDfL9aSnq98/08i+5VX09uijIKHkVSIp6Tx/bqhkvkPArgBiR5+ZNu+c/BH+JTLNZcmkyYHuZQK6KEIfHUPnW8g/CtfqJ89VMUBK0M4MF7j2AI0nxaShN1QWlMLfQLCJUA2Iw35do4AKn2hbMtKH09Ucs+A5g6l7SXAeugloVB+WiGd+jKoyCZAPPaDYjcVtpO2AP8LZNmPB3J5NVHscQ7vaVMDdAvdAMrr</ds:X509Certificate>
                     </ds:X509Data>
                  </ds:KeyInfo>
               </md:KeyDescriptor>
               <md:ArtifactResolutionService Binding="urn:oasis:names:tc:SAML:2.0:bindings:SOAP" Location="http://192.168.71.1:8080/realms/Wazuh/protocol/saml/resolve" index="0"/>
               <md:SingleLogoutService Binding="urn:oasis:names:tc:SAML:2.0:bindings:HTTP-POST" Location="http://192.168.71.1:8080/realms/Wazuh/protocol/saml"/>
               <md:SingleLogoutService Binding="urn:oasis:names:tc:SAML:2.0:bindings:HTTP-Redirect" Location="http://192.168.71.1:8080/realms/Wazuh/protocol/saml"/>
               <md:SingleLogoutService Binding="urn:oasis:names:tc:SAML:2.0:bindings:HTTP-Artifact" Location="http://192.168.71.1:8080/realms/Wazuh/protocol/saml"/>
               <md:SingleLogoutService Binding="urn:oasis:names:tc:SAML:2.0:bindings:SOAP" Location="http://192.168.71.1:8080/realms/Wazuh/protocol/saml"/>
               <md:NameIDFormat>urn:oasis:names:tc:SAML:2.0:nameid-format:persistent</md:NameIDFormat>
               <md:NameIDFormat>urn:oasis:names:tc:SAML:2.0:nameid-format:transient</md:NameIDFormat>
               <md:NameIDFormat>urn:oasis:names:tc:SAML:1.1:nameid-format:unspecified</md:NameIDFormat>
               <md:NameIDFormat>urn:oasis:names:tc:SAML:1.1:nameid-format:emailAddress</md:NameIDFormat>
               <md:SingleSignOnService Binding="urn:oasis:names:tc:SAML:2.0:bindings:HTTP-POST" Location="http://192.168.71.1:8080/realms/Wazuh/protocol/saml"/>
               <md:SingleSignOnService Binding="urn:oasis:names:tc:SAML:2.0:bindings:HTTP-Redirect" Location="http://192.168.71.1:8080/realms/Wazuh/protocol/saml"/>
               <md:SingleSignOnService Binding="urn:oasis:names:tc:SAML:2.0:bindings:SOAP" Location="http://192.168.71.1:8080/realms/Wazuh/protocol/saml"/>
               <md:SingleSignOnService Binding="urn:oasis:names:tc:SAML:2.0:bindings:HTTP-Artifact" Location="http://192.168.71.1:8080/realms/Wazuh/protocol/saml"/>
            </md:IDPSSODescriptor>
         </md:EntityDescriptor>

.. _indexer_configuration_keycloak_ro:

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

#. Place the ``idp-metadata.xml`` and ``sp-metadata.xml`` files within the ``/etc/wazuh-indexer/wazuh-indexer-security/`` directory. Set the file ownership to root:wazuh-indexer and the permissions to 640 using the following commands:

   .. code-block:: console

      # chown root:wazuh-indexer /etc/wazuh-indexer/wazuh-indexer-security/idp-metadata.xml
      # chown root:wazuh-indexer /etc/wazuh-indexer/wazuh-indexer-security/sp-metadata.xml
      # chmod 640 /etc/wazuh-indexer/wazuh-indexer-security/idp-metadata.xml
      # chmod 640 /etc/wazuh-indexer/wazuh-indexer-security/sp-metadata.xml

#. Edit the ``/etc/wazuh-indexer/wazuh-indexer-security/config.yml`` file and change the following values:

   -  Set the ``order`` in ``basic_internal_auth_domain`` to ``0``, and set the ``challenge`` flag to ``false``.
   -  Include a ``saml_auth_domain`` configuration under the ``authc`` section similar to the following:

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
                    metadata_file: '/etc/wazuh-indexer/wazuh-indexer-security/idp-metadata.xml'
                    entity_id: 'http://<KEYCLOAK_URL>:<KEYCLOAK_PORT>/realms/Wazuh'
                  sp:
                    entity_id: wazuh-saml
                    metadata_file: /etc/wazuh-indexer/wazuh-indexer-security/sp-metadata.xml
                  kibana_url: https://<WAZUH_DASHBOARD_URL>
                  roles_key: Roles
                  exchange_key: 'b1d6dd32753374557dcf92e241.......'
              authentication_backend:
                type: noop

   Change the following parameters to their corresponding value

   -  ``idp.metadata_file``
   -  ``idp.entity_id``
   -  ``sp.entity_id``
   -  ``sp.metadata_file``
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

.. _dashboard_configuration_keycloak_ro:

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
   #. Under **Backend roles**, add the value of the **Role name** attribute in Keycloak configuration and click **Map** to confirm the action. In our case, the backend role is ``wazuh-readonly``.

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

      .. thumbnail:: /images/single-sign-on/keycloak/20-wazuh-role-mapping.png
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
      -  **Value:** Assign the value of the **Role name** field in Keycloak configuration. In our case, the backend role is ``wazuh-readonly``.
      -  Click **Save role mapping** to save and map the backend role with Wazuh as *read-only*.

      .. thumbnail:: /images/single-sign-on/keycloak/28-create-wazuh-role-mapping-readonly.png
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

   To test the configuration, go to your Wazuh dashboard URL, click **Log in with single sign-on**, and log in with your Keycloak account.

   To confirm the read-only role, go to **Agents management** > **Summary**. The page lists the agents, and **Deploy new agent** is unavailable.
