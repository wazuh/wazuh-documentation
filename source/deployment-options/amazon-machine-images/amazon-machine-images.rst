.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: The Wazuh AMI is a ready-to-use, all-in-one Wazuh 5.0.0 deployment for Amazon EC2 that configures itself on first boot.

Amazon Machine Images (AMI)
===========================

The Wazuh Amazon Machine Image (AMI) is a ready-to-use Wazuh deployment for Amazon Elastic Compute Cloud (Amazon EC2). You launch it as an instance, and the Wazuh components configure themselves on first boot. The Wazuh |WAZUH_CURRENT_AMI| AMI runs on Amazon Linux 2023 and includes the following components:

-  Wazuh manager |WAZUH_CURRENT_AMI|
-  Wazuh indexer |WAZUH_CURRENT_AMI|
-  Wazuh dashboard |WAZUH_CURRENT_AMI|
-  Wazuh agent |WAZUH_CURRENT_AMI|

All Wazuh central components run on one instance, in an all-in-one configuration. The pre-installed Wazuh agent enrolls with the local Wazuh manager and monitors the instance itself. Monitoring starts after first-boot configuration finishes.

Packages list
-------------

.. |AMI_PRODUCT_PAGE_AMD64| replace:: `Wazuh All-In-One Deployment AMD64 <https://aws.amazon.com/marketplace/pp/prodview-tuhyxrynag6l6>`__

.. |AMI_PRODUCT_PAGE_ARM64| replace:: `Wazuh All-In-One Deployment ARM64 <https://aws.amazon.com/marketplace/pp/prodview-ngu4erxiympla>`__

.. |var_WAZUH_CURRENT_AMI| replace:: ``|WAZUH_CURRENT_AMI|``

+---------------------+-------------------------------+-------------+-------------------------+------------------------------------+
| Distribution        | Architecture                  | VM format   | Wazuh release           | Product page                       |
+=====================+===============================+=============+=========================+====================================+
| Amazon Linux 2023   | ``x86_64``                    | AWS AMI     | |var_WAZUH_CURRENT_AMI| | |AMI_PRODUCT_PAGE_AMD64|           |
+---------------------+-------------------------------+-------------+-------------------------+------------------------------------+
| Amazon Linux 2023   | ``aarch64``                   | AWS AMI     | |var_WAZUH_CURRENT_AMI| | |AMI_PRODUCT_PAGE_ARM64|           |
+---------------------+-------------------------------+-------------+-------------------------+------------------------------------+

Deployment alternatives
-----------------------

Both of the following methods launch the same Wazuh AMI. Use the AWS Marketplace to subscribe before you launch, or the EC2 console to subscribe and launch in one wizard:

-  Launch an instance from the AWS Marketplace.
-  Deploy an instance using the AWS Management Console.

.. note::

   The `Wazuh Consulting Service <https://aws.amazon.com/marketplace/pp/prodview-ve4mgmhukgmzi>`__ is also available in the AWS Marketplace. It offers professional service packages for your Wazuh deployment.

Launch an instance from the AWS Marketplace
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Launch the pre-built Wazuh AMI to deploy the Wazuh components on an Amazon EC2 instance.

#. Open `Wazuh All-In-One Deployment AMD64 <https://aws.amazon.com/marketplace/pp/prodview-tuhyxrynag6l6>`__ for x86_64, or `Wazuh All-In-One Deployment ARM64 <https://aws.amazon.com/marketplace/pp/prodview-ngu4erxiympla>`__ for aarch64, in the AWS Marketplace. Then click **View purchase options**.

#. Review the information and the terms for the software, then click **Subscribe**.

   AWS sends you an email that confirms the subscription.

#. Click **Launch your software**.

#. Select **Amazon EC2** as the service, **Launch from EC2 console** as the launch method, and a Region.

#. Click **Launch from EC2** to open the launch page in the AWS Management Console.

#. Review the instance type, key pair, security group, and root volume before you launch the instance. Select a key pair for SSH access and allocate at least 100 GiB of ``gp3`` storage.

   .. note::

      Select ``c5a.2xlarge`` for x86_64 or ``c6g.2xlarge`` for aarch64 as the instance type. Wazuh 5.0 needs more resources than earlier versions, and smaller instance types can stop responding.

   .. warning::

      The security group must allow the :ref:`ports that the Wazuh AMI uses <default_ports>`. Select **Create security group** to create a group with the seller's default settings, then limit each source to trusted addresses.

#. Click **Launch instance**.

The instance needs about five minutes to finish its first-boot configuration. After first-boot configuration finishes, follow :ref:`Access the Wazuh dashboard <ami_wazuh_ui>`.

