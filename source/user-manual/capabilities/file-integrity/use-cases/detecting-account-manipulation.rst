.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to use the Wazuh FIM module to detect changes to SSH authorized_keys files and see which user made them.

Detect account manipulation
============================

An attacker who adds a public key to a user's ``~/.ssh/authorized_keys`` file can log in as that user without a password. Monitor these files with the FIM module to get a finding each time one changes, with the user who changed it.

Use case description
---------------------

+--------------------------------+---------------------------------------------------------------+
| Endpoint                       | Description                                                   |
+================================+===============================================================+
| **Red Hat Enterprise Linux 9** | The FIM module detects SSH key modification on this endpoint. |
+--------------------------------+---------------------------------------------------------------+

Configuration
-------------

Perform the following steps to configure the FIM module to monitor SSH key modification.

This configuration uses who-data monitoring in audit mode, which needs the audit daemon on the endpoint. See :ref:`Requirements <who_data_audit_requirements>` in *Who-data monitoring on Linux*.

The FIM module expands the wildcard in ``/home/*/.ssh/authorized_keys`` to the files that exist when the Wazuh agent starts and at each scheduled scan. Make sure the ``authorized_keys`` file of the user exists before you restart the Wazuh agent. If it doesn't, create it as root, replacing ``<USER_NAME>`` with the name of the user:

.. code-block:: console

   # su - <USER_NAME> -c 'mkdir -m 700 -p ~/.ssh && touch ~/.ssh/authorized_keys && chmod 600 ~/.ssh/authorized_keys'

#. Edit the ``/var/ossec/etc/ossec.conf`` configuration file and add ``authorized_keys`` for monitoring inside the ``<ossec_config>`` block:

   .. code-block:: xml

      <syscheck>
        <directories whodata="yes">/home/*/.ssh/authorized_keys</directories>
      </syscheck>

#. Restart the Wazuh agent to apply the configuration:

   .. code-block:: console

      # systemctl restart wazuh-agent

Test the configuration
-----------------------

Log in to the Red Hat Enterprise Linux 9 endpoint as the user whose ``authorized_keys`` file you change, not as root, and run the following commands from the user's home directory. The configuration monitors ``/home/*/.ssh/authorized_keys``, so a change to the ``/root/.ssh/authorized_keys`` file of the root user doesn't generate a finding.

#. Create the ``.ssh`` directory with the correct permissions, then generate an SSH key pair for user authentication and save it as ``.ssh/test_key``:

   .. code-block:: console

      $ mkdir -m 700 -p ~/.ssh && ssh-keygen -f ~/.ssh/test_key -N ""

   The ``-N ""`` option creates the key without a passphrase, so ``ssh-keygen`` doesn't prompt for one.

#. Run the following command to append your ``test_key.pub`` public key to the ``authorized_keys`` file of the user:

   .. code-block:: console

      $ cat ~/.ssh/test_key.pub >> ~/.ssh/authorized_keys && chmod 600 ~/.ssh/authorized_keys

Visualize the finding
----------------------

Go to **Endpoint security** > **File Integrity Monitoring** > **Findings** on the Wazuh dashboard. The finding title is ``Wazuh FIM - File modified - /home/<USER_NAME>/.ssh/authorized_keys``, and ``user.name`` shows the user who changed the file.

.. thumbnail:: /images/manual/fim/changes-authorized-keys-file.png
   :title: Changes to the authorized_keys file
   :alt: Changes to the authorized_keys file
   :align: center
   :width: 80%
