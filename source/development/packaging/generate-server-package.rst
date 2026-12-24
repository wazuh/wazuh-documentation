.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Build Wazuh manager DEB and RPM packages with the generate_package.sh script or in CI.

Wazuh manager
=============

``<WAZUH_REPO>/packages/generate_package.sh`` builds a manager or agent DEB or RPM package inside a builder image.

.. code-block:: console

   $ <WAZUH_REPO>/packages/generate_package.sh -t manager -a amd64 --system deb -s <WORK_DIR>
   $ <WAZUH_REPO>/packages/generate_package.sh -t manager -a arm64 --system rpm -s <WORK_DIR> -c

+----------------------------+------------------------------------------------+-----------------------------------------+
| Option                     | Description                                    | Default                                 |
+============================+================================================+=========================================+
| ``-t``, ``--target``       | ``manager`` or ``agent``                       | ``agent``                               |
+----------------------------+------------------------------------------------+-----------------------------------------+
| ``-a``, ``--architecture`` | ``amd64`` or ``arm64``                         | ``amd64``                               |
+----------------------------+------------------------------------------------+-----------------------------------------+
| ``--system``               | ``deb`` or ``rpm``                             | ``deb``                                 |
+----------------------------+------------------------------------------------+-----------------------------------------+
| ``-b``, ``--branch``       | Branch to download from GitHub and build       | The local checkout                      |
+----------------------------+------------------------------------------------+-----------------------------------------+
| ``--sources``              | Absolute path of a source tree to build        | The checkout the script belongs to      |
+----------------------------+------------------------------------------------+-----------------------------------------+
| ``-j``, ``--jobs``         | Parallel jobs                                  | ``2``                                   |
+----------------------------+------------------------------------------------+-----------------------------------------+
| ``-r``, ``--revision``     | Package revision                               | ``0``                                   |
+----------------------------+------------------------------------------------+-----------------------------------------+
| ``-s``, ``--store``        | Destination of the package                     | ``<WAZUH_REPO>/packages/output``        |
+----------------------------+------------------------------------------------+-----------------------------------------+
| ``-p``, ``--path``         | Installation path                              | ``/var/wazuh-manager`` for the manager, |
|                            |                                                | ``/var/ossec`` for the agent            |
+----------------------------+------------------------------------------------+-----------------------------------------+
| ``-d``, ``--debug``        | Build without optimization                     | Off                                     |
+----------------------------+------------------------------------------------+-----------------------------------------+
| ``-c``, ``--checksum``     | Generate a checksum file                       | Off                                     |
+----------------------------+------------------------------------------------+-----------------------------------------+
| ``--is_stage``             | Use the release name, without the commit hash  | Off                                     |
+----------------------------+------------------------------------------------+-----------------------------------------+
| ``--src``                  | Also generate the source package               | Off                                     |
+----------------------------+------------------------------------------------+-----------------------------------------+
| ``--dont-build-docker``    | Use a builder image already built locally      | Off                                     |
+----------------------------+------------------------------------------------+-----------------------------------------+
| ``--tag``                  | Tag of the builder image                       | ``latest``                              |
+----------------------------+------------------------------------------------+-----------------------------------------+
| ``--future``               | Build a test package versioned x.30.0          | Off                                     |
+----------------------------+------------------------------------------------+-----------------------------------------+
| ``--force``                | Allow a manager package with ``-p /var/ossec`` | Off                                     |
+----------------------------+------------------------------------------------+-----------------------------------------+
| ``--verbose``              | Print each command as it runs                  | Off                                     |
+----------------------------+------------------------------------------------+-----------------------------------------+

Without ``--is_stage``, the 7-character commit hash of the built sources is appended to the package name. With both ``-b`` and ``--sources``, the script builds the mounted sources. RPM packages use ``x86_64`` for ``amd64`` and ``aarch64`` for ``arm64``. An arm64 build on an x86_64 host needs QEMU user emulation, from the ``qemu-user-static`` package.

The manager recipe runs ``install.sh`` inside the container with ``USER_RESOLVE_CREDENTIALS="n"``. The package maintainer scripts then create the CA, certificates, and passwords on the host that installs the package.

The same packages build in CI. ``5_builderpackage_manager.yml`` builds the manager and ``5_builderpackage_agent-linux.yml`` builds the Linux agent:

.. code-block:: console

   $ gh workflow run 5_builderpackage_manager.yml --ref <BRANCH> -f architecture=amd64 -f system=deb -f revision=0 -f docker_image_tag=auto

On pull requests, the manager build compares the installed files of the package with ``<WAZUH_REPO>/.github/actions/check_files/manager_base.csv``. A new, moved, or re-moded installed file needs its row in that file.
