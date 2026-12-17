.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Wazuh provides a pre-built virtual machine (VM) image in Open Virtual Appliance (OVA) format.  It includes the Amazon Linux 2023 operating system and the Wazuh central components.

Virtual machine (VM)
====================

The Wazuh VM is a ready-to-run, all-in-one Wazuh |WAZUH_CURRENT_OVA| deployment in Open Virtual Appliance (OVA) format. Import it into VirtualBox or another OVA-compatible platform to evaluate Wazuh or to monitor a small environment. It runs Amazon Linux 2023 with these components:

-  Wazuh manager |WAZUH_CURRENT_OVA|
-  Wazuh indexer |WAZUH_CURRENT_OVA|
-  Wazuh dashboard |WAZUH_CURRENT_OVA|
-  Wazuh agent |WAZUH_CURRENT_OVA|

The preinstalled Wazuh agent reports to the local Wazuh manager. For high availability and scalability, use a :doc:`distributed deployment </installation-guide/index>`.

Download the `virtual appliance (OVA) <https://packages.wazuh.com/production/|WAZUH_CURRENT_MAJOR_OVA|/vm/wazuh-|WAZUH_CURRENT_OVA|.ova>`__.

.. |VM_AL_64_OVA| replace:: `wazuh-|WAZUH_CURRENT_OVA|.ova <https://packages.wazuh.com/production/|WAZUH_CURRENT_MAJOR_OVA|/vm/wazuh-|WAZUH_CURRENT_OVA|.ova>`__ (`sha512 <https://packages.wazuh.com/production/|WAZUH_CURRENT_MAJOR_OVA|/checksums/wazuh/|WAZUH_CURRENT_OVA|/wazuh-|WAZUH_CURRENT_OVA|.ova.sha512>`__)
.. |WAZUH_OVA_VERSION| replace:: |WAZUH_CURRENT_OVA|

+-------------------+-----------------------------------+--------------+----------------------+-----------------+
|  OS               | Architecture                      | VM Format    | Version              | Package         |
+===================+===================================+==============+======================+=================+
| Amazon Linux 2023 | 64-bit x86_64/AMD64 architecture  |      OVA     | |WAZUH_OVA_VERSION|  | |VM_AL_64_OVA|  |
+-------------------+-----------------------------------+--------------+----------------------+-----------------+

Hardware requirements
---------------------

Before you import the Wazuh VM, check that your host meets these requirements:

-  The host operating system must be 64-bit with x86_64/AMD64 architecture.
-  Enable hardware virtualization in the host firmware.
-  Install a virtualization platform, such as VirtualBox, on the host system.

The Wazuh VM is configured with these specifications by default:

.. |OVA_COMPONENT| replace:: Wazuh v|WAZUH_CURRENT_OVA| OVA

+------------------+----------------+--------------+--------------+
|    Component     |   CPU (cores)  |   RAM (GB)   | Storage (GB) |
+==================+================+==============+==============+
| |OVA_COMPONENT|  |       8        |      16      |     50       |
+------------------+----------------+--------------+--------------+

The default CPU and RAM match the :doc:`Quickstart </quickstart>` recommendation for 26 to 100 Wazuh agents. Its 50 GB disk matches the recommendation for up to 25 agents and 90 days of findings. For more agents, extend the disk. For up to 25 agents, you can lower it to 4 CPU cores and 8 GB of RAM when you import the VM.

.. _vm_import_and_access:

Import and access the virtual machine
-------------------------------------

#. Download the `wazuh-|WAZUH_CURRENT_OVA|.ova <https://packages.wazuh.com/production/|WAZUH_CURRENT_MAJOR_OVA|/vm/wazuh-|WAZUH_CURRENT_OVA|.ova>`__ file. To check the download, run the following command and compare the hash it prints with the one in the `sha512 <https://packages.wazuh.com/production/|WAZUH_CURRENT_MAJOR_OVA|/checksums/wazuh/|WAZUH_CURRENT_OVA|/wazuh-|WAZUH_CURRENT_OVA|.ova.sha512>`__ file. The two hashes must match.

   .. code-block:: console

      $ sha512sum wazuh-|WAZUH_CURRENT_OVA|.ova

#. Import the OVA into your virtualization platform. In VirtualBox, select **File** > **Import Appliance**, then select the ``wazuh-|WAZUH_CURRENT_OVA|.ova`` file. If your host can't spare 8 CPU cores and 16 GB of RAM, lower them to 4 cores and 8 GB before you click **Finish**. To import from a terminal instead, run the following command. To lower the VM to 4 CPU cores and 8 GB of RAM, add ``--vsys 0 --cpus 4 --memory 8192`` to it:

   .. code-block:: console

      $ VBoxManage import wazuh-|WAZUH_CURRENT_OVA|.ova

