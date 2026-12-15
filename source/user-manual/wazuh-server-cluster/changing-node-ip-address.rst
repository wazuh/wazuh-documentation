.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to change the IP address of a Wazuh manager worker node or master node, and how to move the Wazuh agents that report to it.

.. _wazuh_manager_cluster_changing_the_ip_address_of_a_wazuh_manager_node:

Changing the IP address of a Wazuh manager node
===============================================

.. _wazuh_manager_cluster_changing_the_ip_address_of_a_worker_node:

Changing the IP address of a worker node
----------------------------------------

When a worker node gets a new IP address, its certificates and the Wazuh agents that report to it need the new address. Complete these steps in order. The Wazuh dashboard needs no change, because it connects to the Wazuh manager API on the master node only.

Add the new IP address to the node alongside the old one, and keep the old address until you finish :ref:`Remove the old address <wazuh_manager_cluster_remove_the_old_address>`. If the old address is already gone, the Wazuh agents that report to this node disconnect until you move them.

If Wazuh agents reach the cluster through a load balancer, they dial the load balancer address and need no change. Skip :ref:`Move the Wazuh agents <wazuh_manager_cluster_move_the_wazuh_agents>` for them. If the load balancer passes TLS through to the nodes, keep its address in ``--agent-san`` when you issue the certificates. Point the load balancer backend at the new address of the node before the node stops answering on the old one.

Check these points before you start.

-  If a firewall or security group filters traffic by address, allow the new address on the same ports as the old one. Wazuh agents connect to TCP port ``1517`` on every node, and Wazuh 4.x agents also to ports ``1514`` and ``1515``. Worker nodes connect to the master node on TCP port ``1516``, and the Wazuh dashboard connects to it on TCP port ``55000``.
-  If Wazuh agents connect to the node with a DNS name that its agent listener certificate lists, point that name to the new address. Those Wazuh agents need no change, so we recommend DNS names for nodes whose address can change.
-  If the Wazuh indexer runs on the same host and its address changes too, it needs its own certificates and settings for the new address. Also set the new address in ``<indexer><hosts>`` of ``/etc/wazuh-manager/wazuh-manager.conf`` on every Wazuh manager node. Set it in ``opensearch.hosts`` of ``/etc/wazuh-dashboard/opensearch_dashboards.yml`` too.
-  To change the address of more than one node, complete these steps for one node at a time, through :ref:`Remove the old address <wazuh_manager_cluster_remove_the_old_address>`.

Issue certificates for the new address
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

#. On an endpoint that has the certificates tool, such as the first Wazuh indexer node, edit the manager section of the ``/usr/share/wazuh-indexer/tools/config.yml`` file. List every Wazuh manager node of the cluster with the ``name`` and ``node_type`` that each node has. Set the ``ip`` value of the node to the new address, and every other ``ip`` value to the current address. Remove the indexer and dashboard sections, or replace their placeholder addresses. If you installed with the installation assistant, you can start from the ``config.yml`` file next to ``wazuh-install.sh``. It holds the addresses from the installation, so update any that changed since then. The script issues certificates for every Wazuh manager node in the file. Then run the script with the old and the new address:

   .. code-block:: console

      # rm -rf /usr/share/wazuh-indexer/tools/wazuh-certificates
      # WAZUH_CA_DIR=<CA_DIRECTORY> bash /usr/share/wazuh-indexer/tools/wazuh-certs-tool.sh -wm --agent-san <OLD_IP_ADDRESS> --agent-san <NEW_IP_ADDRESS>

   Replace ``<CA_DIRECTORY>`` with the absolute path of the directory that holds ``root-ca.pem`` and ``root-ca.key`` of the root certificate authority (CA) that issued the current ``remoted.pem`` file of the node. In a step-by-step deployment, this is the CA in ``/etc/wazuh-manager/ca`` on the master node, not the Wazuh indexer CA in ``/etc/wazuh-indexer/ca``. To find it and copy it to the endpoint that has the tool, see :ref:`Find the root CA of the deployment <wazuh_manager_cluster_find_the_root_ca_of_the_deployment>`. Replace ``<OLD_IP_ADDRESS>`` and ``<NEW_IP_ADDRESS>`` with the old and new IP addresses of the node. The new certificates replace the current ones, so first list the current names with ``openssl x509 -in /etc/wazuh-manager/certs/remoted.pem -noout -ext subjectAltName`` on each node. Add every DNS name that Wazuh agents use as a ``dns`` value of the node in ``config.yml``, and add ``--agent-san`` for every other address that Wazuh agents still use to reach a node, such as a load balancer address. Don't add an address that a node no longer has.

   The ``--agent-san`` option adds both addresses to the agent listener certificate of every node. The old address keeps the Wazuh agents that still dial it connected until you move them. The master node mints enrollment tokens only for addresses in its own certificate.

