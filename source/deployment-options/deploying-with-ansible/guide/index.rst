.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to deploy Wazuh central components and agents using Ansible playbooks, including all-in-one and distributed deployment options.

Deploying Wazuh with Ansible
============================

The `Wazuh Ansible <https://github.com/wazuh/wazuh-ansible>`__ repository provides playbooks and roles for installing Wazuh central components and agents. Clone the repository into the Ansible roles directory at ``/etc/ansible/roles``. The repository holds an ``ansible.cfg`` file that makes Ansible read the inventory from the ``inventory.ini`` file of the clone. The ``inventory/aio.ini.example`` and ``inventory/cluster.ini.example`` files of the repository are examples of this inventory for each deployment type.

Run the following commands on the Ansible control node:

.. code-block:: console

   # mkdir -p /etc/ansible/roles
   # cd /etc/ansible/roles/
   # git clone --branch v|WAZUH_CURRENT_ANSIBLE_TAG| https://github.com/wazuh/wazuh-ansible.git
   # cd wazuh-ansible
   # ansible-galaxy install -r requirements.yml

Installing the Wazuh central components
---------------------------------------

The Wazuh central components include the Wazuh indexer, Wazuh dashboard, and Wazuh manager. You can deploy these components with Ansible using predefined playbooks or roles, depending on your desired architecture.

All-in-one deployment
^^^^^^^^^^^^^^^^^^^^^

The ``wazuh-aio.yml`` playbook installs the Wazuh indexer, Wazuh manager, and Wazuh dashboard on one host. The Ansible control node must reach that host over SSH.

Perform the following to deploy the Wazuh manager, indexer, and dashboard:

Access the wazuh-ansible directory for the all-in-one deployment
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

#. Change to the directory where you cloned the Wazuh Ansible repository:

   .. code-block:: console

      # cd /etc/ansible/roles/wazuh-ansible/

The Wazuh manager, dashboard, and indexer roles are used to install and configure the Wazuh manager, dashboard, and indexer components. See below the content of the playbook ``/etc/ansible/roles/wazuh-ansible/wazuh-aio.yml``:

.. code-block:: yaml

   ---

   - name: Wazuh All-in-One Deployment
     hosts: aio
     become: true
     roles:
       - role: package-urls
       - role: wazuh-indexer
       - role: wazuh-manager
       - role: wazuh-dashboard
     vars:
       single_node: true

   - name: Summary
     ansible.builtin.import_playbook: summary.yml
     vars:
       wazuh_summary_components:
         wazuh-indexer: aio
         wazuh-manager: aio
         wazuh-dashboard: aio

Where:

-  ``hosts:`` indicates the endpoints where the playbook runs.
-  ``roles:`` indicates the roles that run on the hosts.

Configure the all-in-one inventory
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The ``wazuh-aio.yml`` file allows you to deploy an all-in-one Wazuh environment. Add the public and private IP addresses of the endpoint where you install the Wazuh components to the ``inventory.ini`` file in the ``/etc/ansible/roles/wazuh-ansible`` directory. You can also copy ``inventory/aio.ini.example`` to ``inventory.ini`` and replace its placeholders.

The contents of the inventory file below:

.. code-block:: ini
   :emphasize-lines: 2,5,7

   [aio]
   aio_node ansible_host=<AIO_PUBLIC_IP> private_ip=<AIO_PRIVATE_IP>

   [aio:vars]
   ansible_user=<USERNAME>
   ansible_ssh_common_args='-o StrictHostKeyChecking=accept-new'
   ansible_ssh_private_key_file=<PATH_TO_PRIVATE_KEY_FILE>

Where:

-  ``ansible_host`` specifies the public IP address or hostname Ansible uses to connect to the all-in-one node. Replace ``<AIO_PUBLIC_IP>`` with the actual public IP address or hostname of the endpoint that hosts the Wazuh central components.
-  ``private_ip`` specifies the private IP address used for internal communication between the Wazuh components deployed on the all-in-one (AIO) node. Replace ``<AIO_PRIVATE_IP>`` with the actual private IP address assigned to the endpoint.
-  In a local subnet, set ``ansible_host`` and ``private_ip`` to the same address.
-  ``ansible_user`` specifies the remote user account Ansible uses to connect over SSH. Replace ``<USERNAME>`` with a valid user account that has the required privileges on the endpoints.
-  ``ansible_ssh_private_key_file`` specifies the SSH private key used by Ansible to connect to the target hosts. Replace ``<PATH_TO_PRIVATE_KEY_FILE>`` with the full path of the private key file on the Ansible control node.
-  ``ansible_ssh_common_args='-o StrictHostKeyChecking=accept-new'`` makes SSH accept the host key of an endpoint it hasn't connected to before, and refuse a host key that changed. Remove it if the Ansible control node already trusts the host keys of the endpoints.

