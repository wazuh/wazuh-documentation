.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: You can install Wazuh using different deployment options. Learn more about Wazuh installation alternatives in this section of the Wazuh documentation.

Installation alternatives
=========================

A Wazuh deployment has two parts. The Wazuh central components analyze, store, and display your security data. Wazuh agents run on the endpoints you monitor and send data to the Wazuh manager. Install the central components first, then deploy Wazuh agents to your endpoints.

Installing the Wazuh central components
---------------------------------------

Choose a method from the following table. Each method installs the :doc:`Wazuh indexer, Wazuh manager, and Wazuh dashboard </getting-started/components/index>`.

+----------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------+----------------------------------------------------+
| **I want to...**                                                                                                     | **Use**                                                                                                                            | **Typical time**                                   |
+======================================================================================================================+====================================================================================================================================+====================================================+
| Try Wazuh on one Linux host                                                                                          | :doc:`Quickstart </quickstart>`                                                                                                    | About 5 to 10 minutes                              |
+----------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------+----------------------------------------------------+
| Install on one or more hosts with a script                                                                           | :doc:`Assisted installation </installation-guide/wazuh-indexer/installation-assistant>`                                            | About 6 minutes (all-in-one), 15 minutes (3 hosts) |
+----------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------+----------------------------------------------------+
| Control every step                                                                                                   | :doc:`Step-by-step installation </installation-guide/wazuh-indexer/step-by-step>`                                                  | About 20 minutes (all-in-one)                      |
+----------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------+----------------------------------------------------+
| Install without internet access                                                                                      | :doc:`Offline installation </deployment-options/offline-installation/index>`                                                       | About 20 minutes, plus the download                |
+----------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------+----------------------------------------------------+
| Import a prebuilt virtual machine                                                                                    | :doc:`Virtual machine (OVA) </deployment-options/virtual-machine/virtual-machine>`                                                 | About 15 minutes, plus a 3.7 GB download           |
+----------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------+----------------------------------------------------+
| Launch a ready instance on Amazon EC2                                                                                | :doc:`Amazon Machine Images (AMI) </deployment-options/amazon-machine-images/amazon-machine-images>`                               | About 5 minutes after launch                       |
+----------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------+----------------------------------------------------+
| Run in containers                                                                                                    | :doc:`Docker </deployment-options/docker/index>`, :doc:`Kubernetes </deployment-options/deploying-with-kubernetes/index>`          | About 15 minutes (Docker single-node)              |
+----------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------+----------------------------------------------------+
| Automate with Ansible                                                                                                | :doc:`Ansible </deployment-options/deploying-with-ansible/index>`                                                                  | About 10 minutes (all-in-one)                      |
+----------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------+----------------------------------------------------+
| Use my own build options or an operating system outside the :doc:`Packages list </installation-guide/packages-list>` | :doc:`Wazuh manager from sources </deployment-options/wazuh-from-sources/index>` (Wazuh indexer and Wazuh dashboard from packages) | Depends on the build host                          |
+----------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------+----------------------------------------------------+

Installing the Wazuh agent
--------------------------

After you install the Wazuh central components, choose a method from the following table to deploy Wazuh agents. To install from the command line, first create an enrollment token as described in :ref:`Generate the enrollment token <generate_enrollment_token>`.

+----------------------------------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------+
| **I want to...**                                                                                                     | **Use**                                                                                                                                               |
+======================================================================================================================+=======================================================================================================================================================+
| Deploy from the Wazuh dashboard                                                                                      | Go to **Agents management** > **Summary** and click **Deploy new agent**                                                                              |
+----------------------------------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------+
| Install on Linux from the command line                                                                               | :doc:`Linux </installation-guide/wazuh-agent/wazuh-agent-package-linux>`                                                                              |
+----------------------------------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------+
| Install on Windows from the command line                                                                             | :doc:`Windows </installation-guide/wazuh-agent/wazuh-agent-package-windows>`                                                                          |
+----------------------------------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------+
| Install on macOS from the command line                                                                               | :doc:`macOS </installation-guide/wazuh-agent/wazuh-agent-package-macos>`                                                                              |
+----------------------------------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------+
| Run the Wazuh agent in a container                                                                                   | :doc:`Deployment on Docker </deployment-options/docker/index>`, :doc:`Deployment on Kubernetes </deployment-options/deploying-with-kubernetes/index>` |
+----------------------------------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------+
| Automate with Ansible                                                                                                | :doc:`Ansible playbooks </deployment-options/deploying-with-ansible/index>`                                                                           |
+----------------------------------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------+
| Use my own build options or an operating system outside the :doc:`Packages list </installation-guide/packages-list>` | :doc:`Wazuh agent from sources </deployment-options/wazuh-from-sources/wazuh-agent/index>`                                                            |
+----------------------------------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------+

.. toctree::
   :hidden:
   :maxdepth: 1

   virtual-machine/virtual-machine
   amazon-machine-images/amazon-machine-images
   docker/index
   deploying-with-kubernetes/index
   offline-installation/index
   wazuh-from-sources/index
   deploying-with-ansible/index
..
   deploying-with-puppet/index
