.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Okta Inc. provides technologies that enable secure user authentication into applications. Learn about its administrator role.

Okta
====

`Okta Inc. <https://www.okta.com/>`_ is an identity and access management company that provides technologies that enable secure user authentication into applications. In this guide, we integrate the Okta IdP to authenticate users into the Wazuh platform.

Learn how to create administrator and read-only roles on Okta and map them with Wazuh in the sections below.

.. contents::
   :local:
   :depth: 1
   :backlinks: none

Set up Okta single sign-on with administrator role
--------------------------------------------------

Follow these steps to give Okta users the administrator role in Wazuh:

#. :ref:`configuration_okta_admin`
#. :ref:`indexer_configuration_okta_admin`
#. :ref:`dashboard_configuration_okta_admin`

.. _configuration_okta_admin:

Okta configuration
^^^^^^^^^^^^^^^^^^

#. Create an account on Okta. If you don't have an Okta org, you can sign up for the free Okta Integrator Free Plan.

#. Create a new user:

   #. From your Okta admin console page, navigate to **Directory** > **People**.

      .. thumbnail:: /images/single-sign-on/okta/01-directory-people-page.png
         :title: Navigate to Directory - People
         :alt: Okta Admin Console Directory > People page with the Add person button highlighted.
         :align: center
         :width: 80%

   #. From the **People** section, select **Add person**, fill in the details of the new user, and click **Save** as seen in the following screenshots.

      .. thumbnail:: /images/single-sign-on/okta/02-add-person-form.png
         :title: Select add person
         :alt: Okta Add Person form with the first name Wazuh, the last name Admin, and the username and primary email wazuh-admin@example.com.
         :align: center
         :width: 80%

#. Create a new group.

   Navigate to **Directory** > **Groups** and click **Add group**.

   .. thumbnail:: /images/single-sign-on/okta/03-groups-page-add-group-admin.png
      :title: Navigate to directory groups
      :alt: Okta Directory > Groups page with the Add group button highlighted.
      :align: center
      :width: 80%

   .. thumbnail:: /images/single-sign-on/okta/04-add-group-wazuh-admins.png
      :title: Add group dialog
      :alt: Okta Add group dialog with the name wazuh-admins.
      :align: center
      :width: 80%

   Create a new group using any name. In our case, we name it ``wazuh-admins``. This name will be used as our ``backend_roles`` for Wazuh role mapping.

#. Add the new user to the new group.

   Navigate to **Directory** > **Groups** and select your group. Click **Assign people**, click **+** next to the user, and click **Done**.

   .. thumbnail:: /images/single-sign-on/okta/05-assign-people-wazuh-admins.png
      :title: Assign people to the group
      :alt: Okta Assign people to wazuh-admins page with Wazuh Admin assigned.
      :align: center
      :width: 80%

