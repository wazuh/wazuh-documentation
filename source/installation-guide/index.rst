.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Visit the Wazuh installation guide and learn more about the deployment process, available installation alternatives, and requirements.

.. _installation_guide:


Installation guide
==================

This guide installs Wazuh |WAZUH_CURRENT_MINOR| on your own Linux hosts. You install three central components, the :doc:`Wazuh indexer <wazuh-indexer/index>`, :doc:`Wazuh manager <wazuh-manager/index>`, and :doc:`Wazuh dashboard <wazuh-dashboard/index>`, and then a :doc:`Wazuh agent <wazuh-agent/index>` on each endpoint you monitor.

To use Wazuh without installing anything, try `Wazuh Cloud <https://wazuh.com/cloud/>`__, our SaaS solution: see the `Wazuh Cloud service <https://documentation.wazuh.com/current/cloud-service/index.html>`__ documentation or start a `free trial <https://console.cloud.wazuh.com/sign-up?landing=trial>`__.


Installing the Wazuh central components
---------------------------------------

You can install the Wazuh indexer, Wazuh manager, and Wazuh dashboard on one host, or distribute them across several hosts. One host is usually enough for up to 100 endpoints. Use several hosts for more capacity or high availability.

Before you start, choose the name and IP address of every Wazuh indexer, Wazuh manager, and Wazuh dashboard node.

.. note::

   Keep the clocks of all Wazuh hosts synchronized, for example, with NTP or ``chrony``. Unsynchronized clocks cause certificate validation errors and wrong event times in the Wazuh dashboard.

+--------------------------------------------+---------------------------------------------------------------------------------------------------------------------------+----------------------------------------------------+
| **I want to...**                           | **Use**                                                                                                                   | **Typical time**                                   |
+============================================+===========================================================================================================================+====================================================+
| Try Wazuh on one Linux host                | :doc:`Quickstart </quickstart>`                                                                                           | About 5 to 10 minutes                              |
+--------------------------------------------+---------------------------------------------------------------------------------------------------------------------------+----------------------------------------------------+
| Install on one or more hosts with a script | :doc:`Assisted installation <wazuh-indexer/installation-assistant>`                                                       | About 6 minutes (all-in-one), 15 minutes (3 hosts) |
+--------------------------------------------+---------------------------------------------------------------------------------------------------------------------------+----------------------------------------------------+
| Control every step                         | :doc:`Step-by-step installation <wazuh-indexer/step-by-step>`                                                             | About 20 minutes (all-in-one)                      |
+--------------------------------------------+---------------------------------------------------------------------------------------------------------------------------+----------------------------------------------------+
| Install without internet access            | :doc:`Offline installation </deployment-options/offline-installation/index>`                                              | About 20 minutes, plus the download                |
+--------------------------------------------+---------------------------------------------------------------------------------------------------------------------------+----------------------------------------------------+
| Import a ready virtual machine             | :doc:`Virtual machine (OVA) </deployment-options/virtual-machine/virtual-machine>`                                        | About 15 minutes, plus a 3.7 GB download           |
+--------------------------------------------+---------------------------------------------------------------------------------------------------------------------------+----------------------------------------------------+
| Launch a ready instance on Amazon EC2      | :doc:`Amazon Machine Images (AMI) </deployment-options/amazon-machine-images/amazon-machine-images>`                      | About 5 minutes after launch                       |
+--------------------------------------------+---------------------------------------------------------------------------------------------------------------------------+----------------------------------------------------+
| Run in containers                          | :doc:`Docker </deployment-options/docker/index>`, :doc:`Kubernetes </deployment-options/deploying-with-kubernetes/index>` | About 15 minutes (Docker single-node)              |
+--------------------------------------------+---------------------------------------------------------------------------------------------------------------------------+----------------------------------------------------+
| Automate with Ansible                      | :doc:`Ansible </deployment-options/deploying-with-ansible/index>`                                                         | About 10 minutes (all-in-one)                      |
+--------------------------------------------+---------------------------------------------------------------------------------------------------------------------------+----------------------------------------------------+

