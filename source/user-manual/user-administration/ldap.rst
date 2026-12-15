.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Configure Microsoft Active Directory and LDAP authentication and authorization for the Wazuh dashboard.

Active Directory and LDAP integration
=====================================

Users can log in to the Wazuh dashboard with their Active Directory or LDAP account, and their directory groups set their role in Wazuh. The Wazuh indexer checks each password against the directory and reads the user's groups as backend roles. Internal users, such as ``admin``, keep logging in as before.

This page uses Microsoft Active Directory on Windows Server 2025 with LDAP over SSL (LDAPS) as the example. You need a running Active Directory or LDAP server. If your users sign in through a SAML identity provider, see Single Sign-On instead.

Required parameters
-------------------

You set the following parameters in the ``authc`` and ``authz`` sections of ``/etc/wazuh-indexer/wazuh-indexer-security/config.yml``:

-  ``hosts``: The LDAP server hostname or IP address and its port. The default port is 389 for LDAP and 636 for LDAP over SSL.
-  ``bind_dn``: DN of the user that the Wazuh indexer binds with to search the directory.
-  ``password``: Password of the ``bind_dn`` user.
-  ``enable_ssl``: Specifies whether to use LDAP over SSL (LDAPS). Set it to ``true`` or ``false``.
-  ``pemtrustedcas_filepath``: The absolute path to the Privacy Enhanced Mail (PEM) file containing the root Certificate Authority (CA) of your Microsoft Active Directory or LDAP server. This is required when ``enable_ssl`` is set to true.
-  ``userbase``: Specifies the subtree in the directory where user information is stored.
-  ``usersearch``: The LDAP query that the Wazuh indexer executes to authenticate a user.
-  ``username_attribute``: Specifies the LDAP attribute used to identify the username. If set to null, the Distinguished Name (DN) is used by default.
-  ``rolebase``: Specifies the directory subtree where role or group information is stored.
-  ``rolesearch``: The LDAP query that the Wazuh indexer executes to determine a user's roles.
-  ``userrolename``: Specifies the LDAP attribute in the user entry that contains role or group information when roles are not stored in the groups subtree.
-  ``rolename``: The attribute of the role entry to use as the role name.
-  ``skip_users``: Users to skip when retrieving roles. You can use wildcards and regular expressions.

.. note::

   -  For an LDAP server without TLS, such as OpenLDAP, skip `LDAP configuration`_ and steps 2 and 4 of `LDAP authentication and authorization configuration`_. In the ``authc`` and ``authz`` blocks, set ``enable_ssl: false``, remove ``pemtrustedcas_filepath``, use port ``389`` in ``hosts``, and set ``usersearch`` for your schema, for example ``(cn={0})``.
   -  The CN, OU, DN, and DC values on this page come from a test Active Directory server. Replace them with the values of your directory.
   -  You need an account with administrator privileges on the Wazuh dashboard.
   -  Clear the browser cache and cookies before you start.

LDAP server requirement
-----------------------

Depending on your LDAP server configuration, you need to create users and groups or use existing ones. You also have to obtain some information from your Active Directory or LDAP server:

-  Create an OU for the users (or use an already created OU). Get the DN of the OU, in our case: ``ou=people,dc=example,dc=org``.
-  Create an OU for the group(s) (or use an already created OU). Get the DN of the OU, in our case: ``ou=Groups,dc=example,dc=org``.
-  Create a user with sufficient privileges to bind to the service. Get the DN of the user; in our case, this is ``cn=ldap,ou=people,dc=example,dc=org``.
-  Create a group to manage users with access to Wazuh; in our case, this includes the ``wazuh-admins`` and ``wazuh-readonly`` groups.
-  Get the FQDN of the LDAP server or Domain Controller

LDAP configuration
------------------

Prepare Active Directory: create the users, groups, and LDAPS certificate that the Wazuh indexer configuration uses. On another LDAP server, create the same objects with its own tools.

Create an OU for the Users
^^^^^^^^^^^^^^^^^^^^^^^^^^

