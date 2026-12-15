.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: You can modify and build Docker images for the Wazuh central components and the Wazuh agent. Learn more in this section of the documentation.

Building Docker images locally
==============================

You can modify and build Docker images for the Wazuh central components (manager, indexer, and dashboard) and the Wazuh agent. Build the images yourself only when you need to change them, for example, to add packages or configuration files. To deploy the published Wazuh images instead, skip this section and follow the :doc:`Wazuh Docker deployment <wazuh-container>`.

When you change an image, keep its credential steps. Each Dockerfile removes the passwords, CA, and certificates that installing the package creates on the build host. Without that step, every container started from your image shares the build host's CA key and certificates.

Each image has its own directory, which holds its ``Dockerfile`` and a ``config`` directory:

-  ``wazuh-docker/build-docker-images/wazuh-manager/``
-  ``wazuh-docker/build-docker-images/wazuh-indexer/``
-  ``wazuh-docker/build-docker-images/wazuh-dashboard/``
-  ``wazuh-docker/build-docker-images/wazuh-agent/``

Requirements
------------

-  Docker Engine with the Docker Buildx plugin. The build script runs ``docker buildx bake``. Run ``docker buildx version`` to check that the plugin is installed. If it prints ``docker: unknown command: docker buildx``, install the ``docker-buildx-plugin`` package from the Docker repository, for example, with ``apt-get install docker-buildx-plugin``. For other systems, see `Installing <https://github.com/docker/buildx#installing>`__ in the Docker Buildx README.
-  Git, curl, and jq. Without jq, the script prints ``jq: command not found`` and then stops with ``curl: (22) The requested URL returned error: 403``.
-  Internet access to GitHub, Docker Hub, the Amazon Linux 2023 package repositories, the Wazuh package repository, and `packages.wazuh.com <https://packages.wazuh.com/key/GPG-KEY-WAZUH>`__ for the Wazuh signing key.
-  Free disk space: at least 20 GB. The build uses about 13 GB, and that space stays in use after the build: about 5 GB for the four images, and the rest for the build cache.

Building the images
-------------------

Run the commands below as root, or as a user in the ``docker`` group.

#. Clone the `Wazuh Docker <https://github.com/wazuh/wazuh-docker>`__ repository to your system:

   .. code-block:: console

      # git clone https://github.com/wazuh/wazuh-docker.git -b v|WAZUH_CURRENT_DOCKER_TAG|

#. Navigate to the ``wazuh-docker/build-docker-images`` directory:

   .. code-block:: console

      # cd wazuh-docker/build-docker-images

#. .. only:: prerelease

      Run the build script. Choose one of the following commands:

      -  To tag the images ``|WAZUH_CURRENT_DOCKER|-|WAZUH_CURRENT_DOCKER_REV|``, as the ``docker-compose.yml`` files of Wazuh |WAZUH_CURRENT_DOCKER|-|WAZUH_CURRENT_DOCKER_REV| expect, add the release stage with the ``-d`` option:

         .. code-block:: console

            # ./build-images.sh -d |WAZUH_CURRENT_DOCKER_REV|

      -  To tag the images ``|WAZUH_CURRENT_DOCKER|``:

         .. code-block:: console

            # ./build-images.sh

      Each command builds the ``wazuh/wazuh-manager``, ``wazuh/wazuh-indexer``, ``wazuh/wazuh-dashboard``, and ``wazuh/wazuh-agent`` images. The script prints the image names and tags under ``Image tags:`` before it starts building. Run only one of them, because a second build adds about 9 GB more build cache.

   .. only:: not prerelease

      Run the build script:

      .. code-block:: console

         # ./build-images.sh

      The command builds the ``wazuh/wazuh-manager``, ``wazuh/wazuh-indexer``, ``wazuh/wazuh-dashboard``, and ``wazuh/wazuh-agent`` images and tags them ``|WAZUH_CURRENT_DOCKER|``. The script prints the image names and tags under ``Image tags:`` before it starts building.

   When the script finishes, it prints Image build process completed!. To check the images, run the following command:

   .. code-block:: console

      # docker image ls 'wazuh/*'

   The output lists ``wazuh/wazuh-manager``, ``wazuh/wazuh-indexer``, ``wazuh/wazuh-dashboard``, and ``wazuh/wazuh-agent``, each with the tag that the script printed under Image tags:. The script prints each name with a docker.io/ prefix, which the list doesn't show.

   The ``-v`` option sets the Wazuh version in X.Y.Z format only. To build another Wazuh version, clone the tag of that version in step 1 instead.

   Each image installs its Wazuh package only if the package is signed with the Wazuh key. Use ``--skip-signature-check`` only together with ``--dev``, to build images from unsigned development packages.

   On every run, the script downloads the package list of the Wazuh version to ``wazuh-docker/build-docker-images/artifact_urls.yaml`` and replaces any earlier copy. To build from your own package list, pass it with the ``-a`` option.

   Start your package list from the ``artifact_urls.yaml`` file that the script downloads, and change the package URLs. To build from development packages, such as a nightly build, also add ``--dev``. The images are then tagged ``|WAZUH_CURRENT_DOCKER|-latest``, so they don't replace images tagged ``|WAZUH_CURRENT_DOCKER|``:

   .. code-block:: console

      # ./build-images.sh -a <PACKAGE_LIST> --dev

   Replace ``<PACKAGE_LIST>`` with the path of your file. The images install the packages only if they are signed with the Wazuh key, as with the downloaded list.

Next steps
----------

To deploy the images you built:

#. .. only:: prerelease

      In every ``image:`` line of ``wazuh-docker/single-node/docker-compose.yml``, ``wazuh-docker/multi-node/docker-compose.yml``, and ``wazuh-docker/wazuh-agent/docker-compose.yml``, set the tag you built: ``|WAZUH_CURRENT_DOCKER|-|WAZUH_CURRENT_DOCKER_REV|`` with ``-d |WAZUH_CURRENT_DOCKER_REV|``, ``|WAZUH_CURRENT_DOCKER|`` without it, or ``|WAZUH_CURRENT_DOCKER|-latest`` with ``--dev``.

   .. only:: not prerelease

      In every ``image:`` line of ``wazuh-docker/single-node/docker-compose.yml``, ``wazuh-docker/multi-node/docker-compose.yml``, and ``wazuh-docker/wazuh-agent/docker-compose.yml``, set the tag you built: ``|WAZUH_CURRENT_DOCKER|``, or ``|WAZUH_CURRENT_DOCKER|-latest`` with ``--dev``.

#. If this Docker host already runs a Wazuh Docker deployment, remove its containers: run ``docker compose down`` in its deployment directory. Don't add ``-v``, so its volumes are kept. Both stacks use the same container names and host ports, so only one of them can run at a time. Then set another project name in the deployment directory, because the stacks of both clones use the same volume names. For example, run ``echo COMPOSE_PROJECT_NAME=wazuh-custom > .env``.

#. Follow the :doc:`Wazuh Docker deployment <wazuh-container>` from the same clone.