The assisted and step-by-step methods install one component at a time, and both start on the Wazuh indexer page. Use the same method for the three components.

Follow this installation workflow:

.. raw:: html

  <div class="link-boxes-group layout-3" data-step="0">
    <div class="steps-line">
      <div class="steps-number future-step">1</div>
      <div class="steps-number future-step">2</div>
      <div class="steps-number future-step">3</div>
    </div>
    <div class="link-boxes-item future-step">
      <a class="link-boxes-link" href="wazuh-indexer/index.html">
        <p class="link-boxes-label">Install the Wazuh indexer</p>

.. image:: ../images/installation/Indexer-noBG.png
     :alt: Wazuh indexer logo
     :align: center
     :height: 61px

.. raw:: html

      </a>
    </div>

    <div class="link-boxes-item future-step">
      <a class="link-boxes-link" href="wazuh-manager/index.html">
        <p class="link-boxes-label">Install the Wazuh manager</p>

.. image:: ../images/installation/Server-noBG.png
     :alt: Wazuh manager logo
     :align: center
     :height: 61px

.. raw:: html

      </a>
    </div>

    <div class="link-boxes-item future-step">
      <a class="link-boxes-link" href="wazuh-dashboard/index.html">
        <p class="link-boxes-label">Install the Wazuh dashboard</p>

.. image:: ../images/installation/Dashboard-noBG.png
     :alt: Wazuh dashboard logo
     :align: center
     :height: 61px

.. raw:: html

      </a>
    </div>
  </div>

.. _installing_the_wazuh_agent:

Installing the Wazuh agent
--------------------------

You can install a Wazuh agent in two ways:

-  From the Wazuh dashboard: Use **Deploy new agent**, as described in :ref:`Installing from the Wazuh dashboard <agent_installing_from_dashboard>`. The wizard generates the enrollment token for you. Use this method for a few endpoints.
-  From the command line: First, create an enrollment token on the Wazuh manager, as described in :ref:`Installing from the command line <agent-installation-requirements>`. Then select your endpoint operating system below and follow the installation steps. Use this method to script the installation or to deploy to many endpoints.

.. raw:: html

  <div class="link-boxes-group layout-6">
    <div class="link-boxes-item">
      <a class="link-boxes-link" href="./wazuh-agent/wazuh-agent-package-linux.html">
        <p class="link-boxes-label">Linux</p>

.. image:: /images/installation/linux.png
      :alt: Linux penguin mascot logo
      :align: center

.. raw:: html

      </a>
    </div>
    <div class="link-boxes-item">
      <a class="link-boxes-link" href="./wazuh-agent/wazuh-agent-package-windows.html">
        <p class="link-boxes-label">Windows</p>

.. image:: /images/installation/windows-logo.png
      :alt: Windows logo
      :align: center

.. raw:: html

      </a>
    </div>
    <div class="link-boxes-item">
      <a class="link-boxes-link" href="./wazuh-agent/wazuh-agent-package-macos.html">
        <p class="link-boxes-label">macOS</p>

.. image:: /images/installation/macOS-logo.png
      :alt: macOS Apple logo
      :align: center

.. raw:: html

      </a>
    </div>
  </div>

Packages list
-------------

:doc:`Packages list <packages-list>` gives the download link and checksum of every Wazuh |WAZUH_CURRENT| package, for offline or manual installation.

Uninstalling Wazuh
------------------

:doc:`Uninstalling Wazuh <uninstalling-wazuh/index>` shows how to remove the Wazuh central components or the Wazuh agent.

Installation alternatives
-------------------------

To build the Wazuh manager or the Wazuh agent from source code, see :doc:`Installation alternatives </deployment-options/index>`.

.. toctree::
   :maxdepth: 1

   wazuh-indexer/index
   wazuh-manager/index
   wazuh-dashboard/index
   wazuh-agent/index
   packages-list
   uninstalling-wazuh/index