#. Follow these steps on the Domain Controller to create an OU and users who can sign in to the Wazuh dashboard.

   #. Open **Active Directory Users and Computers**.
   #. Right-click the domain > **New** > **Organizational Unit**
   #. Assign a name to the OU. In our case, we name it *People*.
   #. Right-click the **People** OU > **New > User** and create users with the following user logon names:

      -  **ldap**: used as the bind user
      -  **wazuh-admin-user**: used for administrator access
      -  **wazuh-readonly-user**: used for read-only access

      Fill in the required details and complete the user creation process for each account.

#. Run the command below on the Domain Controller using PowerShell with admin privileges to view the users in the *People* OU. The user's logon name (``sAMAccountName``) will be used for authentication on the Wazuh dashboard.

   .. code-block:: powershell

      > Get-ADUser -SearchBase "OU=People,DC=example,DC=org" -Filter * -Properties cn | Select-Object cn, sAMAccountName

   .. code-block:: none
      :class: output

      cn              sAMAccountName
      ----            --------------
      ldap            ldap
      Wazuh Admin     wazuh-admin-user
      Wazuh ReadOnly  wazuh-readonly-user

Create an OU for the Groups
^^^^^^^^^^^^^^^^^^^^^^^^^^^

#. Follow these steps on the Domain Controller to create an OU for the Groups.

   #. Open **Active Directory Users and Computers**.
   #. Right-click the domain > **New** > **Organizational Unit**.
   #. Assign a name to the OU. In our case, this is *Groups*.
   #. Right-click the **Groups** OU > **New > Group** and create the following groups:

      -  **wazuh-admins**: users who are members have administrator access
      -  **wazuh-readonly**: users who are members have read-only access

      Fill in the required details and complete the group creation process. These groups will be the backend roles in the Wazuh indexer configuration.

   #. Right-click the **wazuh-admins** group > **Properties > Members** and add the admin user. In our case, this is **wazuh-admin-user**.
   #. Right-click the **wazuh-readonly** group > **Properties > Members** and add the read-only user. In our case, this is **wazuh-readonly-user**.

#. Run the command below on the Domain Controller using PowerShell with admin privileges to view the objects in the *Group* OU. The group name (CN) will be used as the backend role in the Wazuh indexer configuration.

   .. code-block:: powershell

      > Get-ADGroup -SearchBase "OU=Groups,DC=example,DC=org" -Filter * -Properties cn | Select-Object cn

   .. code-block:: none
      :class: output

      cn
      --
      wazuh-admins
      wazuh-readonly

Get the FQDN of the LDAP server or Domain Controller
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Run the command below on the Domain Controller using PowerShell with administrator privileges to display the FQDN. This is required for the Wazuh indexer configuration.

.. code-block:: powershell

   > [System.Net.Dns]::GetHostEntry($env:computerName).HostName

.. code-block:: none
   :class: output

   DC01.example.org

Configure LDAPS for Active Directory
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Without a certificate authority server, you can enable LDAPS with a self-signed certificate on the Domain Controller. Follow these steps:

#. Run the command below on the Domain Controller using PowerShell with administrator privileges to create the certificate. Replace ``<FQDN_LDAP_SERVER>`` and ``<HOSTNAME>`` with the FQDN and hostname of your domain controller:

   .. code-block:: powershell

      > New-SelfSignedCertificate -DnsName <FQDN_LDAP_SERVER>, <HOSTNAME> -CertStoreLocation cert:\LocalMachine\My

   .. code-block:: none
      :class: output

      PSParentPath: Microsoft.PowerShell.Security\Certificate::LocalMachine\My
      Thumbprint                                Subject
      ----------                                -------
      C54F4646170E6888054B0A7C340128E0A7700572  CN=DC01.example.org

#. Run the following command to open the certificate management snap-in for the local machine.

   .. code-block:: powershell

      > certlm.msc

