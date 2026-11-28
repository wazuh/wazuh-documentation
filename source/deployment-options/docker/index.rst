.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to deploy Wazuh using official Docker images, including the Wazuh manager, indexer, and dashboard in this section of the documentation.

Deployment on Docker
====================


Deploy Wazuh with the official Wazuh Docker images. Each stack runs all containers on a single Docker host. To spread the Wazuh central components across several hosts, see the :doc:`Kubernetes deployment </deployment-options/deploying-with-kubernetes/index>` or the :doc:`installation guide </installation-guide/index>`.

-  **Single-node stack:** one container for each Wazuh central component. Use it for tests and small environments. It needs at least 8 GB of RAM.
-  **Multi-node stack:** three Wazuh indexer nodes, two Wazuh manager nodes, a Wazuh dashboard, and an Nginx container that receives Wazuh agent connections. Use it when Wazuh agents must keep connecting while one Wazuh manager node is down. It needs at least 16 GB of RAM.
-  **Wazuh agent container:** a Wazuh agent that runs as a container on any Docker host.

Start with :doc:`Wazuh Docker deployment <wazuh-container>`, which covers the requirements, both stacks, and the Wazuh agent container. Use :doc:`Building Docker images locally <build-docker-images-locally>` only if you need custom images.

The stacks and the Wazuh agent container use the following official Wazuh Docker images:

-  `wazuh-manager <https://hub.docker.com/r/wazuh/wazuh-manager>`__
-  `wazuh-indexer <https://hub.docker.com/r/wazuh/wazuh-indexer>`__
-  `wazuh-dashboard <https://hub.docker.com/r/wazuh/wazuh-dashboard>`__
-  `wazuh-agent <https://hub.docker.com/r/wazuh/wazuh-agent>`__

This guide uses the ``|WAZUH_CURRENT_DOCKER|-|WAZUH_CURRENT_DOCKER_REV|`` tag of each image. The ``docker-compose.yml`` files of the Wazuh Docker repository release you clone already set this tag. `Docker Hub <https://hub.docker.com/u/wazuh>`__ lists every tag of each image.

Content
-------

.. toctree::
   :maxdepth: 2

   wazuh-container
   build-docker-images-locally
   container-usage
   uninstalling-wazuh-docker
