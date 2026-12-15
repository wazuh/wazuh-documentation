.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Use Wazuh FIM for NIST 800-53 CM-6 and SI-4 to detect changes to files, directories, and Windows registry keys.

Wazuh file integrity monitoring for NIST 800-53
===============================================

The Wazuh File Integrity Monitoring (FIM) module watches the files and directories that you choose on your endpoints. It generates a finding when a file is created, modified, or deleted, and records what changed.

The Wazuh File Integrity Monitoring module assists you in meeting the following NIST 800-53 controls:

-  **CM-6 Configuration settings:** Define secure configuration settings for the hardware, software, and firmware in your systems, and keep every component set to those values.

-  **SI-4 System monitoring:** Monitor your systems at their boundaries and internally to detect attacks, signs of attacks, and unauthorized use.

Wazuh helps meet CM-6 and SI-4 by monitoring changes to files, directories, and Windows registry keys.

Use cases
---------

Detect SSH configuration changes
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Wazuh helps meet the CM-6 Configuration settings requirement by providing file integrity monitoring on specified files and paths.

In this scenario, the Wazuh FIM module monitors the ``/etc/ssh`` directory, which contains the SSH configuration file ``/etc/ssh/sshd_config``, on an Ubuntu 24.04 endpoint to detect changes in the SSH configuration. Monitor the directory for changes using the steps below:

#. Switch to the root user and install the OpenSSH server:

   .. code-block:: console

      $ sudo su
      # apt install openssh-server

#. Add the following configuration to the ``<syscheck>`` block of the Wazuh agent configuration file ``/var/ossec/etc/ossec.conf``.

   This monitors all files in the ``/etc/ssh`` directory, including ``/etc/ssh/sshd_config``, for changes:

   .. code-block:: xml

      <directories report_changes="yes" realtime="yes">/etc/ssh</directories>

#. Restart the Wazuh agent to apply the changes:

   .. code-block:: console

      # systemctl restart wazuh-agent

#. Enable the ``PasswordAuthentication`` option in the ``/etc/ssh/sshd_config`` file to create a change in the SSH configuration:

   .. code-block:: console

      # sed -i.`date -I` 's/^#PasswordAuthentication yes/PasswordAuthentication yes/' /etc/ssh/sshd_config

#. Click the upper-left menu icon (**☰**) and go to **Endpoint security > File Integrity Monitoring**.

   Switch to the **Findings** tab and search for ``file.path:"/etc/ssh/sshd_config"``. Expand the ``Wazuh FIM - File modified - /etc/ssh/sshd_config`` finding. The ``file.diff`` field shows the changed line, and the ``wazuh.rule.compliance.nist_800_53`` field shows AU-6, CM-6, and SI-4. For the first change after the Wazuh agent restarts, ``file.diff`` can show ``Unable to calculate diff due to no previous data stored for this file.`` The ``sed`` command also saves a copy of the original file as ``/etc/ssh/sshd_config.<YYYY-MM-DD>``, so you also see a finding for this backup file. After you finish this use case, restore the original file with ``mv /etc/ssh/sshd_config.<YYYY-MM-DD> /etc/ssh/sshd_config``.

   .. thumbnail:: /images/compliance/nist/fim-sshd-config-finding.png
      :title: FIM finding for the sshd_config file
      :alt: FIM finding for the sshd_config file
      :align: center
      :width: 80%

Detect change actors to UFW rules using who-data
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Wazuh helps meet SI-4 System monitoring by detecting system configuration changes and providing additional audit data on triggered events.

In this scenario, the Wazuh FIM monitors the Uncomplicated Firewall (UFW) rule files in the ``/etc/ufw/`` directory on an Ubuntu 24.04 endpoint. Using who-data, you can get more information, such as the user, program, or process that changed a monitored file or folder. Perform the steps below to monitor and detect changes to the UFW rule files:

#. Switch to the root user, then install the Audit daemon (``auditd``) and restart the Audit service. Who-data monitoring uses ``auditd`` to find out who made each change. On Ubuntu 24.04, the ``auditd`` package already includes the ``af_unix`` plugin that who-data monitoring needs:

   .. code-block:: console

      $ sudo su
      # apt-get install auditd
      # service auditd restart

#. Add the following configuration to the ``<syscheck>`` block of the Wazuh agent configuration file ``/var/ossec/etc/ossec.conf``.

   This monitors all UFW rule files for changes:

   .. code-block:: xml

      <directories report_changes="yes" whodata="yes">/etc/ufw/</directories>

   UFW stores its rule files in the ``/etc/ufw/`` directory, and all rule files have the extension ``.rules``. The configuration above monitors the modification, addition, and deletion of any files in the ``/etc/ufw/`` directory.

#. Restart the Wazuh agent to apply the changes:

   .. code-block:: console

      # systemctl restart wazuh-agent

#. Modify the permissions for an existing rule file, ``user.rules``, in the ``/etc/ufw`` directory to create a change to the UFW rule files:

   .. code-block:: console

      # chmod 777 /etc/ufw/user.rules

#. Click the upper-left menu icon (**☰**) and go to **Endpoint security > File Integrity Monitoring**.

#. Switch to the **Findings** tab and search for ``file.path:"/etc/ufw/user.rules"``. The finding shows that the file permissions changed.

#. Expand the finding. The ``user.name`` and ``process.name`` fields show the user and the process that changed the file, and the ``event.original`` field shows an overview of the event.

   .. thumbnail:: /images/compliance/nist/fim-ufw-user-rules-finding.png
      :title: FIM finding for the user.rules file
      :alt: FIM finding for the user.rules file
      :align: center
      :width: 80%

After you review the finding, restore the original permissions of the rule file with ``chmod 640 /etc/ufw/user.rules``. Otherwise, later ``ufw`` commands warn that ``/etc/ufw/user.rules`` is world writable.
