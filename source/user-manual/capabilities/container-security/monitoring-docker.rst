.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to monitor Docker hosts and container events with Wazuh in this section of our documentation.

Monitoring Docker environments
===============================

The Wazuh Docker listener module on the Wazuh agent of each Docker host sends Docker events to the Wazuh manager.

.. _monitoring_docker_configuration:

Configuration
--------------

The Wazuh Docker listener module allows the Wazuh agent to capture Docker events and forward them to the Wazuh manager. The following sections describe how to install the Python Docker module and enable the Wazuh Docker listener module.

Prerequisites
^^^^^^^^^^^^^

#. :doc:`Install the Wazuh agent </installation-guide/wazuh-agent/index>` on the Docker host and enroll it on the Wazuh manager.

#. Install Python and pip:

   .. tabs::

      .. group-tab:: APT

         .. code-block:: console

            $ sudo apt update && sudo apt install -y python3 python3-pip

      .. group-tab:: Yum

         .. code-block:: console

            $ sudo yum install -y python3 python3-pip

      .. group-tab:: DNF

         .. code-block:: console

            $ sudo dnf install -y python3 python3-pip

#. Install `Python Docker library <https://pypi.org/project/docker/>`__ and other dependencies:

   .. warning::

      The ``urllib3`` and ``requests`` versions are pinned to the versions compatible with the Wazuh Docker listener. The Yum and DNF commands remove the ``python3-urllib3`` package and every package that depends on it, then install the pinned version. The APT commands install the packages in a virtual environment instead, so they don't remove any system packages.

   .. tabs::

      .. group-tab:: APT

         .. code-block:: console

            $ sudo apt install -y python3-venv
            $ sudo python3 -m venv /opt/wazuh-docker-venv
            $ sudo /opt/wazuh-docker-venv/bin/pip install docker==7.1.0 urllib3==1.26.20 requests==2.32.2

      .. group-tab:: Yum

         .. code-block:: console

            $ sudo yum remove python3-urllib3
            $ sudo pip3 install docker==7.1.0 urllib3==1.26.20 requests==2.32.2 --ignore-installed

      .. group-tab:: DNF

         .. code-block:: console

            $ sudo dnf remove python3-urllib3
            $ sudo pip3 install docker==7.1.0 urllib3==1.26.20 requests==2.32.2 --ignore-installed

   .. note::

      The APT commands install the dependencies in the ``/opt/wazuh-docker-venv`` virtual environment because Ubuntu 24.04 marks its Python environment as externally managed. See the `PEP 668 <https://peps.python.org/pep-0668/>`__ description for more information. The virtual environment leaves the system Python packages unchanged, so packages that depend on ``python3-urllib3``, such as ``cloud-init``, stay installed.

.. _enable-wazuh-docker-listener:

Enable the Wazuh Docker listener module
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Perform the following steps on the Docker host to configure the Wazuh agent to forward Docker events to the Wazuh manager.

#. If you installed the dependencies with APT, configure the Docker listener script to use the Python interpreter of the virtual environment:

   .. code-block:: console

      $ sudo sed -i '1s|.*|#!/opt/wazuh-docker-venv/bin/python3|' /var/ossec/wodles/docker/DockerListener

   .. warning::

      Upgrading the Wazuh agent might overwrite the ``/var/ossec/wodles/docker/DockerListener`` script and reset its first line to the default Python interpreter. After each upgrade, check the first line of the script with ``head -n 1 /var/ossec/wodles/docker/DockerListener``. If it isn't ``#!/opt/wazuh-docker-venv/bin/python3``, run the ``sed`` command above again and restart the Wazuh agent.

#. Add the following configuration within an ``<ossec_config>`` block in the Wazuh agent ``/var/ossec/etc/ossec.conf`` configuration file to enable the Wazuh Docker listener module:

   .. code-block:: xml

      <wodle name="docker-listener">
        <interval>1m</interval>
        <attempts>5</attempts>
        <run_on_start>yes</run_on_start>
        <disabled>no</disabled>
      </wodle>

   **Where:**

   -  ``<interval>`` sets how long to wait before restarting the Docker listener after it exits due to an unexpected error or other issues. In this example, it is ``1m`` (1 minute).
   -  ``<attempts>`` sets how many times the Wazuh agent tries to run the Docker listener if it fails. In this example, it is ``5``.
   -  ``<run_on_start>`` runs the Docker listener immediately when the Wazuh agent starts. The value ``yes`` enables this behavior.
   -  ``<disabled>`` enables or disables the Docker listener. The value ``no`` enables it.

   Refer to :doc:`Wazuh Docker listener module configuration options </user-manual/reference/ossec-conf/wodle-docker>` for more information about the available options.

#. Restart the Wazuh agent to apply the changes:

   .. code-block:: console

      $ sudo systemctl restart wazuh-agent

#. Verify that the Docker listener module started:

   .. code-block:: console

      $ sudo grep docker /var/ossec/logs/ossec.log

   A successful start logs a line similar to:

   .. code-block:: none
      :class: output

      2026/07/10 13:38:10 wazuh-modulesd:docker-listener: INFO: Module docker-listener started.
      2026/07/10 13:38:10 wazuh-modulesd:docker-listener: INFO: Starting to listening Docker events.
      2026/07/10 13:38:19 wazuh-modulesd:docker-listener: INFO: Wodle started.
      2026/07/10 13:38:20 wazuh-modulesd:docker-listener: INFO: Docker service was started.

Enable the Wazuh Docker integration
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Perform the following steps on the Wazuh dashboard to enable the Wazuh Docker integration. The integration is disabled by default. Enable it before you expect Docker findings.

#. Navigate to **Ruleset management** > **Overview** and select the **Standard** space.
#. Enter ``docker`` into the search box and click **docker**.
#. Click **Actions** and select **Enable**.

   .. thumbnail:: /images/manual/container-security/enable-docker-integration.png
      :title: Enable the Wazuh Docker integration
      :alt: Enable the Wazuh Docker integration
      :align: center
      :width: 80%

Docker dashboard
----------------

The Docker dashboard shows the Docker events and findings of your monitored Docker hosts. To view the Docker dashboard, navigate to **Cloud security** > **Docker**.

.. thumbnail:: /images/manual/container-security/docker-dashboard.png
   :title: Docker dashboard
   :alt: Docker dashboard
   :align: center
   :width: 80%