#. Create a new app. Configure the SAML settings while you create the app.

   #. Navigate to **Applications and Resources** > **Applications** and click **Create App Integration**.

      .. thumbnail:: /images/single-sign-on/okta/06-applications-page-admin.png
         :title: Navigate to the Applications section in Okta
         :alt: Okta Applications page with the Create App Integration button highlighted.
         :align: center
         :width: 80%

   #. In the **Create a new application integration** window, select **SAML 2.0** and click **Next**.

      .. thumbnail:: /images/single-sign-on/okta/07-create-app-saml-selected.png
         :title: Create a new application integration
         :alt: Okta Create app integration dialog with SAML 2.0 selected as the sign-in method.
         :align: center
         :width: 80%

   #. Assign a name to the application and click **Next**, in our case, we assign the name ``wazuh-sso-app``:

      .. thumbnail:: /images/single-sign-on/okta/08-saml-general-settings-app-name.png
         :title: Assign a name to the application
         :alt: Okta Create SAML Integration General Settings step with the app name wazuh-sso-app.
         :align: center
         :width: 80%

   #. In the **Configure SAML** menu, you'll find the **SAML Settings** section, modify the following parameters:

      -  **Single sign on URL**: input ``https://<WAZUH_DASHBOARD_URL>/_opendistro/_security/saml/acs`` and replace the ``<WAZUH_DASHBOARD_URL>`` field with the corresponding URL.
      -  **Audience URI (SP Entity ID)**: input ``wazuh-saml``. This is the ``SP Entity ID`` value which will be used later in the ``config.yml`` on the Wazuh indexer instance.
      -  **Other Requestable SSO URLs**: click **Show Advanced Settings**, then click **Add Another** under **Other Requestable SSO URLs**. Input ``https://<WAZUH_DASHBOARD_URL>/_opendistro/_security/saml/acs/idpinitiated`` and replace ``<WAZUH_DASHBOARD_URL>`` with the corresponding URL. Leave **Index** empty.

      You can leave the rest of the values as default.

      .. thumbnail:: /images/single-sign-on/okta/09-saml-settings-sso-url-audience.png
         :title: SAML settings section
         :alt: Okta Configure SAML step with a single sign-on URL ending in /_opendistro/_security/saml/acs and the audience URI wazuh-saml.
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/okta/10-advanced-settings-requestable-sso-urls.png
         :title: Other Requestable SSO URLs
         :alt: Okta SAML advanced settings with a signed response and assertion, the RSA-SHA256 and SHA256 algorithms, and another requestable SSO URL.
         :align: center
         :width: 80%

   #. Click **Next**. On the **Feedback** page, select **This is an internal app that we have created** and click **Finish**.

      .. thumbnail:: /images/single-sign-on/okta/11-feedback-step-internal-app.png
         :title: Feedback step
         :alt: Okta Create SAML Integration Feedback step with This is an internal app that we have created selected.
         :align: center
         :width: 80%

   #. On the **Sign On** tab of the new app, go to **Attribute statements**, click **Show legacy configuration**, and click **Edit**. In the **Group attribute statements** section, put ``Roles`` as the name. The value for ``Roles`` will be used as the ``roles_key`` parameter in the Wazuh indexer configuration. For the filter field, select **Matches regex**, type ``.*``, and click **Save**.

      .. thumbnail:: /images/single-sign-on/okta/12-group-attribute-statements-roles.png
         :title: Group Attribute Statements section
         :alt: Okta group attribute statement named Roles with the filter Matches regex .*.
         :align: center
         :width: 80%

#. Add the new app to the new group.

   Navigate to **Directory** > **Groups** and select your group. Click **Applications**, and select **Assign Applications**. From here, assign the app created in step 5 and click **Done** to save the changes.

   .. thumbnail:: /images/single-sign-on/okta/13-group-applications-tab-assign.png
      :title: Select Assign Applications
      :alt: Okta wazuh-admins group Applications tab with the Assign applications button highlighted.
      :align: center
      :width: 80%

   .. thumbnail:: /images/single-sign-on/okta/14-assign-applications-wazuh-admins.png
      :title: Assign the app to the group
      :alt: Okta Assign Applications to wazuh-admins dialog with wazuh-sso-app assigned.
      :align: center
      :width: 80%

#. Note the necessary parameters from the SAML settings of the new app.

   The parameters already obtained during the integration are:

   -  ``sp.entity_id``: ``wazuh-saml``
   -  ``roles_key``: ``Roles``
   -  ``kibana_url``: ``https://<WAZUH_DASHBOARD_URL>``
   -  ``backend_roles``: ``wazuh-admins``

   To obtain the remaining parameters, navigate to **Applications and Resources** > **Applications**, select your app, and open the **Sign On** tab.

   Under **Metadata details**, copy the **Metadata URL**. This is the ``idp.metadata_url``.

   Click **More details** and copy the **Issuer** value. This is the ``idp.entity_id``.

   .. thumbnail:: /images/single-sign-on/okta/15-sign-on-metadata-details.png
      :title: View SAML setup instructions
      :alt: Okta wazuh-sso-app Metadata details with the Metadata URL and the Issuer highlighted.
      :align: center
      :width: 80%