#. Browse to **Personal** > **Certificates**, locate the newly created certificate, and copy it into **Trusted Root Certification Authorities** > **Certificates**.

   .. thumbnail:: /images/manual/user-administration/ldap/copy-self-signed-certificate.png
      :title: Copy the self-signed certificate to trusted roots
      :alt: certlm console showing the DC01.example.org certificate in Trusted Root Certification Authorities > Certificates.
      :align: center
      :width: 80%

#. Wait for one minute for LDAPS to bind to port 636 using the new certificate.

#. Use the following command to verify the connection to the Active Directory server using SSL over port 636.

   .. code-block:: powershell

      > ldp.exe

#. Click **Connection** > **Connect**, then enter the FQDN of the domain controller and connect over port 636 using SSL.

   .. thumbnail:: /images/manual/user-administration/ldap/ldp-connect-port-636.png
      :title: Connect using SSL over port 636
      :alt: ldp.exe Connect dialog with the server DC01.example.org, port 636, and SSL selected.
      :align: center
      :width: 80%

#. If the connection is successful in ``ldp.exe``, the **Established connection** message appears. The output looks similar to the image below.

   .. thumbnail:: /images/manual/user-administration/ldap/ldaps-connection-success.png
      :title: Successful LDAPS connection
      :alt: ldp.exe output for ldaps://DC01.example.org with the Established connection to dc01.example.org message highlighted.
      :align: center
      :width: 80%

LDAP authentication and authorization configuration
---------------------------------------------------

In these steps, you add the directory to ``/etc/wazuh-indexer/wazuh-indexer-security/config.yml``. The ``authc`` section checks the user's password, and the ``authz`` section reads the user's groups. Run steps 1 and 4 on every Wazuh indexer node. Run the other steps on one node. The ``securityadmin`` script loads the changes on the whole cluster.

#. Use your hosts file for name resolution if you do not have DNS configured.

   Edit the ``/etc/hosts`` file of every Wazuh indexer node, and add the IP address and hostname of the Domain Controller or LDAP server.

   .. code-block:: none

      <LDAP_SERVER_IP> <FQDN_LDAP_SERVER>

   Where:

   -  ``<LDAP_SERVER_IP>`` is the IP address of the Domain Controller or LDAP server.
   -  ``<FQDN_LDAP_SERVER>`` is the FQDN of the Domain Controller or LDAP server.

#. If you don't have the root CA file of the LDAP server, run the following command on the Wazuh indexer node to retrieve it. Replace ``<FQDN_LDAP_SERVER>`` with the FQDN of your Domain Controller or LDAP server:

   .. code-block:: console

      $ echo -n | openssl s_client -connect <FQDN_LDAP_SERVER>:636 | sed -ne '/-BEGIN CERTIFICATE-/,/-END CERTIFICATE-/p' > ldapcacert.pem

   The command saves the certificate in the ``ldapcacert.pem`` file. The command output must be similar to the following:

   .. code-block:: none

      depth=0 CN = DC01.example.org
      verify error:num=18:self-signed certificate
      verify return:1
      depth=0 CN = DC01.example.org
      verify return:1
      DONE

#. Back up the Wazuh indexer security configuration files, then export the configuration that the Wazuh indexer is using. The export overwrites these files with the active configuration, including changes made in the Wazuh dashboard:

   .. code-block:: console

      # cp -a /etc/wazuh-indexer/wazuh-indexer-security /root/wazuh-indexer-security-backup-$(date +%Y%m%d%H%M%S)
      # /usr/share/wazuh-indexer/bin/indexer-security-init.sh --options "-backup /etc/wazuh-indexer/wazuh-indexer-security -icl -nhnv"

#. Copy the ``ldapcacert.pem`` file to the ``/etc/wazuh-indexer/wazuh-indexer-security/`` directory of every Wazuh indexer node. Set the file ownership to root:wazuh-indexer and the permissions to 640 using the following commands:

   .. code-block:: console

      # mv ldapcacert.pem /etc/wazuh-indexer/wazuh-indexer-security/
      # chown root:wazuh-indexer /etc/wazuh-indexer/wazuh-indexer-security/ldapcacert.pem
      # chmod 640 /etc/wazuh-indexer/wazuh-indexer-security/ldapcacert.pem