.. note::

   The Wazuh manager creates tokens only for addresses in the certificate it presents to agents. By default, the certificate of each Wazuh manager node holds its node name, for example manager, its host name, its ``private_ip`` value, and its ``ansible_host`` value. To use another address, such as an FQDN or a load balancer, add it before you deploy the central components. For an all-in-one deployment, use ``wazuh_manager_ips``.

Run the all-in-one playbook
~~~~~~~~~~~~~~~~~~~~~~~~~~~

#. Run the command below from the playbook directory on the Ansible control node:

   .. code-block:: console

      # ansible-playbook wazuh-aio.yml|WAZUH_ANSIBLE_PRERELEASE_OPTION| -K

   .. only:: prerelease

      The ``-e "source=prerelease"`` option installs the release candidate packages from the pre-release repository. Omit it to install a published release.

   The ``-K`` option makes Ansible ask for the ``BECOME password``, which is the sudo password of ``<USERNAME>`` on the targets. Press **Enter** if ``<USERNAME>`` can use sudo without a password.

   At the end, the run shows a summary with the Wazuh dashboard address, the file on the Ansible control node that holds the admin password, and the state of each Wazuh service.

#. Run the following command on the all-in-one node to check that the services are active. The output shows active once for each service.

   -  Wazuh indexer, Wazuh manager, and Wazuh dashboard:

      .. code-block:: console

         # systemctl is-active wazuh-indexer wazuh-manager wazuh-dashboard

   .. note::

      Access the Wazuh dashboard at ``https://<AIO_PUBLIC_IP>`` and log in as ``admin``. The first run generates a random password for this user. Run the following command on the Ansible control node to read it:

      .. code-block:: console

         # cat /etc/ansible/roles/wazuh-ansible/deployment-credentials/WAZUH_INDEXER_ADMIN_PASSWORD; echo

      Refer to the :ref:`ansible_managing_passwords` section for other generated passwords and how to change them.

Distributed deployment
^^^^^^^^^^^^^^^^^^^^^^

The ``wazuh-distributed.yml`` playbook builds the Wazuh cluster from the ``indexers``, ``managers``, and ``dashboards`` groups of the inventory, with any number of hosts in each group. The example in this guide installs three Wazuh indexer nodes, a Wazuh manager master node and worker node, and a Wazuh dashboard, each on its own host.

Access the wazuh-ansible directory for the distributed deployment
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Each clone of the Wazuh Ansible repository holds one deployment. If you already deployed Wazuh from ``/etc/ansible/roles/wazuh-ansible/``, for example the all-in-one deployment, clone the repository into another directory and use it instead. Otherwise, the distributed deployment reuses the passwords of the first one. Change to the directory where you cloned the Wazuh Ansible repository:

.. code-block:: console

   # cd /etc/ansible/roles/wazuh-ansible/

You don't need to edit ``wazuh-distributed.yml``. It reads the nodes from the ``indexers``, ``managers``, and ``dashboards`` groups of the inventory. The first host of ``managers`` is the master node, and the other hosts of ``managers`` are worker nodes. The playbook checks the inventory first, then configures the Wazuh indexer nodes, the Wazuh manager master node, the worker nodes, and the Wazuh dashboard, and ends with a summary.

Configure the distributed inventory
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The ``wazuh-distributed.yml`` file allows you to deploy a distributed Wazuh environment. For this guide, the architecture includes 2 Wazuh manager nodes, 3 Wazuh indexer nodes, and a Wazuh dashboard node. Add the public and private IP addresses of the endpoints where you install the components of the cluster to the ``inventory.ini`` file in the ``/etc/ansible/roles/wazuh-ansible`` directory. You can also copy ``inventory/cluster.ini.example`` to ``inventory.ini`` and replace its placeholders.

The contents of the inventory file below:

.. code-block:: ini
   :emphasize-lines: 2-4,7,8,11,19,21

   [indexers]
   indexer-1 ansible_host=<INDEXER1_PUBLIC_IP> private_ip=<INDEXER1_PRIVATE_IP>
   indexer-2 ansible_host=<INDEXER2_PUBLIC_IP> private_ip=<INDEXER2_PRIVATE_IP>
   indexer-3 ansible_host=<INDEXER3_PUBLIC_IP> private_ip=<INDEXER3_PRIVATE_IP>

   [managers]
   manager-1 ansible_host=<MANAGER1_PUBLIC_IP> private_ip=<MANAGER1_PRIVATE_IP>
   manager-2 ansible_host=<MANAGER2_PUBLIC_IP> private_ip=<MANAGER2_PRIVATE_IP>

   [dashboards]
   dashboard ansible_host=<DASHBOARD_PUBLIC_IP> private_ip=<DASHBOARD_PRIVATE_IP>

   [wazuh:children]
   indexers
   managers
   dashboards

   [wazuh:vars]
   ansible_user=<USERNAME>
   ansible_ssh_common_args='-o StrictHostKeyChecking=accept-new'
   ansible_ssh_private_key_file=<PATH_TO_PRIVATE_KEY_FILE>