.. _indexer_configuration_okta_admin:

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
                    metadata_url: 'https://....okta.com/app/..../sso/saml/metadata'
                    entity_id: 'http://www.okta.com/....'
                  sp:
                    entity_id: wazuh-saml
                  kibana_url: https://<WAZUH_DASHBOARD_URL>
                  roles_key: Roles
                  exchange_key: 'b1d6dd32753374557dcf92e241.........'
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

#. Edit the ``/etc/wazuh-indexer/wazuh-indexer-security/roles_mapping.yml`` file and change the following values:

   Configure the ``roles_mapping.yml`` file to map the Okta group to the appropriate Wazuh indexer role, in our case, we map it to the ``all_access`` role:

   .. code-block:: console
      :emphasize-lines: 8

      all_access:
        hosts: []
        users: []
        reserved: false
        hidden: false
        backend_roles:
        - "admin"
        - "<GROUP_NAME>"
        description: "Maps admin to all_access"

   Replace ``<GROUP_NAME>`` with the name you gave to your group in Step 3, in our case, this is ``wazuh-admins``.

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

.. _dashboard_configuration_okta_admin:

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

   .. thumbnail:: /images/single-sign-on/okta/16-wazuh-role-mapping-page.png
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
      -  **Value**: Assign the name you gave to your group in Step 3 of Okta configuration, in our case, this is ``wazuh-admins``.
      -  Click **Save role mapping** to save and map the backend role with Wazuh as *administrator*.

      .. thumbnail:: /images/single-sign-on/okta/17-create-wazuh-role-mapping-admin.png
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

   To test the configuration, go to your Wazuh dashboard URL, click **Log in with single sign-on**, and log in with your Okta account. Okta might ask the user to set up an additional security method, such as Okta Verify or a passkey, at the first login.

   To confirm the administrator role, go to **Server management** > **API access control** > **Roles mapping**. The page shows **Create Role mapping**.

Set up Okta single sign-on with read-only role
----------------------------------------------

Follow these steps to give Okta users the read-only role in Wazuh:

#. :ref:`configuration_okta_ro`
#. :ref:`indexer_configuration_okta_ro`
#. :ref:`dashboard_configuration_okta_ro`

.. _configuration_okta_ro:

Okta configuration
^^^^^^^^^^^^^^^^^^

#. Create an account on Okta. If you don't have an Okta org, you can sign up for the free Okta Integrator Free Plan.

#. Create a new user:

   #. From your Okta admin console page, navigate to **Directory** > **People**.

      .. thumbnail:: /images/single-sign-on/okta/18-directory-people-page-readonly.png
         :title: Navigate to Directory - People
         :alt: Okta People page listing Wazuh Admin, with the Add person button highlighted.
         :align: center
         :width: 80%

   #. From the **People** section, select **Add person**, fill in the details of the new user, and click **Save** as seen in the following screenshots.

      .. thumbnail:: /images/single-sign-on/okta/19-add-person-readonly-user.png
         :title: Add read-only user
         :alt: Okta Add Person form with the first name ReadOnly, the last name User, and the username and primary email wazuh-readonly@example.com.
         :align: center
         :width: 80%

#. Create a new group.

   Navigate to **Directory** > **Groups** and click **Add group**.

   .. thumbnail:: /images/single-sign-on/okta/03-groups-page-add-group.png
      :title: Navigate to directory groups
      :alt: Okta Directory > Groups page with the Add group button highlighted.
      :align: center
      :width: 80%

   .. thumbnail:: /images/single-sign-on/okta/20-add-group-dialog-readonly-group.png
      :title: Add group dialog
      :alt: Okta Add group dialog with the name wazuh-readonly.
      :align: center
      :width: 80%

   Create a new group using any name. In our case, we name it ``wazuh-readonly``. This name will be used as our ``backend_roles`` for Wazuh role mapping.