Install the certificates
^^^^^^^^^^^^^^^^^^^^^^^^

#. On the node whose address changes and on the master node, back up the Wazuh manager configuration and certificates. The backup holds private keys, so keep it where only root can read it.

   .. code-block:: console

      # (umask 077 && tar -czf /root/wazuh-manager-config-$(date +%Y%m%d-%H%M%S).tar.gz -C / etc/wazuh-manager/)

   To roll back before you finish :ref:`Remove the old address <wazuh_manager_cluster_remove_the_old_address>`, run ``tar -xzf <BACKUP_FILE> -C /`` on each node you changed, and restart the Wazuh manager there. Replace ``<BACKUP_FILE>`` with the path of the backup file. Then move each Wazuh agent you already moved back to the old address, with a token for the old address.

#. Copy ``<NODE_NAME>-remoted.pem``, ``<NODE_NAME>-remoted-key.pem``, ``<NODE_NAME>-apid.pem``, and ``<NODE_NAME>-apid-key.pem`` to the node whose address changes. Install them from the directory that holds them, and restart the Wazuh manager:

   .. code-block:: console

      # install -m 0640 -o root -g wazuh-manager <NODE_NAME>-remoted.pem /etc/wazuh-manager/certs/remoted.pem
      # install -m 0640 -o root -g wazuh-manager <NODE_NAME>-remoted-key.pem /etc/wazuh-manager/certs/remoted-key.pem
      # install -m 0640 -o root -g wazuh-manager <NODE_NAME>-apid.pem /etc/wazuh-manager/certs/apid.pem
      # install -m 0640 -o root -g wazuh-manager <NODE_NAME>-apid-key.pem /etc/wazuh-manager/certs/apid-key.pem
      # systemctl restart wazuh-manager

   Replace ``<NODE_NAME>`` with the name of the node in ``config.yml``. On the master node, install its new ``remoted.pem`` and ``remoted-key.pem`` files the same way, and restart the Wazuh manager.

   Each restart briefly interrupts the Wazuh agents that report to the node. They keep events in memory and send them when the node answers again. When that memory buffer is full, they drop new events.

   The script writes these files to the ``/usr/share/wazuh-indexer/tools/wazuh-certificates/`` directory. After you install them, remove that directory, because it holds the private keys of every node.

#. On both nodes, check that the agent listener certificate lists the new address:

   .. code-block:: console

      # openssl x509 -in /etc/wazuh-manager/certs/remoted.pem -noout -ext subjectAltName

#. A worker node connects to the master node, so its ``<cluster>`` block needs no change. On the master node, check that the worker node is in the cluster. The ADDRESS column shows the address that the worker node connects from, so it can show the old address until the node stops using it:

   .. code-block:: console

      # /var/wazuh-manager/bin/cluster_control -l

.. _wazuh_manager_cluster_move_the_wazuh_agents:

Move the Wazuh agents
^^^^^^^^^^^^^^^^^^^^^

#. On the master node, create an enrollment token for the new address:

   .. code-block:: console

      # /var/wazuh-manager/bin/wazuh-manager-authd --create-enrollment-token --address <NEW_IP_ADDRESS> --no-credential

#. On each Wazuh agent that reports to the node, install the token with ``--certs-only``, as in :ref:`Move an enrolled Wazuh agent <wazuh_manager_cluster_move_an_enrolled_wazuh_agent>`. The Wazuh agent keeps its ID and key, and its ``<endpoint>`` changes to the new address. The move works for every enrolled Wazuh agent, including Wazuh agents enrolled with a password. The Wazuh agent doesn't collect events while it is stopped for the move.

   On a Wazuh agent upgraded from 4.x that still has a ``<client><server>`` block, ``wazuh-agent-auth`` exits with status 6 and leaves the address. Set ``<endpoint>`` to the new address by hand, as in :ref:`Connect Wazuh agents to a single node <wazuh_manager_cluster_connect_wazuh_agents_to_a_single_node>`.

   A Wazuh agent that still runs 4.x connects to the legacy listener on port ``1514`` and doesn't use enrollment tokens. Set ``<address>`` in the ``<client><server>`` block of its ``ossec.conf`` file to the new address, and restart the Wazuh agent.

   To move a Wazuh agent later, for example one that was offline, create a new token for the new address and install it with ``--certs-only``. This also works after you remove the old address.

#. On the master node, check that each Wazuh agent is active:

   .. code-block:: console

      # /var/wazuh-manager/bin/cluster_control -a

.. _wazuh_manager_cluster_remove_the_old_address:

Remove the old address
^^^^^^^^^^^^^^^^^^^^^^