#. Edit the ``/etc/wazuh-indexer/wazuh-indexer-security/config.yml`` file and change the appropriate values.

   -  Under the ``authc`` section, modify the LDAP configuration as follows:

      .. code-block:: yaml
         :emphasize-lines: 5,7,14,15,19-25

         authc:
           # ... other existing auth domains ...
           ldap:
             description: "Authenticate via LDAP or Active Directory"
             http_enabled: true
             transport_enabled: false
             order: 1
             http_authenticator:
               type: basic
               challenge: false
             authentication_backend:
               type: ldap
               config:
                 enable_ssl: true #Set to true if LDAPS is enabled, otherwise set to false.
                 pemtrustedcas_filepath: /etc/wazuh-indexer/wazuh-indexer-security/ldapcacert.pem #Required when enable_ssl is set to true
                 enable_start_tls: false
                 enable_ssl_client_auth: false
                 verify_hostnames: true
                 hosts:
                 - <FQDN_LDAP_SERVER>:636 #Port 389 for LDAP, 636 for LDAPS
                 bind_dn: cn=ldap,ou=people,dc=example,dc=org
                 password: <PASSWORD> #Password of the bind account
                 userbase: 'ou=people,dc=example,dc=org'
                 usersearch: (sAMAccountName={0}) #Depending on your LDAP schema this can be CN, sAMAccountName, etc
                 username_attribute: cn

      The ``order`` value must differ from every other domain in the ``authc`` section. If the file already has a ``saml_auth_domain`` with ``order: 1``, use ``order: 2`` in the ``ldap`` domain.

   -  Under the ``authz`` section, modify the LDAP configuration as follows:

      .. code-block:: yaml
         :emphasize-lines: 4,9,10,14-29

         authz:
           roles_from_myldap:
             description: "Authorize via LDAP or Active Directory"
             http_enabled: true
             transport_enabled: false
             authorization_backend:
               type: ldap
               config:
                 enable_ssl: true #Set to true if LDAPS is enabled, otherwise set to false.
                 pemtrustedcas_filepath: /etc/wazuh-indexer/wazuh-indexer-security/ldapcacert.pem #Required when enable_ssl is set to true
                 enable_start_tls: false
                 enable_ssl_client_auth: false
                 verify_hostnames: true
                 hosts:
                 - <FQDN_LDAP_SERVER>:636 #Port 389 for LDAP, 636 for LDAPS
                 bind_dn: cn=ldap,ou=people,dc=example,dc=org
                 password: <PASSWORD> #Password of the bind account
                 rolebase: ou=groups,dc=example,dc=org #This is the subtree in the directory that contains the role/group
                 rolesearch: '(member={0})' #Depending on your LDAP schema this can be member, memberOf, etc
                 userrolename: memberof
                 username_attribute: cn
                 rolename: cn
                 resolve_nested_roles: true
                 userbase: 'ou=people,dc=example,dc=org'
                 usersearch: (sAMAccountName={0}) #Depending on your LDAP schema this can be cn, sAMAccountName, etc
                 skip_users:
                   - admin
                   - kibanaserver
                   - wazuh-manager

   The example also sets four connection options:

   -  ``enable_start_tls`` upgrades a plain LDAP connection on port 389 with StartTLS.
   -  ``enable_ssl_client_auth`` sends a client certificate to the LDAP server.
   -  ``verify_hostnames`` checks that the LDAP server certificate matches the host name.
   -  ``resolve_nested_roles`` also reads the groups that the user's groups belong to.

   Change the following parameters to their corresponding value:

   -  ``pemtrustedcas_filepath``
   -  ``hosts``
   -  ``bind_dn``
   -  ``password``
   -  ``userbase``
   -  ``usersearch``
   -  ``username_attribute``
   -  ``rolebase``
   -  ``rolesearch``
   -  ``userrolename``
   -  ``rolename``

