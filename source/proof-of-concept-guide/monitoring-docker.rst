.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: The Wazuh module for Docker collects Docker events, such as image pulls and container creation and removal, to identify security incidents across containers. Learn more about this in this PoC.

Monitoring Docker events
========================

Docker runs applications inside software containers. The Wazuh module for Docker collects Docker events, such as image pulls and container creation and removal, to identify security incidents across containers. In this use case, you install Docker on the Ubuntu endpoint and configure Wazuh to monitor its events. See :doc:`Monitoring Docker </user-manual/capabilities/container-security/monitoring-docker>`.

Endpoints
---------

+--------------+-----------------------------------------------------+
| Endpoint     | Role                                                |
+==============+=====================================================+
| Ubuntu 24.04 | Docker host where you create and delete containers. |
+--------------+-----------------------------------------------------+

Configuration
-------------

.. _poc_monitoring_docker_ubuntu_endpoint:

Ubuntu endpoint
^^^^^^^^^^^^^^^

#. Install Python and pip:

   .. code-block:: console

      $ sudo apt update
      $ sudo apt install -y python3 python3-pip

#. `Install Docker <https://docs.docker.com/engine/install/ubuntu/>`__:

   .. code-block:: console

      $ curl -sSL https://get.docker.com | sh

#. Install the `Python Docker library <https://pypi.org/project/docker/>`__ and its dependencies:

   .. warning::

      Before you confirm the removal, check the packages that apt lists. Apt also removes the packages that depend on ``python3-urllib3``, such as ``cloud-init``, ``ubuntu-server``, and ``python3-boto3``.

   .. code-block:: console

      $ sudo apt remove python3-urllib3
      $ sudo pip3 install docker==7.1.0 urllib3==1.26.20 requests==2.32.2 --ignore-installed --break-system-packages

   .. note::

      These commands modify the default externally managed Python environment. See `PEP 668 <https://peps.python.org/pep-0668/>`__ for more information. Ubuntu installs ``urllib3`` as a Debian package, so the first command removes it before ``pip3`` installs the required version.

#. Start and enable the Docker service:

   .. code-block:: console

      $ sudo systemctl start docker.service
      $ sudo systemctl enable docker.service

#. Append the following configuration to ``/var/ossec/etc/ossec.conf`` to enable the ``docker-listener`` module:

   .. code-block:: xml

      <ossec_config>
        <wodle name="docker-listener">
          <interval>5m</interval>
          <attempts>5</attempts>
          <run_on_start>yes</run_on_start>
          <disabled>no</disabled>
        </wodle>
      </ossec_config>

#. Restart the Wazuh agent to apply the changes:

   .. code-block:: console

      $ sudo systemctl restart wazuh-agent

Wazuh dashboard
^^^^^^^^^^^^^^^

#. Go to **Ruleset management** > **Overview** and select the **Standard** space.

#. Search for ``docker`` and click the **docker** integration name to open it.

#. Click **Actions** and select **Enable**.

   .. thumbnail:: /images/poc/docker-integration-enable.png
      :title: Enable the docker integration
      :alt: Wazuh dashboard Ruleset management page of the docker integration with the Enable option in the Actions menu
      :align: center
      :width: 80%

#. Go to **Ruleset management** > **Detectors** and select the **docker** detector. If it isn't active, click **Actions** and select **Start detector**.

   .. thumbnail:: /images/poc/docker-detector-start.png
      :title: Start the docker detector
      :alt: Wazuh dashboard Ruleset management Detectors page of the docker detector
      :align: center
      :width: 80%

Wait about 5 minutes before you test the configuration. The Wazuh manager applies content changes at its next synchronization.

Verify data ingestion
---------------------

#. Check that the Docker module started:

   .. code-block:: console

      $ sudo grep -i docker-listener /var/ossec/logs/ossec.log

   The output includes ``Module docker-listener started.`` and no ``ERROR`` line.

#. Run the following command on the Ubuntu endpoint to test the integration:

   .. code-block:: console

      $ sudo docker pull hello-world

#. In the Wazuh dashboard, go to **Explore** > **Discover** and search for ``wazuh.integration.name: docker`` in the last 15 minutes to check that the docker integration applied. You see an event with ``event.action`` ``container-image-pulled``. If you see none, wait a minute and search again.

   .. thumbnail:: /images/poc/docker-discover-check.png
      :title: Docker event in Discover
      :alt: Wazuh dashboard Discover page showing a container-image-pulled event found with the wazuh.integration.name: docker search
      :align: center
      :width: 80%