Where:

-  ``ansible_host`` specifies the public IP address or hostname Ansible uses to connect to the target node. Replace ``<INDEXER1_PUBLIC_IP>``, ``<INDEXER2_PUBLIC_IP>``, ``<INDEXER3_PUBLIC_IP>``, ``<MANAGER1_PUBLIC_IP>``, ``<MANAGER2_PUBLIC_IP>``, and ``<DASHBOARD_PUBLIC_IP>`` with the actual public IP addresses or hostnames of the Wazuh indexer, Wazuh manager, and Wazuh dashboard nodes.
-  ``private_ip`` variable contains the private IP address used for the internal cluster communication. Replace ``<INDEXER1_PRIVATE_IP>``, ``<INDEXER2_PRIVATE_IP>``, ``<INDEXER3_PRIVATE_IP>``, ``<MANAGER1_PRIVATE_IP>``, ``<MANAGER2_PRIVATE_IP>``, and ``<DASHBOARD_PRIVATE_IP>`` with the actual private IP addresses assigned to the endpoints.
-  In a local subnet, set ``ansible_host`` and ``private_ip`` to the same address.
-  ``ansible_ssh_private_key_file`` specifies the SSH private key used by Ansible to connect to the target hosts. Replace ``<PATH_TO_PRIVATE_KEY_FILE>`` with the full path of the private key file on the Ansible control node.
-  ``ansible_ssh_common_args='-o StrictHostKeyChecking=accept-new'`` makes SSH accept the host key of an endpoint it hasn't connected to before, and refuse a host key that changed. Remove it if the Ansible control node already trusts the host keys of the endpoints.
-  ``ansible_user`` variable specifies the SSH user for the nodes when it's the same. Replace ``<USERNAME>`` with a valid user account that has the required privileges on the endpoints. Specify this variable for each ``ansible_host`` if the SSH users are different. For example:

   .. code-block:: ini

      indexer-1 ansible_host=<INDEXER1_PUBLIC_IP> private_ip=<INDEXER1_PRIVATE_IP> ansible_user=ubuntu
      indexer-2 ansible_host=<INDEXER2_PUBLIC_IP> private_ip=<INDEXER2_PRIVATE_IP> ansible_user=admin

Keep the group names ``indexers``, ``managers``, and ``dashboards``. You choose the host names, and each group can hold any number of hosts. The first host of ``managers`` is the master node, and the other hosts of ``managers`` are worker nodes. Each node is named after its inventory host name, unless you set ``wazuh_node_name`` on its line. Put each host in one group only. To install two components on one machine, use two host names with the same ``ansible_host``. The worker nodes and the Wazuh dashboard reach the master node at its ``private_ip``. The Wazuh dashboard connects to the Wazuh manager API through that address, so the address must be in the Wazuh manager API certificate. To add other addresses to that certificate, such as a load balancer in front of the Wazuh manager API, add ``api_san=["<API_ADDRESS>"]`` to a ``[managers:vars]`` section of the inventory before the first run.

.. note::

   The Wazuh manager creates tokens only for addresses in the certificate it presents to agents. By default, the certificate of each Wazuh manager node holds its node name, for example manager, its host name, its ``private_ip`` value, and its ``ansible_host`` value. To use another address, such as an FQDN or a load balancer, add it before you deploy the central components.

   In a cluster, add ``extra_ips='["<ADDRESS>"]'`` to the line of the Wazuh manager node in the inventory, for an address unique to that node. For an address every node shares, add ``agent_san=["<ADDRESS>"]`` to a ``[managers:vars]`` section of the inventory. Also, set ``wazuh_enrollment_token_address`` to the ``agent_san`` address when you run the agent playbook or, if you use your own token, generate the tokens for it, because the master node creates tokens only for addresses in its own certificate. For any other address, the command fails with ``address not in certificate SAN``.

Run the distributed playbook
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

#. The ``-K`` option makes Ansible ask for the BECOME password, which is the sudo password of ``<USERNAME>`` on the targets. Press Enter if ``<USERNAME>`` can use sudo without a password. Run the command below from the playbook directory on the Ansible control node:

   .. code-block:: console

      # ansible-playbook wazuh-distributed.yml|WAZUH_ANSIBLE_PRERELEASE_OPTION| -K

   .. only:: prerelease

      The ``-e "source=prerelease"`` option installs the release candidate packages from the pre-release repository. Omit it to install a published release.

   The run first checks the inventory. If a group is empty, a host is in more than one group, or a node has no ``private_ip``, it stops with a message that says what to fix. At the end, the run shows a summary with the Wazuh dashboard address, the file on the Ansible control node that holds the ``admin`` password, and the state of each Wazuh service on each host.