#. Run the ``securityadmin`` script once, on one Wazuh indexer node, to load the configuration changes made in the ``config.yml`` file. On an all-in-one deployment, the Wazuh indexer listens on ``127.0.0.1``, so keep ``localhost``. On a distributed deployment, replace ``localhost`` with the ``network.host`` value in ``/etc/wazuh-indexer/opensearch.yml``:

   .. code-block:: console

      # export JAVA_HOME=/usr/share/wazuh-indexer/jdk/ && bash /usr/share/wazuh-indexer/plugins/wazuh-indexer-security/tools/securityadmin.sh -f /etc/wazuh-indexer/wazuh-indexer-security/config.yml -icl -key /etc/wazuh-indexer/certs/admin-key.pem -cert /etc/wazuh-indexer/certs/admin.pem -cacert /etc/wazuh-indexer/certs/root-ca.pem -h localhost -nhnv

   The command output must be similar to the following:

   .. code-block:: none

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

Map LDAP role to Wazuh
----------------------

Map each directory group to a Wazuh indexer role and a Wazuh manager API role. This section maps ``wazuh-admins`` to the administrator role by editing ``roles_mapping.yml``, and ``wazuh-readonly`` to the read-only role in the Wazuh dashboard.

.. contents::
   :local:
   :depth: 1
   :backlinks: none

Map LDAP role to Wazuh administrator role
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Follow these steps to give members of the ``wazuh-admins`` group the administrator role. Steps 1 to 3 run on one Wazuh indexer node.

#. Back up the Wazuh indexer security configuration files, then export the configuration that the Wazuh indexer is using. The export overwrites these files with the active configuration, including changes made in the Wazuh dashboard:

   .. code-block:: console

      # cp -a /etc/wazuh-indexer/wazuh-indexer-security /root/wazuh-indexer-security-backup-$(date +%Y%m%d%H%M%S)
      # /usr/share/wazuh-indexer/bin/indexer-security-init.sh --options "-backup /etc/wazuh-indexer/wazuh-indexer-security -icl -nhnv"

#. Configure the ``roles_mapping.yml`` file to map the role in the LDAP server to the appropriate Wazuh indexer role. In our case, we map users in the ``wazuh-admins`` group in LDAP to the ``all_access`` role on the Wazuh indexer.

   Edit the ``/etc/wazuh-indexer/wazuh-indexer-security/roles_mapping.yml`` file and add the ``wazuh-admins`` group in LDAP.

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

#. Run the ``securityadmin`` script to load the configuration changes made in the ``roles_mapping.yml`` file. On an all-in-one deployment, the Wazuh indexer listens on ``127.0.0.1``, so keep ``localhost``. On a distributed deployment, replace ``localhost`` with the ``network.host`` value in ``/etc/wazuh-indexer/opensearch.yml``:

   .. code-block:: console

      # export JAVA_HOME=/usr/share/wazuh-indexer/jdk/ && bash /usr/share/wazuh-indexer/plugins/wazuh-indexer-security/tools/securityadmin.sh -f /etc/wazuh-indexer/wazuh-indexer-security/roles_mapping.yml -icl -key /etc/wazuh-indexer/certs/admin-key.pem -cert /etc/wazuh-indexer/certs/admin.pem -cacert /etc/wazuh-indexer/certs/root-ca.pem -h localhost -nhnv

   The command output must be similar to the following:

   .. code-block:: none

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

      .. thumbnail:: /images/manual/user-administration/ldap/select-roles-mapping.png
         :title: Roles mapping selection
         :alt: Server management API access control, Roles mapping tab listing the reserved role mappings, with the Create Role mapping button.
         :align: center
         :width: 80%

   #. Click **Create Role mapping** and complete the empty fields with the following parameters:

      -  **Role mapping name**: Assign a name to the role mapping.
      -  **Roles**: Select ``administrator``.
      -  **Custom rules**: Click **Add new rule** to expand this field.
      -  **Auth context field:** ``backend_roles``
      -  **Search operation:** ``FIND``
      -  **Value:** Assign the name of your backend role in your LDAP server. In our case, this is a group named ``wazuh-admins``, which contains users with administrator roles.

   #. Click **Save role mapping** to map the backend role to Wazuh as administrator.

      .. thumbnail:: /images/manual/user-administration/ldap/create-administrator-new-role-mapping.png
         :title: Create administrator new role mapping
         :alt: Create new role mapping panel with the LDAP-ADMIN name, the administrator role, and a backend_roles FIND wazuh-admins rule.
         :align: center
         :width: 80%