#. Add the new user to the new group.

   Navigate to **Directory** > **Groups** and select your group. Click **Assign people**, click **+** next to the user, and click **Done**.

   .. thumbnail:: /images/single-sign-on/okta/21-assign-people-wazuh-readonly.png
      :title: Assign people to the group
      :alt: Okta Assign people to wazuh-readonly page with ReadOnly User assigned.
      :align: center
      :width: 80%

#. Create a new app. Configure the SAML settings while you create the app. If you created the app for the administrator role, skip this step. Assign the same app to the read-only group in step 6.

   #. Navigate to **Applications and Resources** > **Applications** and click **Create App Integration**.

      .. thumbnail:: /images/single-sign-on/okta/06-applications-page.png
         :title: Navigate to the Applications section in Okta
         :alt: Okta Applications page with the Create App Integration button highlighted.
         :align: center
         :width: 80%

   #. In the **Create a new application integration** window, select **SAML 2.0** and click **Next**.

      .. thumbnail:: /images/single-sign-on/okta/07-create-app-saml-selected.png
         :title: Create a new application integration
         :alt: Okta Create app integration dialog with SAML 2.0 selected as the sign-in method.
         :align: center
         :width: 80%

   #. Assign a name to the application, in our case, we assign the name ``wazuh-sso-app``:

      .. thumbnail:: /images/single-sign-on/okta/08-saml-general-settings-app-name.png
         :title: Assign a name to the application
         :alt: Okta Create SAML Integration General Settings step with the app name wazuh-sso-app.
         :align: center
         :width: 80%

   #. In the **Configure SAML** menu, you'll find the **SAML Settings** section, modify the following parameters:

      -  **Single sign on URL**: input ``https://<WAZUH_DASHBOARD_URL>/_opendistro/_security/saml/acs`` and replace the ``<WAZUH_DASHBOARD_URL>`` field with the corresponding URL.
      -  **Audience URI (SP Entity ID)**: input ``wazuh-saml``. This is the ``SP Entity ID`` value which will be used later in the ``config.yml`` on the Wazuh indexer instance.
      -  **Other Requestable SSO URLs**: click **Show Advanced Settings**, then click **Add Another** under **Other Requestable SSO URLs**. Input ``https://<WAZUH_DASHBOARD_URL>/_opendistro/_security/saml/acs/idpinitiated`` and replace ``<WAZUH_DASHBOARD_URL>`` with the corresponding URL. Leave **Index** empty.

      You can leave the rest of the values as default.

      .. thumbnail:: /images/single-sign-on/okta/09-saml-settings-sso-url-audience.png
         :title: SAML settings section
         :alt: Okta Configure SAML step with a single sign-on URL ending in /_opendistro/_security/saml/acs and the audience URI wazuh-saml.
         :align: center
         :width: 80%

      .. thumbnail:: /images/single-sign-on/okta/10-advanced-settings-requestable-sso-urls.png
         :title: Other Requestable SSO URLs
         :alt: Okta SAML advanced settings with a signed response and assertion, the RSA-SHA256 and SHA256 algorithms, and another requestable SSO URL.
         :align: center
         :width: 80%

   #. Click **Next**. On the **Feedback** page, select **This is an internal app that we have created** and click **Finish**.

      .. thumbnail:: /images/single-sign-on/okta/11-feedback-step-internal-app.png
         :title: Feedback step
         :alt: Okta Create SAML Integration Feedback step with This is an internal app that we have created selected.
         :align: center
         :width: 80%

   #. On the **Sign On** tab of the new app, go to **Attribute statements**, click **Show legacy configuration**, and click **Edit**. In the **Group attribute statements** section, put ``Roles`` as the name. The value for ``Roles`` will be used as the ``roles_key`` parameter in the Wazuh indexer configuration. For the filter field, select **Matches regex**, type ``.*``, and click **Save**.

      .. thumbnail:: /images/single-sign-on/okta/12-group-attribute-statements-roles.png
         :title: Group Attribute Statements section
         :alt: Okta group attribute statement named Roles with the filter Matches regex .*.
         :align: center
         :width: 80%

