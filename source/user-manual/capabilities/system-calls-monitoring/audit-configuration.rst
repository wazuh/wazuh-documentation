.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to configure Wazuh to monitor Linux system calls with the Linux Audit framework, including the Wazuh manager integration and the monitored endpoint setup.

.. _audit-configuration:

Configuring Linux system call monitoring
========================================

Wazuh manager
-------------

The Wazuh manager needs no configuration. The built-in Auditd integration decodes Linux Audit events and writes the audit key of each record to the ``rule.name`` field. To map custom record types or system call values, extend the integration with :doc:`Key-Value Databases </user-manual/data-analysis/key-value-databases>`.

.. _audit-configuration-monitored-endpoint:

Monitored endpoint
------------------

#. Install the Linux Audit package on the monitored endpoint if it is not already installed:

   .. tabs::

      .. group-tab:: Yum

         .. code-block:: console

            # yum install -y audit

      .. group-tab:: APT

         .. code-block:: console

            # apt install -y auditd

      .. group-tab:: DNF

         .. code-block:: console

            # dnf install -y audit

   .. note::
      The audit package enables and starts the audit daemon. If the package was already on the endpoint when you installed the Wazuh agent, the agent installation added the configuration in step 2. To check, run ``grep audit.log /var/ossec/etc/ossec.conf`` as root. If it prints the ``<location>`` line, skip steps 2 and 3.

#. Add the configuration below inside the ``<ossec_config>`` block of the Wazuh agent configuration ``/var/ossec/etc/ossec.conf`` file. This configures Wazuh to read the audit log file to process events the Linux Audit system detects:

   .. code-block:: xml

      <localfile>
        <log_format>audit</log_format>
        <location>/var/log/audit/audit.log</location>
      </localfile>

#. Restart the Wazuh agent to apply the changes:

   .. code-block:: console

      # systemctl restart wazuh-agent

#. Optionally create audit rules for the files and system calls you want to monitor. Use the ``auditctl`` command for a test, or a ``.rules`` file in ``/etc/audit/rules.d/`` to keep the rules after a restart. Events that match a rule carry its key in the ``rule.name`` field.

The **Threat Hunting** module of the Wazuh dashboard displays Linux audit findings. To check collection, run ``sudo ls /root`` as a regular user. In **Threat intelligence** > **Threat Hunting** > **Findings**, search for ``wazuh.integration.name: auditd``. A Sudo command executed - ``<USER_NAME>`` finding appears.