#. Check the status of each service on the nodes that run it. Each command shows active (running).

   -  Wazuh indexer:

      .. code-block:: console

         # systemctl status wazuh-indexer

   -  Wazuh dashboard:

      .. code-block:: console

         # systemctl status wazuh-dashboard

   -  Wazuh manager:

      .. code-block:: console

         # systemctl status wazuh-manager

   .. note::

      Access the Wazuh dashboard at ``https://<DASHBOARD_PUBLIC_IP>`` and log in as ``admin``. The playbook generates a random password for this user during the first run. Run the following command on the Ansible control node to read it. Replace ``<CLONE_DIRECTORY>`` with the directory of the clone you ran ``wazuh-distributed.yml`` from, for example ``/etc/ansible/roles/wazuh-ansible``:

      .. code-block:: console

         # cat <CLONE_DIRECTORY>/deployment-credentials/WAZUH_INDEXER_ADMIN_PASSWORD; echo

      Refer to the :ref:`ansible_managing_passwords` section for other generated passwords and how to change them.

.. _ansible_managing_passwords:

Managing the Wazuh passwords
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The passwords of the deployment are kept on the Ansible control node, one file per Wazuh user, in the ``/etc/ansible/roles/wazuh-ansible/deployment-credentials`` directory. In a distributed deployment, the playbook generates them during the first run. In an all-in-one deployment, the Wazuh packages generate them when they are installed, and the playbook copies them to that directory.

+-----------------------------------------+---------------------------+------------------------------------------------------------+
| File                                    | User                      | Description                                                |
+=========================================+===========================+============================================================+
| ``WAZUH_INDEXER_ADMIN_PASSWORD``        | ``admin``                 | Wazuh dashboard login and Wazuh indexer API administration |
+-----------------------------------------+---------------------------+------------------------------------------------------------+
| ``WAZUH_INDEXER_KIBANASERVER_PASSWORD`` | ``kibanaserver``          | Connection from the Wazuh dashboard to the Wazuh indexer   |
+-----------------------------------------+---------------------------+------------------------------------------------------------+
| ``WAZUH_INDEXER_MANAGER_PASSWORD``      | ``wazuh-manager``         | Wazuh indexer connector on the Wazuh manager               |
+-----------------------------------------+---------------------------+------------------------------------------------------------+
| ``WAZUH_MANAGER_API_PASSWORD``          | ``wazuh``                 | Wazuh manager API                                          |
+-----------------------------------------+---------------------------+------------------------------------------------------------+
| ``WAZUH_MANAGER_WUI_PASSWORD``          | ``wazuh-internal-client`` | Connection from the Wazuh dashboard to the Wazuh manager   |
|                                         |                           | API                                                        |
+-----------------------------------------+---------------------------+------------------------------------------------------------+

To use your own passwords instead of generated ones, set the ``wazuh_credentials_overrides`` variable on the first run. The playbook uses a supplied password only for a key that has no file in ``deployment-credentials`` yet. For example, store the passwords in a file encrypted with Ansible Vault:

.. code-block:: console

   # cd /etc/ansible/roles/wazuh-ansible/
   # ansible-vault create credentials-overrides.yml

Add the keys you want to set, then save the file. The playbook generates a password for every key you leave out:

.. code-block:: yaml
   :emphasize-lines: 2,3

   wazuh_credentials_overrides:
     WAZUH_INDEXER_ADMIN_PASSWORD: "<ADMIN_PASSWORD>"
     WAZUH_MANAGER_API_PASSWORD: "<API_PASSWORD>"

Each password must have 12 to 64 characters from ``A-Z a-z 0-9 . , _ + : @ % ^ = ~ -``. It must include at least one uppercase letter, one lowercase letter, one digit, and one of those symbols. Pass the file on the first run, for example:

.. code-block:: console

   # ansible-playbook wazuh-aio.yml|WAZUH_ANSIBLE_PRERELEASE_OPTION| -e @credentials-overrides.yml --ask-vault-pass -K

.. only:: prerelease

   The ``-e "source=prerelease"`` option installs the release candidate packages from the pre-release repository. Omit it to install a published release.

To change a password, see :doc:`Password management </user-manual/user-administration/password-management>`. After you change a password with the Wazuh passwords tool, write the new value to the file of its key on the Ansible control node. In a distributed deployment, later runs use the ``admin`` and ``wazuh`` users to check the Wazuh indexer and the Wazuh manager API. They stop if either password is rejected. In an all-in-one deployment, the next run copies the new passwords to ``deployment-credentials`` itself. If the tool generated the new password, read it from ``/etc/wazuh-indexer/export/credentials.env`` or ``/etc/wazuh-manager/export/credentials.env`` on the host where you ran the tool. For example, after you change the ``admin`` password, run:

.. code-block:: console

   # printf '%s' '<NEW_ADMIN_PASSWORD>' > /etc/ansible/roles/wazuh-ansible/deployment-credentials/WAZUH_INDEXER_ADMIN_PASSWORD

After you change the ``kibanaserver`` or ``wazuh-internal-client`` password, update the Wazuh dashboard keystore on each Wazuh dashboard node, and restart the Wazuh dashboard. For example, for ``wazuh-internal-client``, replace ``<NEW_WUI_PASSWORD>`` with the new password and run:

.. code-block:: console
   :emphasize-lines: 1,5

   # printf '%s' '<NEW_WUI_PASSWORD>' | OSD_PATH_CONF=/etc/wazuh-dashboard /usr/share/wazuh-dashboard/bin/opensearch-dashboards-keystore --allow-root add -f --stdin wazuh_core.hosts.default.password
   # chown root:wazuh-dashboard /etc/wazuh-dashboard/opensearch_dashboards.keystore
   # chmod 640 /etc/wazuh-dashboard/opensearch_dashboards.keystore
   # sed -i '/^WAZUH_MANAGER_WUI_PASSWORD=/d' /etc/wazuh-dashboard/local.env
   # echo 'WAZUH_MANAGER_WUI_PASSWORD=<NEW_WUI_PASSWORD>' >> /etc/wazuh-dashboard/local.env
   # systemctl restart wazuh-dashboard

In an all-in-one deployment, skip these commands. The Wazuh passwords tool already updates the Wazuh dashboard keystore and ``/etc/wazuh-dashboard/local.env`` on that host, and restarts the Wazuh dashboard. For ``kibanaserver``, write ``opensearch.password`` and set ``WAZUH_INDEXER_KIBANASERVER_PASSWORD`` instead.

After you change the ``wazuh-manager`` password in a distributed deployment, write the new password to the Wazuh manager keystore and to ``/etc/wazuh-manager/local.env`` on each Wazuh manager node. Stop the Wazuh manager before you write the keystore. For example, replace ``<NEW_MANAGER_PASSWORD>`` with the new password and run:

.. code-block:: console
   :emphasize-lines: 2,4

   # systemctl stop wazuh-manager
   # printf '%s' '<NEW_MANAGER_PASSWORD>' | /var/wazuh-manager/bin/wazuh-manager-keystore -f indexer -k password
   # sed -i '/^WAZUH_INDEXER_MANAGER_PASSWORD=/d' /etc/wazuh-manager/local.env
   # echo 'WAZUH_INDEXER_MANAGER_PASSWORD=<NEW_MANAGER_PASSWORD>' >> /etc/wazuh-manager/local.env
   # systemctl start wazuh-manager

The files in ``deployment-credentials`` hold the passwords in plain text. Restrict access to them. To read a password, open the corresponding file for the Wazuh user. For example, run the following command to read the password of the ``wazuh`` user:

.. code-block:: console

   # cat /etc/ansible/roles/wazuh-ansible/deployment-credentials/WAZUH_MANAGER_API_PASSWORD; echo

.. note::

   Later runs of the playbook from the same directory reuse these passwords. In a distributed deployment, a run from another directory stops with an error, because the hosts already hold the root CA of the first deployment. To recover, run the playbook from the directory of the clone that installed the deployment. If you lost that directory, restore its ``deployment-credentials`` and ``deployment-config-files`` directories from your backup first. In an all-in-one deployment, the playbook reads the passwords back from the host, so a run from another directory, or after you delete ``deployment-credentials``, completes and writes the passwords again.

Certificates and root CA
^^^^^^^^^^^^^^^^^^^^^^^^

The playbook handles the passwords, the root CA, and the certificates differently in each deployment type:

+---------------+--------------------------------------------------+------------------------------------------------------------------------+
|               | All-in-one deployment                            | Distributed deployment                                                 |
+===============+==================================================+========================================================================+
| Passwords     | The Wazuh packages generate them when they are   | The playbook generates them once on the Ansible control node, keeps    |
|               | installed, except the ones you supply. The       | them in ``deployment-credentials``, and writes them to                 |
|               | playbook copies them to                          | ``/etc/<PACKAGE>/local.env`` on each host before the package is        |
|               | ``deployment-credentials``.                      | installed.                                                             |
+---------------+--------------------------------------------------+------------------------------------------------------------------------+
| Root CA       | Each Wazuh package creates its own root CA on    | The playbook creates one root CA for the whole deployment, once, on    |
|               | the host, in ``/etc/<PACKAGE>/ca``.              | the Ansible control node, in ``deployment-config-files/wazuh-ca``. Its |
|               |                                                  | private key never leaves the Ansible control node. The hosts receive   |
|               |                                                  | only ``root-ca.pem``.                                                  |
+---------------+--------------------------------------------------+------------------------------------------------------------------------+
| Certificates  | Each Wazuh package issues its own certificates   | The playbook issues them on the Ansible control node from the root CA  |
|               | on the host.                                     | of the deployment, and places them on each host before the package is  |
|               |                                                  | installed. The packages use them and issue none.                       |
+---------------+--------------------------------------------------+------------------------------------------------------------------------+

