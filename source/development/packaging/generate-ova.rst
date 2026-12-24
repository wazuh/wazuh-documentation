.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Build the Wazuh OVA virtual machine with the CI workflow or locally with VirtualBox and Vagrant.

Virtual machine
===============

The Wazuh OVA is an all-in-one virtual machine with the Wazuh manager, Wazuh indexer, and Wazuh dashboard installed.

Build with the CI workflow
--------------------------

The **(5.x) OVA Builder** workflow, ``5_OVA_builder.yaml`` in the wazuh-virtual-machines repository, builds the OVA on AWS and stores it in an S3 bucket.

.. list-table::
   :header-rows: 1

   * - Input
     - Description
     - Default
   * - ``id``
     - Identifier of the run
     - None
   * - ``checksum``
     - Generate a ``.sha512`` file
     - ``false``
   * - ``wazuh_virtual_machines_reference``
     - Branch or tag of wazuh-virtual-machines
     - Required
   * - ``wazuh_automation_reference``
     - Branch or tag of wazuh-automation
     - ``|WAZUH_CURRENT|``
   * - ``is_stage``
     - Use the release file name
     - ``false``
   * - ``ova_revision``
     - Revision of the OVA. Use ``0`` for development builds.
     - ``0``
   * - ``wazuh_package_type``
     - ``prod``, ``pre-prod``, or ``dev``
     - ``dev``
   * - ``commit_list``
     - Five component revisions for ``dev``: indexer, manager, dashboard, agent, and installation assistant. Each is ``latest`` or a commit hash.
     - ``latest`` for each
   * - ``skip_signature_check``
     - Install unsigned development packages
     - ``false``
   * - ``destroy``
     - Destroy the build instance at the end
     - ``true``

The file name depends on ``is_stage``. ``<VERSION>`` is the ``version`` field of ``VERSION.json``.

+--------------+-------------------------------------------------------------+
| ``is_stage`` | Files produced                                              |
+==============+=============================================================+
| ``true``     | ``wazuh-<VERSION>-<OVA_REVISION>.ova``                      |
+--------------+-------------------------------------------------------------+
| ``false``    | ``wazuh-<VERSION>-<OVA_REVISION>_<SHORT_SHA>.ova``, where   |
|              | ``<SHORT_SHA>`` is the wazuh-virtual-machines commit, and a |
|              | copy named ``wazuh-<VERSION>-latest.ova``                   |
+--------------+-------------------------------------------------------------+

Build locally
-------------

The ``wazuh_local_ova`` module builds the OVA on your workstation with VirtualBox and Vagrant. The host needs at least 8 CPU cores, more than 16 GB of RAM, hardware virtualization (VT-x or AMD-V) available to VirtualBox, Git, Python 3.12 or later, ``pip``, and ``hatch``. The build VM uses 8 vCPUs and 16 GB of RAM. On a cloud instance, hardware virtualization needs an instance type with nested virtualization enabled, or a bare-metal instance.

.. code-block:: console

   $ git clone -b v|WAZUH_CURRENT_TAG| https://github.com/wazuh/wazuh-virtual-machines.git <WORK_DIR>/wazuh-virtual-machines
   $ cd <WORK_DIR>/wazuh-virtual-machines
   $ hatch run local-ova:create -e release -o <WORK_DIR>

+---------------------------------+------------------------------------------------+---------------------------------------+
| Option                          | Description                                    | Default                               |
+=================================+================================================+=======================================+
| ``-n``, ``--name``              | Name of the OVA file                           | ``wazuh-local-ova``                   |
+---------------------------------+------------------------------------------------+---------------------------------------+
| ``-o``, ``--output``            | Output directory                               | The current directory                 |
+---------------------------------+------------------------------------------------+---------------------------------------+
| ``-e``, ``--environment``       | Where the package URLs come from: ``release``, | ``release``                           |
|                                 | ``pre-release``, or ``dev``                    |                                       |
+---------------------------------+------------------------------------------------+---------------------------------------+
| ``-p``, ``--packages-url-path`` | Local artifact URLs file, for ``dev`` only     | ``artifact_urls.yaml`` in the current |
|                                 |                                                | directory                             |
+---------------------------------+------------------------------------------------+---------------------------------------+
| ``-c``, ``--checksum``          | Generate a ``.sha512`` file                    | Off                                   |
+---------------------------------+------------------------------------------------+---------------------------------------+
| ``--skip-signature-check``      | Install unsigned development packages          | Off                                   |
+---------------------------------+------------------------------------------------+---------------------------------------+