#. If you changed ``run_as`` in the previous step, restart the Wazuh dashboard. A role mapping applies at once, without a restart:

   .. code-block:: console

      # systemctl restart wazuh-dashboard

#. Log in to the Wazuh dashboard with your LDAP credentials to test the configuration. In our case, we log in using the ``wazuh-admin-user`` credentials. The Wazuh dashboard displays the user by the value of ``username_attribute``, in our case, Wazuh Admin.

   .. thumbnail:: /images/manual/user-administration/ldap/ldap-admin-login.png
      :title: LDAP administrator login
      :alt: Wazuh dashboard roles dialog for the LDAP administrator user, listing the wazuh_ai_assistant and all_access roles and the wazuh-admins backend role.
      :align: center
      :width: 80%

Map LDAP role to Wazuh read-only role
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

#. Follow these steps to give members of the ``wazuh-readonly`` group the read-only role.

   #. Log in to the Wazuh dashboard as an administrator.
   #. Click **☰** to open the menu, and go to **Indexer management** > **Users and data access** > **Roles**.
   #. Click **Create role**, complete the empty fields with the following parameters, and then click **Create** to complete the task.

      -  **Name**: Assign a name to the role.
      -  **Cluster permissions**: **cluster_composite_ops_ro**
      -  **Index**: **\***
      -  **Index permissions**: **read**

   #. Select the newly created role.
   #. Select the **Mapped users** tab and click **Manage mapping**.
   #. Under **Backend roles**, assign the name of the read-only role you have in your LDAP server and click **Map** to confirm the action. In our case, the backend role (CN) is ``wazuh-readonly``.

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

      .. thumbnail:: /images/manual/user-administration/ldap/select-roles-mapping.png
         :title: Roles mapping selection
         :alt: Server management API access control, Roles mapping tab listing the reserved role mappings, with the Create Role mapping button.
         :align: center
         :width: 80%

   #. Click **Create Role mapping** and complete the empty fields with the following parameters:

      -  **Role mapping name**: Assign a name to the role mapping.
      -  **Roles**: Select ``readonly``.
      -  **Custom rules**: Click **Add new rule** to expand this field.
      -  **Auth context field:** ``backend_roles``
      -  **Search operation:** ``FIND``
      -  **Value:** Assign the name of your backend role in your LDAP server. In our case, this is a group named ``wazuh-readonly``, which contains users with read-only roles.

   #. Click **Save role mapping** to map the backend role to Wazuh as *read-only*.

      .. thumbnail:: /images/manual/user-administration/ldap/create-readonly-new-role-mapping.png
         :title: Create readonly new role mapping
         :alt: Create new role mapping panel with the LDAP-READONLY name, the readonly role, and a backend_roles FIND wazuh-readonly rule.
         :align: center
         :width: 80%

#. If you changed ``run_as`` in the previous step, restart the Wazuh dashboard. A role mapping applies at once, without a restart:

   .. code-block:: console

      # systemctl restart wazuh-dashboard

#. Log in to the Wazuh dashboard with your LDAP credentials to test the configuration. In our case, we log in using the ``wazuh-readonly-user`` credentials. **Agents management** > **Summary** lists the agents, and **Deploy new agent** is unavailable.

   .. thumbnail:: /images/manual/user-administration/ldap/ldap-readonly-login.png
      :title: LDAP read-only login
      :alt: Wazuh dashboard roles dialog for the LDAP read-only user, listing the wazuh_ai_assistant and ldap_readonly roles and the wazuh-readonly backend role.
      :align: center
      :width: 80%