To use your own root CA in a distributed deployment, place its ``root-ca.pem`` and ``root-ca.key`` files in ``/etc/ansible/roles/wazuh-ansible/deployment-config-files/wazuh-ca`` before the first run. Back up the ``deployment-credentials`` and ``deployment-config-files`` directories.

Each clone of the Wazuh Ansible repository holds one deployment. To deploy another environment, clone the repository into another directory and run the playbook from there. The passwords of that deployment are in the ``deployment-credentials`` directory of that clone, so read them there, not in ``/etc/ansible/roles/wazuh-ansible/``.

Running the playbook again from the same directory keeps the passwords, the root CA, and the certificates. It leaves the installed Wazuh packages as they are. It restarts a service only when its configuration changes.

Adding a Wazuh indexer node
^^^^^^^^^^^^^^^^^^^^^^^^^^^

To add a Wazuh indexer node to a distributed deployment, add the node to the ``[indexers]`` group of the inventory. Then run the playbook again for the whole inventory, without ``--limit``. The existing Wazuh indexer nodes restart at the same time, so the Wazuh indexer cluster is unavailable until they join it again. The security configuration of the cluster, with its users, roles, and passwords, is kept. The playbook adds the new node to the configuration of the Wazuh manager and Wazuh dashboard, and restarts those services.

Installing the Wazuh agent
--------------------------

The ``wazuh-agent`` role installs Wazuh agents on Linux, Windows, and macOS endpoints and enrolls them in the Wazuh manager using an enrollment token. The Ansible control node requires SSH access to Linux and macOS endpoints and WinRM access to Windows endpoints.

Prerequisites
^^^^^^^^^^^^^

Before deploying Wazuh agents with Ansible, check that the ``ansible.windows`` collection is installed on the Ansible control node. The ``wazuh-agent`` role uses it for Windows endpoints. The ``ansible-galaxy install -r requirements.yml`` command in :doc:`Deploying Wazuh <index>` installs it with the other required collections. Run the following command to confirm:

.. code-block:: console

   # ansible-galaxy collection list ansible.windows

.. note::

   The Ansible control node must reach Linux and macOS endpoints over SSH with a key. It reaches Windows endpoints over WinRM HTTPS, with the pywinrm Python package installed on the control node. See :doc:`Requirements <requirements>`.

   Add the endpoints to the ``[agents]`` group of the ``inventory.ini`` file, as shown in :ref:`Prepare the playbook <ansible_agent_prepare>`.

.. _ansible_agent_token:

Generate an enrollment token
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

When ``wazuh_enrollment_token`` is not set, the agent playbook creates the enrollment token on the Wazuh manager of the inventory: the first host of the ``aio`` group or, in a distributed deployment, the master node, which is the first host of the ``managers`` group. The token allows one enrollment for each agent host of the run and expires after one day. By default, the token names the ``ansible_host`` of the Wazuh manager, so the agents must be able to resolve and reach that address. If they can't, set ``wazuh_enrollment_token_address`` to an address they reach that is in the Wazuh manager certificate, such as its ``private_ip``. Follow the steps below only to use your own token.

Run the following command on the Wazuh manager to generate an enrollment token. In a Wazuh cluster, run it on the master node, because worker nodes do not create tokens. Replace ``<WAZUH_MANAGER_ADDRESS>`` with the IP address or FQDN that the agents use to reach the Wazuh manager.

.. code-block:: console

   # /var/wazuh-manager/bin/wazuh-manager-authd --create-enrollment-token --address <WAZUH_MANAGER_ADDRESS>

The command output looks similar to this:

.. code-block:: none
   :class: output

   <ENROLLMENT_TOKEN>
   id: <TOKEN_ID>
   endpoint: <WAZUH_MANAGER_ADDRESS>
   expires: <TOKEN_EXPIRY_TIMESTAMP>
   pin: <CA_PIN>
   credential: yes

If ``<WAZUH_MANAGER_ADDRESS>`` is an IP address, the command also prints ``WARNING: the token address '<WAZUH_MANAGER_ADDRESS>' is an IP address: the token stops working if the manager's address changes. Use a DNS name if the manager's IP address can change.`` The token still works.

Copy the first line, ``<ENROLLMENT_TOKEN>``. The token is valid for 30 days and can be used to enroll several agents until it expires.

Store the token with Ansible Vault on the Ansible control node. Replace ``<ENROLLMENT_TOKEN>`` with the token you copied. The commands save it, encrypted, in ``group_vars/agents/vault.yml`` next to the playbook, and Ansible loads it for the ``agents`` group:

.. code-block:: console
   :emphasize-lines: 3

   # cd /etc/ansible/roles/wazuh-ansible/
   # mkdir -p group_vars/agents
   # ansible-vault encrypt_string '<ENROLLMENT_TOKEN>' --name 'wazuh_enrollment_token' >> group_vars/agents/vault.yml

To replace the token later, for example when it expires, first delete the old ``wazuh_enrollment_token`` entry from ``group_vars/agents/vault.yml``. The entry is the line with that name and the indented lines under it, for example:

.. code-block:: yaml
   :emphasize-lines: 3

   wazuh_enrollment_token: !vault |
             $ANSIBLE_VAULT;1.1;AES256
             <ENCRYPTED_DATA>

If you don't delete it, the file holds two ``wazuh_enrollment_token`` entries. The agent playbook then uses the last one and warns ``found a duplicate dict key`` on every run.

.. note::

   ``ansible-vault`` prompts for a new vault password. You need the same password when you run the agent playbook. To avoid prompts, use ``--vault-password-file <FILE>`` instead of ``--ask-vault-pass``.

.. _ansible_agent_prepare:

Prepare the playbook
^^^^^^^^^^^^^^^^^^^^

You don't need to edit ``wazuh-agent.yml``. Set ``wazuh_enrollment_token`` and ``wazuh_ssl_verification`` in the inventory, in ``group_vars``, or with ``-e``.

Add the endpoints where you install the Wazuh agent to the ``agents`` group of the ``inventory.ini`` file. Keep the hosts of the central components in the file, so that the playbook can create the enrollment token on the Wazuh manager.

The contents of the inventory file below:

.. code-block:: ini
   :emphasize-lines: 2,3,6,8

   [agents]
   agent1 ansible_host=<WAZUH_AGENT1_IP>
   agent2 ansible_host=<WAZUH_AGENT2_IP>

   [agents:vars]
   ansible_user=<USERNAME>
   ansible_ssh_common_args='-o StrictHostKeyChecking=accept-new'
   ansible_ssh_private_key_file=<PATH_TO_PRIVATE_KEY_FILE>

Where:

-  ``ansible_host`` specifies the IP address of the endpoint where you install the Wazuh agent. Replace ``<WAZUH_AGENT1_IP>`` and ``<WAZUH_AGENT2_IP>`` with the actual IP addresses or hostnames of the Wazuh agent endpoints.
-  ``ansible_user`` specifies the remote user account Ansible uses to connect over SSH. Replace ``<USERNAME>`` with a valid user account that has the required privileges on the endpoints.
-  ``ansible_ssh_private_key_file`` specifies the SSH private key used by Ansible to connect to the target hosts. Replace ``<PATH_TO_PRIVATE_KEY_FILE>`` with the full path of the private key file on the Ansible control node.
-  ``ansible_ssh_common_args='-o StrictHostKeyChecking=accept-new'`` makes SSH accept the host key of an endpoint it hasn't connected to before, and refuse a host key that changed. Remove it if the Ansible control node already trusts the host keys of the endpoints.

To install Windows agents, add the following configuration to the ``[agents]`` section in the ``inventory.ini`` file:

.. code-block:: ini

   windows_agent ansible_host=<WINDOWS_AGENT_IP>  ansible_connection=winrm  ansible_port=5986  ansible_winrm_transport=ntlm  ansible_user=<WINDOWS_USERNAME>  ansible_password="{{ vault_wazuh_agent_windows_password }}" ansible_winrm_server_cert_validation=ignore

Where:

-  ``ansible_host`` specifies the IP address of the endpoint where you install the Wazuh agent. Replace ``<WINDOWS_AGENT_IP>`` with the IP address or hostname of the Windows endpoint.
-  ``ansible_user`` specifies the username of an administrator account on the endpoint.
-  ``ansible_password`` specifies the password of an administrator account on the endpoint. The warning below stores it with Ansible Vault.
-  ``ansible_connection=winrm`` and ``ansible_port=5986`` make Ansible connect to a Windows endpoint over WinRM HTTPS. ``ansible_winrm_transport=ntlm`` makes Ansible sign in with NTLM. ``ansible_winrm_server_cert_validation=ignore`` skips the check of the WinRM certificate. Remove it if a CA that the control node trusts signed the certificate.

.. warning::

   Users on the control node can read the ``inventory.ini`` file. Store the password with Ansible Vault instead of in plaintext. Replace ``<WINDOWS_PASSWORD>`` with the password:

   .. code-block:: console
      :emphasize-lines: 3

      # cd /etc/ansible/roles/wazuh-ansible/
      # mkdir -p group_vars/agents
      # ansible-vault encrypt_string '<WINDOWS_PASSWORD>' --name 'vault_wazuh_agent_windows_password' >> group_vars/agents/vault.yml

   To use a plaintext password instead, set ``ansible_password=<WINDOWS_PASSWORD>`` and restrict who can read the ``inventory.ini`` file.

   After you vault the password, run ``ansible`` commands that reach the Windows endpoint from ``/etc/ansible/roles/wazuh-ansible/``, and add ``--ask-vault-pass``. For example, run ``ansible windows_agent -m win_ping --ask-vault-pass``, where ``windows_agent`` is the name of the Windows endpoint in the ``inventory.ini`` file.

