.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how Wazuh helps you by monitoring your Docker infrastructure in this section of our documentation.

Container security
==================

Wazuh monitors your Docker hosts and reports container and image activity, such as a command run inside a container or a file system export. It can also read container logs to detect attacks on the applications inside.

You can see the events and findings under **Cloud security** > **Docker** on the Wazuh dashboard. To start, enable the Wazuh Docker listener module on each Docker host and the Docker integration on the Wazuh dashboard. Both are disabled by default.

.. toctree::
   :maxdepth: 3

   monitoring-docker
   use-cases