#. Add the new app to the new group.

   Navigate to **Directory** > **Groups** and select your group. Click **Applications**, and select **Assign Applications**. From here, assign the app created in step 5 and click **Done** to save the changes.

   .. thumbnail:: /images/single-sign-on/okta/22-group-applications-tab-readonly.png
      :title: Select Assign Applications
      :alt: Okta wazuh-readonly group page, Applications tab with the Assign applications button
      :align: center
      :width: 80%

   .. thumbnail:: /images/single-sign-on/okta/23-assign-applications-dialog-readonly.png
      :title: Assign the app to the group
      :alt: Okta Assign Applications to wazuh-readonly dialog with wazuh-sso-app assigned.
      :align: center
      :width: 80%

#. Note the necessary parameters from the SAML settings of the new app.

   The parameters already obtained during the integration are:

   -  ``sp.entity_id``: ``wazuh-saml``
   -  ``roles_key``: ``Roles``
   -  ``kibana_url``: ``https://<WAZUH_DASHBOARD_URL>``
   -  ``backend_roles``: ``wazuh-readonly``

   To obtain the remaining parameters, navigate to **Applications and Resources** > **Applications**, select your app, and open the **Sign On** tab.

   Under **Metadata details**, copy the **Metadata URL**. This is the ``idp.metadata_url``.

   Click **More details** and copy the **Issuer** value. This is the ``idp.entity_id``.

   .. thumbnail:: /images/single-sign-on/okta/15-sign-on-metadata-details.png
      :title: View SAML setup instructions
      :alt: Okta wazuh-sso-app Metadata details with the Metadata URL and the Issuer highlighted.
      :align: center
      :width: 80%

.. _indexer_configuration_okta_ro:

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
                    metadata_url: 'https://....okta.com/app/..../sso/saml/metadata'
                    entity_id: "http://www.okta.com/...."
                  sp:
                    entity_id: wazuh-saml
                  kibana_url: https://<WAZUH_DASHBOARD_URL>
                  roles_key: Roles
                  exchange_key: 'b1d6dd32753374557dcf92e241.........'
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

.. _dashboard_configuration_okta_ro:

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
   #. Under **Backend roles**, add the name of the read-only group you created in Okta and click **Map** to confirm the action. In our case, the backend role is ``wazuh-readonly``.

#. The ``run_as`` value is enabled by default, but verify that ``wazuh_core.hosts.default.run_as`` is set to ``true`` in the ``/etc/wazuh-dashboard/opensearch_dashboards.yml`` configuration file. Without it, the Wazuh manager API ignores the role mapping that you create next.

   .. code-block:: yaml

      wazuh_core.hosts:
        default:
          url: https://localhost
          port: 55000
          username: wazuh-internal-client
          run_as: true
          ca: '/etc/wazuh-dashboard/certs/manager-ca.pem'

   #. Click **☰** to open the menu, and go to **Server management** > **API access control** > **Roles mapping**.

      .. thumbnail:: /images/single-sign-on/okta/16-wazuh-role-mapping-page.png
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
      -  **Value**: Assign the name you gave to your group in Step 3 of Okta configuration, in our case, this is ``wazuh-readonly``.
      -  Click **Save role mapping** to save and map the backend role with Wazuh as *read-only*.

      .. thumbnail:: /images/single-sign-on/okta/24-create-wazuh-role-mapping-readonly.png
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

   To test the configuration, go to your Wazuh dashboard URL, click **Log in with single sign-on**, and log in with your Okta account. Okta might ask the user to set up an additional security method, such as Okta Verify or a passkey, at the first login.

   To confirm the read-only role, go to **Agents management** > **Summary**. The page lists the agents, and **Deploy new agent** is unavailable.