#. If you use VirtualBox, change two settings before you start the VM. Other graphics controllers can freeze the VM window. Without the UTC setting, the VM clock can jump by your time zone offset during the first start.

   -  Select the imported VM and click **Settings**. In VirtualBox 7.1 and later, switch from **Basic** to **Expert** mode at the top-left of the settings window.
   -  In **Display**, select ``VMSVGA`` from the **Graphics Controller** list.
   -  In **System** > **Motherboard**, select **Hardware Clock in UTC Time**.

   To change both settings from a terminal instead, run the following command while the VM is powered off. The VM's name in the OVA is ``Wazuh v|WAZUH_CURRENT_OVA| OVA``:

   .. code-block:: console

      $ VBoxManage modifyvm "Wazuh v|WAZUH_CURRENT_OVA| OVA" --graphicscontroller vmsvga --rtc-use-utc on

#. Start the VM. The first start configures the VM. With 4 CPU cores and 8 GB of RAM, it takes about 2 to 8 minutes, depending on the host.

#. Log in to the VM console, or over SSH to the VM's IP address. To find the address, run the following command on the console. Use the ``inet`` address of the interface on the network you connect from. With the default single network adapter, it is ``eth0``.

   .. code-block:: console

      $ ip -4 addr

   Use these credentials:

   -  User: ``wazuh-user``
   -  Password: ``wazuh``

   You must change this password at your first login, because the VM ships with it expired. At the first login, type ``wazuh`` again as the current password, then type your new password twice. The session then closes, so log in again with the new password. The SSH ``root`` user login is disabled. The ``wazuh-user`` has sudo privileges. To switch to root, run the following command:

   .. code-block:: console

      $ sudo -i

   The VM runs Amazon Linux in FIPS mode. For SSH key login, use an RSA or ECDSA key. Ed25519 keys are refused.

#. Check that the first start has finished:

   .. code-block:: console

      $ sudo systemctl status wazuh-starter

   It shows ``Active: activating (start)`` while the first start runs. When the first start has finished, it removes its own unit, so the command reports ``Unit wazuh-starter.service could not be found.`` You also see this after any later reboot. If it shows failed, see :ref:`vm_first_start_fails` in the Troubleshooting section.

Access the Wazuh dashboard
--------------------------

The ``admin`` password is generated for this VM at its first start. To print it, run the following command in the VM:

.. code-block:: console

   $ sudo grep '^WAZUH_INDEXER_ADMIN_PASSWORD=' /etc/wazuh-indexer/export/credentials.env | cut -d= -f2-

When the first start has finished, access the Wazuh dashboard in a web browser with these credentials. Replace ``<VM_IP_ADDRESS>`` with the VM's IP address from step 5 of :ref:`vm_import_and_access`:

-  URL: ``https://<VM_IP_ADDRESS>``
-  User: ``admin``
-  Password: the one the command above prints

The Wazuh indexer and Wazuh dashboard passwords, including this one, are in ``/etc/wazuh-indexer/export/credentials.env``. The Wazuh manager API passwords are in ``/etc/wazuh-manager/export/credentials.env``. In this file, ``WAZUH_MANAGER_API_PASSWORD`` is the password of the ``wazuh`` user. Only root can read these files. Keep both files, because the Wazuh components read them. To change the password of a Wazuh indexer or Wazuh manager API user, run ``/usr/share/wazuh-indexer/tools/wazuh-passwords-tool.sh -u <USER>`` as root. The tool generates a new password and saves it in these files.

To print the password of the ``wazuh`` user, run the following command in the VM:

.. code-block:: console

   $ sudo grep '^WAZUH_MANAGER_API_PASSWORD=' /etc/wazuh-manager/export/credentials.env | cut -d= -f2-

Until you trust the VM's certificate authority, your web browser warns about the Wazuh dashboard certificate. To trust it, copy ``/etc/wazuh-dashboard/export/ca.pem`` to your computer.

The file is readable by root only, so copy it over SSH with sudo. Run the following command on your computer. On Windows, run it in Command Prompt, because PowerShell can change the encoding of the file it writes:

.. code-block:: console

   $ ssh wazuh-user@<VM_IP_ADDRESS> sudo cat /etc/wazuh-dashboard/export/ca.pem > wazuh-dashboard-ca.pem

Then import ``wazuh-dashboard-ca.pem`` into your web browser or operating system as a trusted certificate authority.

Configuration files
-------------------

