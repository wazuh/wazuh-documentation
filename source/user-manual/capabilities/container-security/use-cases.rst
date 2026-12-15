.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Find use cases on monitoring Docker runtime activities, container logs, and suspicious activity with Wazuh in this section of our documentation.

Use cases
=========

Wazuh generates findings for container and image activity on a monitored Docker host. The following use cases show Docker runtime activity, container application logs, and suspicious actions in containers.

.. _monitoring_docker_runtime_activities:

Monitoring Docker runtime activities
------------------------------------

This use case assumes Docker is installed on an Ubuntu 24.04 endpoint and that a Wazuh agent is installed and enrolled on it. Complete the steps in :ref:`Configuration <monitoring_docker_configuration>` to install the dependencies and enable the Wazuh Docker listener module and integration.

Simulate events
^^^^^^^^^^^^^^^

Perform the following steps to simulate Docker runtime events:

#. Pull the ``httpd`` image from Docker Hub:

   .. code-block:: console

      $ sudo docker pull httpd

#. Run a test container from the ``httpd`` image:

   .. code-block:: console

      $ sudo docker run -d --name test-container httpd

#. Pause ``test-container``:

   .. code-block:: console

      $ sudo docker pause test-container

#. Resume ``test-container``:

   .. code-block:: console

      $ sudo docker unpause test-container

#. Stop ``test-container``:

   .. code-block:: console

      $ sudo docker stop test-container

#. Remove ``test-container``:

   .. code-block:: console

      $ sudo docker rm test-container

#. Remove the ``httpd`` image:

   .. code-block:: console

      $ sudo docker rmi httpd

View the findings on the Wazuh dashboard
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

On the Wazuh dashboard, go to **Cloud security** > **Docker** and click the **Findings** tab. The findings appear a few minutes after you perform the actions above.

.. thumbnail:: /images/manual/container-security/docker-runtime-findings.png
   :title: Docker runtime findings
   :alt: Docker runtime findings
   :align: center
   :width: 80%

Each action generates the following finding:

-  Pausing ``test-container``: Docker container paused, low.
-  Resuming ``test-container``: Docker container unpaused, informational.
-  Stopping ``test-container``: Docker container stopped or killed, medium.
-  Removing ``test-container``: Docker container permanently destroyed, low.
-  Removing the ``httpd`` image: Docker image deleted or untagged, low, once for the tag and once for the image.

Running ``test-container`` generates events for the creation and start of the container, but no finding. You can view these events on the **Dashboard** tab of the Docker dashboard.

The findings for the container actions above name the container in the ``container.name`` field and the Docker action in the ``event.code`` field.

.. _container_security_use_cases_monitoring_container_runtime_logs:

Monitoring container runtime logs
---------------------------------

Docker saves the output of each container to ``/var/lib/docker/containers/<CONTAINER_ID>/<CONTAINER_ID>-json.log`` on Linux endpoints. In this use case, you forward the logs of a web container to the Wazuh manager and detect an SQL injection attempt against it. Wazuh decodes the container logs with its built-in Docker container logs decoder.

Configure the Wazuh agent
^^^^^^^^^^^^^^^^^^^^^^^^^

Perform the following steps on the Docker host.