#. If ``<wpk_repository>`` in the ``<task-manager>`` section of ``/etc/wazuh-manager/wazuh-manager.conf`` names the old address, set it to the new address on every Wazuh manager node. Then restart the Wazuh manager on each of them. The setting names the old address when your copy of the agent upgrade packages is on the node. The Wazuh 4.x to 5.0 migration tool, ``wazuh-migrate.sh``, writes this setting when the packages don't come from packages.wazuh.com. Set the same value on every node, because each node refuses upgrade requests for another repository. If you run the migration tool again, give the new location with ``--packages``, because the tool keeps the old one.
#. After you move every Wazuh agent, run the script again without ``--agent-san <OLD_IP_ADDRESS>``, and install the certificates as in the previous steps. A Wazuh agent that still dials the old address then logs ``TLS verification failed`` and ``the certificate does not include that name``.
#. List the enrollment tokens on the master node, and revoke the token you created:

   .. code-block:: console

      # /var/wazuh-manager/bin/wazuh-manager-authd --list-enrollment-tokens
      # /var/wazuh-manager/bin/wazuh-manager-authd --revoke-enrollment-token <TOKEN_ID>

   Replace ``<TOKEN_ID>`` with the ID of each token that the list shows for the new address. Also revoke the tokens that the list shows for the old address, because Wazuh agents can't enroll through it anymore. If Wazuh agents reach the cluster through a load balancer, also replace the old address in the load balancer backend.

.. _wazuh_manager_cluster_changing_the_ip_address_of_the_master_node:

Changing the IP address of the master node
------------------------------------------

When the master node gets a new IP address, its certificates, the worker nodes, the Wazuh dashboard, and the Wazuh agents that report to it need the new address. Complete these steps in order. The Wazuh indexer needs no change for the Wazuh manager, because no Wazuh indexer setting names a Wazuh manager address.

Add the new IP address to the node alongside the old one, and keep the old address until you finish :ref:`Remove the old address <wazuh_manager_cluster_remove_the_old_address_2>`. If the old address is already gone, the Wazuh agents that report to this node disconnect until you move them.

If Wazuh agents reach the cluster through a load balancer, they dial the load balancer address and need no change. Skip :ref:`Move the Wazuh agents <wazuh_manager_cluster_move_the_wazuh_agents_2>` for them. If the load balancer passes TLS through to the nodes, keep its address in ``--agent-san`` when you issue the certificates. Point the load balancer backend at the new address of the master node before the node stops answering on the old one.

Before you start, check the points in :ref:`Changing the IP address of a worker node <wazuh_manager_cluster_changing_the_ip_address_of_a_worker_node>`. While the Wazuh manager on the master node restarts, enrollment and the Wazuh dashboard connection stop. The Wazuh agents of the worker nodes keep reporting.

On an all-in-one deployment, the Wazuh manager is the master node of a single-node cluster. Follow these steps, and skip the steps for worker nodes. The Wazuh indexer listens on ``127.0.0.1`` only, so it needs no change.

Issue certificates for the new address
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

#. On an endpoint that has the certificates tool, such as the first Wazuh indexer node, edit the manager section of the ``/usr/share/wazuh-indexer/tools/config.yml`` file. List every Wazuh manager node of the cluster with the ``name`` and ``node_type`` that each node has. Set the ``ip`` value of the master node to the new address, and every other ``ip`` value to the current address. Remove the indexer and dashboard sections, or replace their placeholder addresses. If you installed with the installation assistant, you can start from the ``config.yml`` file next to ``wazuh-install.sh``. It holds the addresses from the installation, so update any that changed since then. The script issues certificates for every Wazuh manager node in the file. Then run the script with the old and the new address:

   .. code-block:: console

      # rm -rf /usr/share/wazuh-indexer/tools/wazuh-certificates
      # WAZUH_CA_DIR=<CA_DIRECTORY> bash /usr/share/wazuh-indexer/tools/wazuh-certs-tool.sh -wm --agent-san <OLD_IP_ADDRESS> --agent-san <NEW_IP_ADDRESS>

   Replace the placeholders as in :ref:`Changing the IP address of a worker node <wazuh_manager_cluster_changing_the_ip_address_of_a_worker_node>`. Also add ``--agent-san`` for the address of each worker node, because the master node mints enrollment tokens only for addresses in its own certificate. The Wazuh manager API certificate must list the new address, because the Wazuh dashboard checks that the address it connects to is in that certificate.

Update the master node
^^^^^^^^^^^^^^^^^^^^^^