The Wazuh components on the VM use these configuration files:

-  Wazuh manager: ``/etc/wazuh-manager/wazuh-manager.conf``
-  Wazuh indexer: ``/etc/wazuh-indexer/opensearch.yml``
-  Wazuh indexer index templates and ISM policies: ``/etc/wazuh-indexer/wazuh-indexer-setup/setup.yml``
-  Wazuh dashboard: ``/etc/wazuh-dashboard/opensearch_dashboards.yml``
-  Wazuh agent: ``/var/ossec/etc/ossec.conf``

To configure a component, see the :doc:`User manual </user-manual/index>`.

For the ``setup.yml`` keys, see :ref:`Customizing index templates and ISM policies <wazuh_indexer_setup_customizing_templates>`.

The VM sets the Wazuh indexer heap to a quarter of its RAM at its first start. If you change the RAM of the VM later, edit the ``-Xms`` and ``-Xmx`` values in ``/etc/wazuh-indexer/jvm.options``, then restart the Wazuh indexer. Your values are kept after a reboot because the VM sets the heap only at its first start.

Network configuration
---------------------

By default, the VM uses a **Bridged Adapter** and gets its address from DHCP at its first start. To give the VM a static IP address, or when its address changes, see :doc:`Changing the VM address </deployment-options/virtual-machine/changing-the-vm-address>`.

Enroll Wazuh agents
-------------------

To monitor additional endpoints, enroll Wazuh agents on them with an enrollment token. Wazuh 5.x agents connect to the VM on TCP port ``1517`` for enrollment and for their connection. Older agents use TCP port ``1515`` for enrollment and port ``1514`` for their connection.

#. Run the following command in the VM as root to create an enrollment token. Replace ``<VM_IP_ADDRESS>`` with the address the agents use to reach the VM. It must be an address in the VM's certificates. The addresses on its network interfaces at first start are already included. If the address has changed since then, see :ref:`vm_reissue_manager_certificates` first.

   .. code-block:: console

      # /var/wazuh-manager/bin/wazuh-manager-authd --create-enrollment-token --address <VM_IP_ADDRESS>

   Copy the token, which is the first line of the output. The ``pin`` value in the lines below it isn't the token. By default, the token is valid for 30 days. When ``<VM_IP_ADDRESS>`` is an IP address, the output ends with a WARNING line that says the token stops working if the Wazuh manager's address changes. The token works while the VM keeps that address.

#. :doc:`Deploy the Wazuh agent </installation-guide/wazuh-agent/index>` on each endpoint, and use the token as the value of ``WAZUH_ENROLLMENT_TOKEN``.

Troubleshooting
---------------

.. _vm_first_start_fails:

The first start fails
^^^^^^^^^^^^^^^^^^^^^

If ``sudo systemctl status wazuh-starter`` shows failed, the first start stopped with an error, and the Wazuh dashboard doesn't start. To see why, run ``sudo journalctl -u wazuh-starter``. A line such as ``httpclient-dispatch-4 ERROR null``, followed by a ``java.util.ConcurrentModificationException`` trace, can follow ``Done with success`` in the output. It doesn't mean that the first start failed.

VM fails to start on AMD processors with VMware
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

**Issue**:

-  After importing the Wazuh OVA into VMware Workstation on a host with an AMD processor, the VM fails to start with the error:

   .. code-block:: none

      The guest operating system has disabled the CPU. Power off or reset the virtual machine.

**Workaround**:

#. Locate and edit the VM ``.vmx`` file after importing the OVA.
#. Add the following lines to the end of the file:

   .. code-block:: ini

      cpuid.0.eax = "0000:0000:0000:0000:0000:0000:0000:1011"
      cpuid.0.ebx = "0111:0101:0110:1110:0110:0101:0100:0111"
      cpuid.0.ecx = "0110:1100:0110:0101:0111:0100:0110:1110"
      cpuid.0.edx = "0100:1001:0110:0101:0110:1110:0110:1001"
      cpuid.1.eax = "0000:0000:0000:0001:0000:0110:0111:0001"
      cpuid.1.ebx = "0000:0010:0000:0001:0000:1000:0000:0000"
      cpuid.1.ecx = "1000:0010:1001:1000:0010:0010:0000:0011"
      cpuid.1.edx = "0000:0111:1000:1011:1111:1011:1111:1111"
      featureCompat.enable = "FALSE"

#. Save the file and power on the VM. These lines make VMware present the CPU to the VM as an older Intel CPU without AVX instructions, which can reduce performance. Use them only if you get the error above.

.. toctree::
   :hidden:
   :maxdepth: 1

   changing-the-vm-address
