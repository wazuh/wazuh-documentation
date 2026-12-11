.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Install and configure Wazuh, the open source security platform, in just a few minutes using the Wazuh installation assistant.

Quickstart
==========

This quickstart deploys the Wazuh manager, Wazuh indexer, and Wazuh dashboard on a single server using the installation assistant. The assistant is a script that downloads, installs, and configures all three components in about 10 minutes. For other deployment options, such as a distributed deployment, see the :doc:`Installation guide </installation-guide/index>`.

.. _installation_requirements:

Requirements
------------

This all-in-one deployment supports up to 100 endpoints and retains 90 days of :doc:`findings </user-manual/data-analysis/findings>`. For larger deployments, use a :doc:`distributed deployment </installation-guide/index>`. The storage values include the operating system and all Wazuh data. They are based on endpoint log monitoring with raw event indexing disabled.

Hardware
^^^^^^^^

.. table::

   +------------+---------+---------+-----------------------+
   | **Agents** | **CPU** | **RAM** | **Storage (90 days)** |
   +============+=========+=========+=======================+
   | 1–25       | 4 vCPU  | 8 GB    | 120 GB                |
   +------------+---------+---------+-----------------------+
   | 26–50      | 8 vCPU  | 16 GB   | 160 GB                |
   +------------+---------+---------+-----------------------+
   | 51–100     | 8 vCPU  | 16 GB   | 230 GB                |
   +------------+---------+---------+-----------------------+

Operating system
^^^^^^^^^^^^^^^^

A 64-bit Linux server (x86_64/AMD64 or AARCH64/ARM64) with one of these systems:

.. table::

   +--------------------------+--------------------------+
   | **Operating system**     | **Versions**             |
   +==========================+==========================+
   | Amazon Linux             | 2023                     |
   +--------------------------+--------------------------+
   | Ubuntu                   | 24.04 LTS, 26.04 LTS     |
   +--------------------------+--------------------------+
   | Red Hat Enterprise Linux | 9, 10                    |
   +--------------------------+--------------------------+

Before you start
----------------

-  A server that meets the :ref:`requirements <installation_requirements>`, with internet access and a user with ``sudo`` privileges.
-  Inbound ports open in the server's firewall and cloud security group: ``443/TCP`` for the Wazuh dashboard and ``1517/TCP`` for Wazuh agents. See :ref:`Required ports <default_ports>`.

.. _quickstart_installing_wazuh:

Installing Wazuh
----------------

#. Download and run the :doc:`installation assistant </user-manual/reference/installation-utilities/installation-assistant>`:

   .. code-block:: console

      $ curl -sO |WAZUH_PACKAGES_URL|/|WAZUH_CURRENT_MAJOR|/installation-assistant/wazuh-install-|WAZUH_INSTALLER_VERSION|.sh && sudo bash ./wazuh-install-|WAZUH_INSTALLER_VERSION|.sh -a -id|WAZUH_INSTALL_PRERELEASE_OPTION|

   If :ref:`agents connect to the Wazuh manager through additional addresses <wazuh_manager_agent_connection_address>`, such as an FQDN, load balancer, or public IP address, add ``-as <ADDRESS>`` to the command before you run it.

   When the installation finishes, the assistant displays the Wazuh dashboard address and the admin credentials:

   .. code-block:: none
      :class: output

      INFO: --- Summary ---
      INFO: You can access the web interface https://<WAZUH_ADDRESS>:443
      INFO:     User: admin (Wazuh dashboard login and Wazuh indexer administrator)
      INFO:     Password: <ADMIN_PASSWORD>
      INFO:     To read the password again, run:
      INFO:         sudo grep '^WAZUH_INDEXER_ADMIN_PASSWORD=' /etc/wazuh-indexer/export/credentials.env | cut -d= -f2-

   The password is shown only on an interactive terminal. If you redirect the output, for example to a file, the summary shows only the command that reads it.

#. Open ``https://<WAZUH_ADDRESS>`` in a browser and log in as ``admin`` with the password from the installation summary.

   .. note::

      -  On a cloud instance, use its public IP address or DNS name, not the private address the summary shows.
      -  The browser warns about the certificate, because Wazuh creates its own certificate authority. Accept it, or :doc:`use a certificate from a trusted authority </user-manual/wazuh-dashboard/configuring-third-party-certs/index>`.

To find or change the passwords, see :doc:`Password management </user-manual/user-administration/password-management>`.

Deploying a Wazuh agent
-----------------------

Follow the :doc:`Deploying Wazuh agents </installation-guide/wazuh-agent/index>` guide to protect your endpoints.
