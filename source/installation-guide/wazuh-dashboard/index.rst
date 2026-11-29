.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: The Wazuh dashboard is a web interface for visualizing and analyzing security events, vulnerabilities, and compliance data.

Wazuh dashboard
===============

The Wazuh dashboard is the web interface where you search, analyze, and visualize your security data and manage your Wazuh agents.

Check the requirements below and choose an installation method to start installing the Wazuh dashboard.

-  :doc:`Assisted installation <installation-assistant>`: The Wazuh installation assistant installs and configures this component for you. It uses the certificates and passwords you create for every node at the start. Use it unless you need to place every file and setting yourself.
-  :doc:`Step-by-step installation <step-by-step>`: You add the Wazuh repository, install the package, and configure each setting yourself.

.. raw:: html

  <div class="link-boxes-group layout-3" data-step="3">
    <div class="steps-line">
      <div class="steps-number past-step">1</div>
      <div class="steps-number past-step">2</div>
      <div class="steps-number current-step">3</div>
    </div>
    <div class="link-boxes-item past-step">
      <a class="link-boxes-link" href="../wazuh-indexer/index.html">
        <p class="link-boxes-label">Install the Wazuh indexer</p>

.. image:: ../../images/installation/Indexer-Circle.png
     :alt: Wazuh indexer logo
     :align: center
     :height: 61px

.. raw:: html

      </a>
    </div>
  
    <div class="link-boxes-item past-step">
      <a class="link-boxes-link" href="../wazuh-manager/index.html">
        <p class="link-boxes-label">Install the Wazuh manager</p>

.. image:: ../../images/installation/Server-Circle.png
     :alt: Wazuh manager logo
     :align: center
     :height: 61px

.. raw:: html

      </a>
    </div>
  
    <div class="link-boxes-item current-step">
      <div class="link-boxes-link" href="#">
        <p class="link-boxes-label">Install the Wazuh dashboard</p>

.. image:: ../../images/installation/Dashboard-Circle.png
     :alt: Wazuh dashboard logo
     :align: center
     :height: 61px
     
.. raw:: html

      </div>
    </div>
  </div>


Requirements
------------

Check the recommended operating systems and hardware requirements for the Wazuh dashboard installation. Make sure that your system environment meets all requirements and that you have root user privileges.

The Wazuh dashboard supports only systemd.

A Wazuh dashboard on its own host needs two passwords and two CA certificates before you install its package. Both installation methods describe how to place them.

Recommended operating systems
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The Wazuh dashboard requires a 64-bit Intel, AMD, or ARM Linux processor (x86_64/AMD64 or AARCH64/ARM64 architecture). Wazuh recommends the following operating system versions:

.. include:: /_templates/installations/wazuh/recommended-operating-systems.rst

Hardware requirements
^^^^^^^^^^^^^^^^^^^^^

The Wazuh dashboard can be installed on a dedicated node or along with the Wazuh indexer.

-  Hardware requirements for each node:

   +-------------------------+-------------------------+-------------------------------+
   |                         |  Minimum                |   Recommended                 |
   +-------------------------+----------+--------------+--------------+----------------+
   | Component               |  RAM (GB)|  CPU (cores) |  RAM (GB)    |   CPU (cores)  |
   +=========================+==========+==============+==============+================+
   | Wazuh dashboard         |     4    |     2        |     8        |       4        |
   +-------------------------+----------+--------------+--------------+----------------+

   An all-in-one host runs the Wazuh indexer, Wazuh manager, and Wazuh dashboard together. For up to 25 agents, it needs 4 CPU cores and 8 GB of RAM, as in the :doc:`Quickstart </quickstart>`. Two or more Wazuh central components on one host need at least 8 GB of RAM and 4 CPU cores.

.. _wazuh_dashboard_required_ports:

Required ports
^^^^^^^^^^^^^^

The Wazuh dashboard uses the following ports.

+---------------------+--------------------------------------------------------+------------------------+
| Port                | From                                                   | Purpose                |
+=====================+========================================================+========================+
| 443/TCP             | Users' web browsers                                    | Wazuh web interface    |
+---------------------+--------------------------------------------------------+------------------------+
| 9200/TCP, outbound  | This Wazuh dashboard, to the Wazuh indexer nodes       | Wazuh indexer REST API |
+---------------------+--------------------------------------------------------+------------------------+
| 55000/TCP, outbound | This Wazuh dashboard, to the Wazuh manager master node | Wazuh manager API      |
+---------------------+--------------------------------------------------------+------------------------+

.. toctree::
   :hidden:
   :maxdepth: 1

   Assisted installation <installation-assistant>
   Step-by-step installation <step-by-step>