#. On the master node, back up the Wazuh manager configuration, certificates, and Wazuh manager API configuration. The backup holds private keys, so keep it where only root can read it.

   .. code-block:: console

      # (umask 077 && tar -czf /root/wazuh-manager-config-$(date +%Y%m%d-%H%M%S).tar.gz -C / etc/wazuh-manager/ var/wazuh-manager/api/configuration/api.yaml)

   To roll back before you finish :ref:`Remove the old address <wazuh_manager_cluster_remove_the_old_address_2>`, run ``tar -xzf <BACKUP_FILE> -C /`` on the master node, and restart the Wazuh manager. Replace ``<BACKUP_FILE>`` with the path of the backup file. Then set ``<nodes><node>`` on the worker nodes and ``url`` on the Wazuh dashboard back to the old address. Move the Wazuh agents you already moved back to the old address too.

#. Copy ``<NODE_NAME>-remoted.pem``, ``<NODE_NAME>-remoted-key.pem``, ``<NODE_NAME>-apid.pem``, and ``<NODE_NAME>-apid-key.pem`` to the master node. Install them from the directory that holds them:

   .. code-block:: console

      # install -m 0640 -o root -g wazuh-manager <NODE_NAME>-remoted.pem /etc/wazuh-manager/certs/remoted.pem
      # install -m 0640 -o root -g wazuh-manager <NODE_NAME>-remoted-key.pem /etc/wazuh-manager/certs/remoted-key.pem
      # install -m 0640 -o root -g wazuh-manager <NODE_NAME>-apid.pem /etc/wazuh-manager/certs/apid.pem
      # install -m 0640 -o root -g wazuh-manager <NODE_NAME>-apid-key.pem /etc/wazuh-manager/certs/apid-key.pem

   Replace ``<NODE_NAME>`` with the name of the master node in ``config.yml``.

   The script writes these files to the ``/usr/share/wazuh-indexer/tools/wazuh-certificates/`` directory. After you install them, remove that directory, because it holds the private keys of every node.

#. In the ``<cluster>`` section of the ``/etc/wazuh-manager/wazuh-manager.conf`` file, set ``<nodes><node>`` to the new address. If ``<bind_addr>`` is the old address, set it to the new address. If the ``host`` setting in ``/var/wazuh-manager/api/configuration/api.yaml`` lists the old address, replace it with the new address too. Then restart the Wazuh manager:

   .. code-block:: console

      # systemctl restart wazuh-manager

#. Check that the Wazuh manager API certificate lists the new address:

   .. code-block:: console

      # openssl x509 -in /etc/wazuh-manager/certs/apid.pem -noout -ext subjectAltName

Update the worker nodes
^^^^^^^^^^^^^^^^^^^^^^^

If you changed ``<bind_addr>``, the master node no longer listens on the old address. The worker nodes can't reach it, and enrollment through them fails, until you update them. Update them right after the master node restarts.

#. On each worker node, set ``<nodes><node>`` in the ``/etc/wazuh-manager/wazuh-manager.conf`` file to the new address of the master node, and restart the Wazuh manager:

   .. code-block:: console

      # systemctl restart wazuh-manager

#. On the master node, check that every worker node is in the cluster:

   .. code-block:: console

      # /var/wazuh-manager/bin/cluster_control -l

Update the Wazuh dashboard
^^^^^^^^^^^^^^^^^^^^^^^^^^

The Wazuh dashboard connects to the Wazuh manager API on the master node.

#. On the Wazuh dashboard host, set ``url`` in the ``wazuh_core.hosts`` block of the ``/etc/wazuh-dashboard/opensearch_dashboards.yml`` file to ``https://<NEW_IP_ADDRESS>``, and restart the Wazuh dashboard:

   .. code-block:: console

      # systemctl restart wazuh-dashboard

   If the Wazuh dashboard runs on the master node and ``url`` is ``https://localhost`` or ``https://127.0.0.1``, it needs no change.

#. In the Wazuh dashboard, go to **Dashboard management** > **Server API**, and check that the **Status** of the **API connection** is **Online**.

.. _wazuh_manager_cluster_move_the_wazuh_agents_2:

Move the Wazuh agents
^^^^^^^^^^^^^^^^^^^^^

Move the Wazuh agents that report to the master node as in :ref:`Move the Wazuh agents <wazuh_manager_cluster_move_the_wazuh_agents>`. Create the enrollment token on the master node after you install its new certificates, because the master node mints tokens only for addresses in its own certificate. Wazuh agents that report to a worker node need no change.

.. _wazuh_manager_cluster_remove_the_old_address_2:

Remove the old address
^^^^^^^^^^^^^^^^^^^^^^

After you move every Wazuh agent, complete the steps in :ref:`Remove the old address <wazuh_manager_cluster_remove_the_old_address>` for the master node. If Wazuh agents reach the cluster through a load balancer, also replace the old address of the master node in the load balancer backend.
