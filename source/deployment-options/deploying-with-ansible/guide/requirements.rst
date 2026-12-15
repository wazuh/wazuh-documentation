.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn about the requirements for deploying Wazuh with Ansible, including control node and target node requirements.

Requirements
============

Before deploying Wazuh with Ansible, ensure your environment meets the following requirements.

Control node requirements
-------------------------

The control node is the endpoint where you install Ansible and run the playbooks. The control node must meet the following requirements before you proceed with the deployment:

-  **Ansible is installed and configured**: Install ``ansible-core`` version 2.16 or later, as the `Ansible installation guide <https://docs.ansible.com/projects/ansible/latest/installation_guide/intro_installation.html>`__ describes. This document was tested on ``ansible-core`` 2.16. Verify the installed version with the command, ``ansible --version``.
-  **Python is installed**: Install Python 3.10 or later. Verify the version with the command, ``python3 --version``.
-  **Inventory file**: You create the ``/etc/ansible/roles/wazuh-ansible/inventory.ini`` file in the Configure the inventory step of each deployment. The ``ansible.cfg`` file of the repository makes Ansible read this file when you run ``ansible`` and ``ansible-playbook`` from ``/etc/ansible/roles/wazuh-ansible``, so run those commands from that directory. After you create it, verify connectivity with ``ansible <HOST_OR_GROUP> -m ping`` for Linux and macOS endpoints, and with ``ansible <HOST_OR_GROUP> -m win_ping`` for Windows endpoints. Replace ``<HOST_OR_GROUP>`` with a host or group from your inventory.
-  **Git is installed**: Required to clone the ``wazuh-ansible`` repository.
-  **OpenSSL is installed**: The playbooks run ``openssl`` on the control node to read the certificates and to generate the cluster key. In a distributed deployment, they also create the root CA of the deployment and issue its certificates with it.
-  **Root privileges**: The commands of this guide use the ``/etc/ansible`` directory, so run them as root (or with sudo). The playbooks themselves run as any user on the Ansible control node. On the targets, they use the sudo privileges of the SSH user.
-  **SSH key access**: The control node logs in to every Linux and macOS target with an SSH key, as a user with ``sudo`` privileges. On the control node, as the user that runs ``ansible-playbook``, create a key with ``ssh-keygen -t ed25519 -f <PATH_TO_PRIVATE_KEY_FILE>``. Then copy it to each target with ``ssh-copy-id -i <PATH_TO_PRIVATE_KEY_FILE>.pub <USERNAME>@<TARGET_IP>``. ssh-copy-id needs a password login or a key that the target already accepts. If the target accepts only another key pair, such as a cloud instance key pair, log in with that key pair. Then add the content of ``<PATH_TO_PRIVATE_KEY_FILE>.pub`` as a new line to ``~/.ssh/authorized_keys`` of ``<USERNAME>`` on the target. Use the same path as ``<PATH_TO_PRIVATE_KEY_FILE>`` in the inventory.

Target node requirements
------------------------

Target nodes are the endpoints where you install the Wazuh components. Your endpoints must meet the following requirements before you deploy Wazuh:

-  **Python is installed on Linux endpoints**: Install Python 3.9 or later on all Linux endpoints. The default ``python3`` of RHEL 9 works. Ansible requires Python on managed Linux endpoints.
-  **Private network DNS**: If you use hostnames instead of IP addresses for endpoints, configure a DNS server. Ensure it resolves the FQDN of your endpoints. Otherwise, use the hosts file.
-  **SSH Access to Linux endpoints**: By default, Ansible connects to Linux endpoints on TCP port 22. Ensure that this port is open on all managed hosts and any intermediate firewalls.
-  **Windows Remote Management (WinRM) access to Windows endpoints**: A WinRM listener over HTTPS is configured and running on port 5986 of the Windows endpoints. An HTTPS listener requires a server authentication certificate. Ansible connects over WinRM only to hosts whose inventory entry sets ``ansible_connection=winrm``, and it needs the ``pywinrm`` Python package on the control node.
-  **Package signature checks**: Before a target node installs a Wazuh package, the playbook checks the signature of the package on that node. Debian-based Linux endpoints need ``gpgv``, which is installed by default. Linux endpoints need access to packages.wazuh.com to download the Wazuh GPG key, or a copy of the key that you set in ``wazuh_gpg_key_url``. Windows endpoints need the Microsoft Identity Verification Root Certificate Authority 2020 certificate in the Trusted Root Certification Authorities store. Windows adds it with the automatic root certificates update. If that update is turned off, or the endpoint has no internet access, import the certificate manually as `KB5022661 <https://support.microsoft.com/topic/kb5022661-windows-support-for-the-azure-code-signing-program-4b505a31-fa1e-4ea6-85dd-6630229e8ef4>`__ describes.
-  **Required open ports**: Refer to the :ref:`default_ports` section for details about the network ports used by the Wazuh components for communication.
-  **Hardware requirements**: Ensure that each endpoint meets the hardware requirements for the Wazuh component being installed. Refer to the documentation for :doc:`Wazuh indexer </installation-guide/wazuh-indexer/index>`, :doc:`Wazuh manager </installation-guide/wazuh-manager/index>`, :doc:`Wazuh dashboard </installation-guide/wazuh-dashboard/index>`, or :doc:`Wazuh agent </installation-guide/wazuh-agent/index>` for detailed hardware specifications.