.. _ansible_agent_run:

Run the Wazuh agent playbook
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

#. The ``-K`` option makes Ansible ask for the BECOME password, which is the sudo password of ``<USERNAME>`` on the targets. Press Enter if ``<USERNAME>`` can use sudo without a password. Run the command below from the playbook directory on the Ansible control node:

   .. code-block:: console

      # ansible-playbook wazuh-agent.yml|WAZUH_ANSIBLE_PRERELEASE_OPTION| -K

   .. only:: prerelease

      The ``-e "source=prerelease"`` option installs the release candidate packages from the pre-release repository. Omit it to install a published release.

   Add ``--ask-vault-pass`` if you stored a value with Ansible Vault, such as your own token or the Windows password.

   .. note::

      The playbook passes ``wazuh_enrollment_token`` and ``wazuh_ssl_verification`` to the Wazuh agent installer only when it installs the agent. On an endpoint where the Wazuh agent is already installed, a new run skips the installation and applies neither value. The run doesn't wait for enrollment. If an agent did not enroll, for example because it can't reach the token address or its token expired, the summary at the end of the run shows ``not enrolled (see the agent log)``. The agent log is ``/var/ossec/logs/ossec.log`` on Linux, ``/Library/Ossec/logs/ossec.log`` on macOS, and ``C:\Program Files (x86)\ossec-agent\ossec.log`` on Windows. Remove the Wazuh agent from the endpoint and run the playbook again. If the agent was enrolled before, first remove it from the Wazuh manager too. Otherwise, the Wazuh manager rejects it as a duplicate name. Each run without your own token creates a new enrollment token, even when every agent is already installed.

#. Check the status of the Wazuh agent:

   -  Wazuh agent status on the endpoint

      +------------------------------------+-----------------------------------------------+----------------------------------+
      | Linux                              | macOS                                         | Windows                          |
      +====================================+===============================================+==================================+
      | ``# systemctl status wazuh-agent`` | ``# /Library/Ossec/bin/wazuh-control status`` | ``> Get-Service -Name WazuhSVC`` |
      +------------------------------------+-----------------------------------------------+----------------------------------+

#. Navigate to **Agents management** > **Summary** on the Wazuh dashboard to confirm the agent is enrolled.

Remove or upgrade a deployment
------------------------------

To remove the deployment, follow :doc:`Uninstalling the Wazuh central components </installation-guide/uninstalling-wazuh/central-components>` on each host of the deployment, and check that ``/etc/wazuh-indexer``, ``/etc/wazuh-manager``, and ``/etc/wazuh-dashboard`` are removed. Uninstalling a package can keep part of them. In a distributed deployment, a deployment from another clone otherwise stops at the Wazuh credentials role, because the host still holds the root CA of the old one.

In the clone on the Ansible control node, ``deployment-credentials`` holds the passwords of the deployment. In a distributed deployment, ``deployment-config-files/wazuh-ca`` holds its root CA, the CA private key, and the certificates. A later run from the same clone installs the deployment again with the same passwords and, in a distributed deployment, the same root CA and certificates. In an all-in-one deployment, the Wazuh packages create new root CAs. Remove those directories only if you do not deploy from that clone again.

Wazuh agents need a new enrollment to join a new deployment, even one from the same clone. :doc:`Remove the Wazuh agent </installation-guide/uninstalling-wazuh/agent>` from each endpoint. If you use your own token, generate a new one on the new deployment and store it in place of the old one, as :ref:`Generate an enrollment token <ansible_agent_token>` describes. Then run the agent playbook again.

To upgrade between 5.x releases, upgrade each component as its documentation describes. You can't upgrade a Wazuh manager 4.x in place. Deploy Wazuh 5.0 on new hosts. The playbooks don't manage the rest of the configuration, so make the configuration changes that the :ref:`Wazuh Ansible deployments <migration_guide_wazuh_ansible_deployments>` section of the Migration guide describes in the configuration files on each host. Later runs of the playbook keep these changes, except for the settings the roles write. In ``opensearch.yml``, the roles write ``network.host``, ``node.name``, the cluster discovery settings, and ``plugins.security.nodes_dn``. They also write the JVM heap size in ``jvm.options``. In ``wazuh-manager.conf``, they write the Wazuh indexer hosts and the cluster node settings. In ``opensearch_dashboards.yml``, they write ``opensearch.hosts`` and the Wazuh manager URL. The playbook resets these settings and restarts the services whose files it changed.