#. Add the following configuration within the ``<ossec_config>`` block of the ``/var/ossec/etc/ossec.conf`` file to forward the container logs to the Wazuh manager:

   .. code-block:: xml

      <localfile>
        <log_format>syslog</log_format>
        <location>/var/lib/docker/containers/*/*-json.log</location>
      </localfile>

   The ``*`` wildcards in ``<location>`` match the log file of every container, because each path contains the ID of its container.

#. Restart the Wazuh agent to apply the changes:

   .. code-block:: console

      $ sudo systemctl restart wazuh-agent

Simulate the attack
^^^^^^^^^^^^^^^^^^^

#. Run a web container named ``test-container`` from the ``nginx`` image on the Docker host:

   .. code-block:: console

      $ sudo docker run --name test-container -p 80:80 -d nginx

#. Wait 2 minutes. The Wazuh agent checks for new files that match the wildcard every 64 seconds by default. It forwards only the lines written after it starts reading the log file of the new container.

#. Run the following command from the Wazuh manager or any host that reaches port 80 of the Docker host. It simulates an SQL injection attack. The finding title ends with the IP address of that host. Replace ``<DOCKER_HOST_IP>`` with the IP address of the Docker host:

   .. code-block:: console

      $ curl -XGET "http://<DOCKER_HOST_IP>/?id=select+*+from+users"

   The request targets the root path, which the web server serves, because the SQL injection detection rule ignores requests that return HTTP 404.

View the findings on the Wazuh dashboard
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

On the Wazuh dashboard, go to **Threat intelligence** > **Threat Hunting** and click the **Findings** tab. Wazuh generates the high-level SQL injection strings in URI finding a few minutes after the attack. The ``apache-http`` integration decodes the container log, so this finding is in Threat Hunting. The Docker dashboard shows docker integration data only.

.. thumbnail:: /images/manual/container-security/docker-sql-injection-finding.png
   :title: SQL injection finding
   :alt: SQL injection finding
   :align: center
   :width: 80%

The ``wazuh.protocol.location`` field shows the log file of the container where the event was generated.

Remove ``test-container`` to free port 80 of the Docker host:

.. code-block:: console

   $ sudo docker rm -f test-container

.. _container_security_use_cases_detecting_suspicious_activity_in_docker_containers:

Detecting suspicious activity in Docker containers
--------------------------------------------------

A user on the Docker host can run commands in a container or copy files out of it. They can also export its file system or start a container on the host network. Wazuh generates a finding for each of these actions through the Docker integration, once you complete the steps in :ref:`Configuration <monitoring_docker_configuration>`. In this use case, you perform these actions on the Docker host and view the findings.

Simulate the activity
^^^^^^^^^^^^^^^^^^^^^

Perform the following steps on the Docker host.

#. Run a web container named ``web-container`` from the ``nginx`` image:

   .. code-block:: console

      $ sudo docker run -d --name web-container nginx

#. Run a command inside ``web-container``:

   .. code-block:: console

      $ sudo docker exec web-container cat /etc/passwd

#. Copy a file from ``web-container`` to the Docker host:

   .. code-block:: console

      $ sudo docker cp web-container:/etc/passwd /tmp/web-container-passwd

#. Export the file system of ``web-container`` to an archive:

   .. code-block:: console

      $ sudo docker export web-container -o /tmp/web-container.tar

#. Create an image from ``web-container``:

   .. code-block:: console

      $ sudo docker commit web-container web-container-modified

#. Run a container that shares the network of the Docker host:

   .. code-block:: console

      $ sudo docker run -d --name host-net-container --network host nginx

View the findings on the Wazuh dashboard
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

On the Wazuh dashboard, navigate to **Cloud security** > **Docker** and click the **Findings** tab. Each action generates the following findings:

-  Running a command inside ``web-container``: Command executed inside Docker container, medium.
-  Copying a file to the Docker host: File copied between Docker container and host, medium.
-  Exporting the file system: Docker container filesystem exported, high.
-  Creating an image: Docker image committed from running container, medium. Docker pauses the container during the commit, so the Docker container paused and Docker container unpaused findings also appear.
-  Running a container on the host network: Docker container connected to host network, high.

.. thumbnail:: /images/manual/container-security/docker-suspicious-activity-findings.png
   :title: Docker suspicious activity findings
   :alt: Docker suspicious activity findings
   :align: center
   :width: 80%

Clean up
^^^^^^^^

Run the following commands on the Docker host to remove the containers, the image, and the files this use case creates:

.. code-block:: console

   $ sudo docker rm -f web-container host-net-container
   $ sudo docker rmi web-container-modified nginx
   $ sudo rm /tmp/web-container-passwd /tmp/web-container.tar
