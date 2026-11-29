.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn about the Ansible roles available to deploy Wazuh components, including the package-urls, Wazuh credentials, Wazuh indexer, manager, dashboard, and agent roles.

Roles
=====

You can use the preconfigured roles to deploy the Wazuh central components and the Wazuh agents. Clone the Wazuh `GitHub repository <https://github.com/wazuh/wazuh-ansible>`__ to your Ansible roles folder:

.. code-block:: console

   # cd /etc/ansible/roles
   # git clone --branch v|WAZUH_CURRENT_ANSIBLE|-|WAZUH_CURRENT_ANSIBLE_REV| https://github.com/wazuh/wazuh-ansible.git

The following sections describe what each role installs and configures. For more details about Ansible roles, see the `Ansible community documentation <https://docs.ansible.com/projects/ansible/latest/playbook_guide/playbooks_reuse_roles.html>`__.

.. contents::
   :local:
   :depth: 1
   :backlinks: none

Package-urls
------------

This role downloads the list of Wazuh package URLs for the version you deploy. It runs once, on the Ansible control node. The other roles download each Wazuh package from these URLs. Before they install it, they check its signature on the target node with the tasks of this role.

Wazuh credentials
-----------------

This role provides the passwords and the certificate names to the Wazuh indexer, Wazuh manager, and Wazuh dashboard packages. In a Wazuh cluster deployment, it also provides the root CA and the certificates of the deployment. The packages set up their credentials and certificates from them when they are installed. The ``wazuh-indexer``, ``wazuh-manager``, and ``wazuh-dashboard`` roles include it, so the playbooks do not list it.

Wazuh indexer
-------------

This role installs the Wazuh indexer on RHEL-based and Debian-based Linux hosts and configures ``opensearch.yml`` and ``jvm.options``. Before the install, it provides the node's passwords and, in a Wazuh cluster deployment, its certificates. It then initializes the cluster security and checks the Wazuh indexer API. The ``single_node`` variable selects a single-node or multi-node deployment.

Wazuh manager
-------------

This role installs the Wazuh manager on RHEL-based and Debian-based Linux hosts and configures ``wazuh-manager.conf``. Before the install, it provides the node's passwords and, in a Wazuh cluster deployment, its certificates. It configures each cluster node as a master or worker node.

Wazuh dashboard
---------------

This role installs the Wazuh dashboard on RHEL-based and Debian-based Linux hosts. Before the install, it provides the node's passwords and, in a Wazuh cluster deployment, its certificate. After the install, it sets the Wazuh indexer nodes and the Wazuh manager address in ``opensearch_dashboards.yml``.

Wazuh agent
-----------

This role installs the Wazuh agent on Linux, Windows, and macOS target nodes, and enrolls it in the Wazuh manager with an enrollment token.