Deploy an instance using the AWS Management Console
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Use the Amazon EC2 launch wizard to configure an instance from the pre-built Wazuh AMI.

#. Sign in to the AWS Management Console and open the **EC2** console.

#. Click **Launch instance**.

#. Click **Browse more AMIs** in **Application and OS Images**.

#. Search for **Wazuh All-In-One Deployment** by Wazuh Inc. in the **AWS Marketplace AMIs** tab. Click **Select** on **Wazuh All-In-One Deployment AMD64** for x86_64 or **Wazuh All-In-One Deployment ARM64** for aarch64. Don't select **Wazuh 4.x All-In-One Deployment**, which launches Wazuh 4.14. The instance type in step 5 must match this architecture.

   Click **Subscribe on instance launch** or **Subscribe now** to subscribe to the product.

#. Select ``c5a.2xlarge`` for x86_64 or ``c6g.2xlarge`` for aarch64 in **Instance type**.

#. Select your key pair in **Key pair (login)**, or click **Create new key pair** to create one.

   .. warning::

      Select a key pair before you launch the instance. You need its private key file to connect with SSH and retrieve the passwords.

#. Configure the security group in **Network settings**.

   Select **Create security group** to create a group with the seller's default settings. Check that it allows the :ref:`ports that the Wazuh AMI uses <default_ports>`, and limit each source to trusted addresses.

#. Set the root volume to 100 GiB or more and the volume type to **gp3** in **Configure storage**.

#. Review the configuration in **Summary** and click **Launch instance**.

The instance needs about five minutes to finish its first-boot configuration. After first-boot configuration finishes, follow :ref:`Access the Wazuh dashboard <ami_wazuh_ui>`.

Configuration files
-------------------

The Wazuh AMI includes preconfigured Wazuh components. You can customize each component in the same way as in a standard Wazuh installation. The following table lists the configuration file for each component.

+-----------------+------------------------------------------------------+
| Component       | Configuration file                                   |
+=================+======================================================+
| Wazuh manager   | ``/etc/wazuh-manager/wazuh-manager.conf``            |
+-----------------+------------------------------------------------------+
| Wazuh indexer   | ``/etc/wazuh-indexer/opensearch.yml``                |
+-----------------+------------------------------------------------------+
| Wazuh indexer   | ``/etc/wazuh-indexer/wazuh-indexer-setup/setup.yml`` |
| index templates |                                                      |
| and ISM         |                                                      |
| policies        |                                                      |
+-----------------+------------------------------------------------------+
| Wazuh dashboard | ``/etc/wazuh-dashboard/opensearch_dashboards.yml``   |
+-----------------+------------------------------------------------------+
| Wazuh agent     | ``/var/ossec/etc/ossec.conf``                        |
+-----------------+------------------------------------------------------+

.. note::

   The ``/var/ossec/etc/ossec.conf`` file configures the pre-installed Wazuh agent, not the Wazuh manager.

To learn more about configuring each component, see the :doc:`User manual </user-manual/index>`.

For the ``setup.yml`` keys, see :ref:`Customizing index templates and ISM policies <wazuh_indexer_setup_customizing_templates>`.

On first boot, the AMI sets the Wazuh indexer heap to a quarter of the instance memory. After that, you can change the heap in ``/etc/wazuh-indexer/jvm.options``.

.. _ami_wazuh_ui:

Access the Wazuh dashboard
--------------------------

The Wazuh AMI has no default passwords. On first boot, the instance generates its own passwords, certificates, and certificate authority (CA). The passwords are stored as follows:

-  Wazuh indexer ``admin``, ``kibanaserver``, and ``wazuh-manager`` users are in ``/etc/wazuh-indexer/export/credentials.env``.
-  Wazuh manager API ``wazuh`` and ``wazuh-internal-client`` users are in ``/etc/wazuh-manager/export/credentials.env``.

Only the ``root`` user can read these files. Keep both files, because the Wazuh components read them. To change a password, run ``sudo /usr/share/wazuh-indexer/tools/wazuh-passwords-tool.sh``. The tool writes the new password to the same file.

Each Wazuh central component keeps its CA in its own directory:

-  Wazuh indexer: ``/etc/wazuh-indexer/ca``
-  Wazuh manager: ``/etc/wazuh-manager/ca``
-  Wazuh dashboard: ``/etc/wazuh-dashboard/ca``

Keep these directories, because the components reissue their certificates from them.

.. warning::

   SSH access and Wazuh dashboard access are unavailable until first-boot configuration finishes.

Read the ``admin`` password from the instance, then log in to the Wazuh dashboard. You need the private key file of the key pair you selected at launch.

#. Get the public IP address of the instance from the **Details** tab on the **Instances** page of the EC2 console.

   Use the private IP address instead if you connect from inside a VPC without internet access.