Test the configuration
----------------------

Run the following Docker commands on the Ubuntu endpoint to generate events.

#. Pull the NGINX image, run a container, and run commands inside it:

   .. code-block:: console

      $ sudo docker pull nginx
      $ sudo docker run -d -P --name nginx_container nginx
      $ sudo docker exec -it nginx_container cat /etc/passwd
      $ sudo docker exec -it nginx_container /bin/bash
      # exit

#. Pause, unpause, stop, and remove the container:

   .. code-block:: console

      $ sudo docker pause nginx_container
      $ sudo docker unpause nginx_container
      $ sudo docker stop nginx_container
      $ sudo docker rm nginx_container

View the findings
-----------------

You see findings for the commands you run in the container and for its pause, unpause, stop, and removal. For example, you see ``Command executed inside Docker container - nginx_container`` and ``Interactive shell session started inside Docker container - nginx_container``. The image pull and the container creation and start generate no finding.

In the Wazuh dashboard, go to **Cloud security** > **Docker** and select the **Findings** tab. You see findings for the container activity.

.. thumbnail:: /images/poc/docker-findings.png
   :title: Visualize Docker findings
   :alt: Wazuh dashboard Docker Findings tab listing the findings for the container actions on the Ubuntu endpoint
   :align: center
   :width: 80%

.. thumbnail:: /images/poc/docker-finding-details.png
   :title: Docker finding details
   :alt: Document details of a Docker finding with the container name and event code fields highlighted
   :align: center
   :width: 80%

Troubleshooting
---------------

+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| What to check                         | How to check it                                                                                                                                                                                                                                                                                    | If it fails                                                                                                                                                                                                                                                                                            |
+=======================================+====================================================================================================================================================================================================================================================================================================+========================================================================================================================================================================================================================================================================================================+
| The Docker module runs                | On the Ubuntu endpoint, run ``sudo grep -i docker-listener /var/ossec/logs/ossec.log``. The output includes ``Module docker-listener started.`` and no ``ERROR`` line.                                                                                                                             | Check that ``/var/ossec/etc/ossec.conf`` has the ``docker-listener`` block from step 5, that the Python Docker library from step 3 is installed, and that Docker runs after step 4 of :ref:`Ubuntu endpoint <poc_monitoring_docker_ubuntu_endpoint>`. Then run ``sudo systemctl restart wazuh-agent``. |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Docker events reach Wazuh             | On the Ubuntu endpoint, run ``sudo docker pull hello-world``. In the Wazuh dashboard, go to **Explore** > **Discover** and search for ``wazuh.integration.name: docker`` in the last 15 minutes. An event with ``event.action`` ``container-image-pulled`` appears.                                | Wait a minute and search again. Wait about 5 minutes after you enable the ``docker`` integration before you test.                                                                                                                                                                                      |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The ``docker`` integration is enabled | In the Wazuh dashboard, go to **Ruleset management** > **Overview** and select the **Standard** space. Search for ``docker``. The ``docker`` integration shows as enabled.                                                                                                                         | In the **Standard** space, click the **docker** integration name, select **Actions** > **Enable**, wait about 5 minutes, and run the test again. While it's off, Wazuh drops the events without any message.                                                                                           |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The ``docker`` detector is active     | In the Wazuh dashboard, go to **Ruleset management** > **Detectors** and select the **docker** detector. It shows as active.                                                                                                                                                                       | Click **Actions** and select **Start detector**, then run the test again.                                                                                                                                                                                                                              |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The interactive shell opened          | On the Ubuntu endpoint, ``sudo docker exec -it nginx_container /bin/bash`` opens a shell in the container. In the Wazuh dashboard, go to **Cloud security** > **Docker** and select the **Findings** tab. ``Interactive shell session started inside Docker container - nginx_container`` appears. | The ``docker exec -it`` command needs a terminal. Without one, run ``sudo docker exec nginx_container /bin/bash -c id``, which generates only the ``Command executed inside Docker container - nginx_container`` finding.                                                                              |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

Clean up
--------

The test already removes the container. To also remove the NGINX image, run the following command:

.. code-block:: console

   $ sudo docker rmi nginx