#. Restrict the permissions of your private key file if you use Linux or macOS:

   .. code-block:: console

      $ chmod 400 "<KEY_PAIR_FILE>"

#. Connect to the instance with SSH as ``wazuh-user``:

   .. code-block:: console

      $ ssh -i "<KEY_PAIR_FILE>" wazuh-user@<YOUR_INSTANCE_IP>

   Replace ``<KEY_PAIR_FILE>`` with the path to your private key file and ``<YOUR_INSTANCE_IP>`` with the IP address from step 1.

#. Run the following command to read the ``admin`` password:

   .. code-block:: console

      $ sudo grep '^WAZUH_INDEXER_ADMIN_PASSWORD=' /etc/wazuh-indexer/export/credentials.env | cut -d= -f2-

#. Open ``https://<YOUR_INSTANCE_IP>`` in a web browser and accept the certificate warning.

#. Log in with the username ``admin`` and the password from step 4.

**Optional:** To stop the browser certificate warning, trust the Wazuh dashboard CA. Run the following command on your computer to copy it:

.. code-block:: console

   $ ssh -i "<KEY_PAIR_FILE>" wazuh-user@<YOUR_INSTANCE_IP> sudo cat /etc/wazuh-dashboard/export/ca.pem > wazuh-dashboard-ca.pem

Import ``wazuh-dashboard-ca.pem`` into your web browser or operating system as a trusted CA. On Windows, run the command in Command Prompt.

Security considerations about SSH
---------------------------------

-  SSH accepts key pair logins for ``wazuh-user`` only, with the key pair you selected at launch.

-  You must download the key generated or stored in AWS to access the instance with a key pair. Then, run the following command to connect to the instance.

   .. code-block:: console

      $ ssh -i "<KEY_PAIR_FILE>" wazuh-user@<YOUR_INSTANCE_IP>

Next steps
----------

To monitor other systems, :doc:`deploy Wazuh agents on them </installation-guide/wazuh-agent/index>`.

Wazuh agents enroll with a token that the Wazuh manager creates for the address they connect to. Connect to the instance with SSH and run the following command to create a token:

.. code-block:: console

   $ sudo /var/wazuh-manager/bin/wazuh-manager-authd --create-enrollment-token --address <YOUR_INSTANCE_IP>

Pass the token to the Wazuh agent installer in the ``WAZUH_ENROLLMENT_TOKEN`` variable, and use the same address for the Wazuh manager. The security group must allow inbound TCP port ``1517`` from the Wazuh agents, or ``1514`` for Wazuh 4.x agents.

.. note::

   The Wazuh manager and Wazuh dashboard certificates include only the addresses that the instance has at first boot. A stop and start without an Elastic IP address gives the instance a new public IP address. Wazuh agents that connect to a new address fail certificate verification. Creating an enrollment token for it fails with ``ERROR 9025: Enrollment token refused: address not in certificate SAN``. In that case, `reissue the Wazuh manager and Wazuh dashboard certificates <https://github.com/wazuh/wazuh-virtual-machines/blob/v|WAZUH_CURRENT_TAG|/docs/ref/modules/configurer/post/ami/post-ami.md#certificate-lifecycle-after-first-boot>`__ for the new address.

Migrating from a Wazuh 4.x AMI
------------------------------

To move from a Wazuh 4.x AMI, launch an instance from this AMI as a new deployment. Then move your data with the Wazuh migration tool, as :doc:`Migration guide </migration-guide/index>` describes. The Wazuh agents keep their IDs, names, keys, and groups, and reconnect without enrolling again. The following points apply to the AMI:

-  Launch the Wazuh |WAZUH_CURRENT_AMI| instance on an address that your Wazuh agents don't use. Keep the Elastic IP address or DNS name on the Wazuh 4.x instance until you switch.
-  The Wazuh 4.x AMI has no ``wazuh-install-files.tar`` file. The export prompts for the passwords of the Wazuh indexer ``admin`` user and the Server API ``wazuh`` user. Unless you changed them, both are the EC2 instance ID with its first letter in uppercase, for example ``I-07f25f6afe4789342``.
-  The Wazuh |WAZUH_CURRENT_AMI| AMI enrolls its own Wazuh agent as ID 001. If a migrated Wazuh agent needs that ID, the import enrolls the local Wazuh agent again with the next free ID.
-  Before you switch, add the Elastic IP address or DNS name to the Wazuh manager certificate. The certificate includes only the addresses that the instance has at first boot.
-  To switch, move the Elastic IP address or DNS name to the Wazuh |WAZUH_CURRENT_AMI| instance. The Wazuh agents reconnect with their existing IDs and keys.
