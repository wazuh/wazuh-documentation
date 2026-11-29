.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to deploy the Wazuh agent on Linux with deployment variables that facilitate the task of installing, enrolling, and configuring the agent.

Deploying Wazuh agents on Linux endpoints
=========================================

For the supported versions, see :doc:`Requirements </user-manual/agent/agent-enrollment/requirements>`.

Install the Wazuh agent from the Wazuh repository. The ``WAZUH_ENROLLMENT_TOKEN`` and ``WAZUH_AGENT_NAME`` variables in the install command enroll the agent with the Wazuh manager when it first starts. To download the package instead, see :doc:`Packages list </installation-guide/packages-list>`.

Before you start, create an enrollment token on the Wazuh manager, as described in :ref:`Generate the enrollment token <generate_enrollment_token>`. You can also create it in the Wazuh dashboard, under **Agents management** > **Enrollment tokens**. The endpoint must reach the Wazuh manager on port 1517/TCP.

.. note::

   Run the commands below as root. If you use ``sudo``, put the variables after it, because ``sudo`` doesn't pass your environment variables to the command. For example, ``sudo WAZUH_ENROLLMENT_TOKEN='<ENROLLMENT_TOKEN>' WAZUH_AGENT_NAME='<AGENT_NAME>' apt-get install -y wazuh-agent``. To keep the token out of the shell history, install without the deployment variables, then enroll the agent from a token file, as :ref:`Troubleshooting Wazuh agent installation and startup <troubleshooting_agent_installation_linux>` describes.

.. _agent-installation-add-wazuh-repository:

Add the Wazuh repository
------------------------

Add the Wazuh repository to download the official packages.

Use the tab of your system's package manager. Use DNF on Red Hat Enterprise Linux 8 or later and compatible systems, and Yum on systems without DNF. Use ZYpp on SUSE, and APT on Debian and Ubuntu.

Run the following command to import the GPG key and add the Wazuh repository. On APT and ZYpp, the command also updates the package information.

.. tabs::

   .. group-tab:: APT

      .. code-block:: console

         # apt-get update && apt-get install -y gnupg apt-transport-https curl && \
           curl -fsS https://packages-staging.xdrsiem.wazuh.info/key/GPG-KEY-WAZUH | gpg --no-default-keyring --keyring gnupg-ring:/usr/share/keyrings/wazuh.gpg --import && \
           chmod 644 /usr/share/keyrings/wazuh.gpg && \
           echo "deb [signed-by=/usr/share/keyrings/wazuh.gpg] https://packages-staging.xdrsiem.wazuh.info/pre-release/|WAZUH_CURRENT_MAJOR|/apt/ unstable main" | tee /etc/apt/sources.list.d/wazuh.list && \
           apt-get update

   .. group-tab:: Yum

      .. code-block:: console

         # rpm --import https://packages-staging.xdrsiem.wazuh.info/key/GPG-KEY-WAZUH && \
           echo -e '[wazuh]\ngpgcheck=1\ngpgkey=https://packages-staging.xdrsiem.wazuh.info/key/GPG-KEY-WAZUH\nenabled=1\nname=EL-$releasever - Wazuh\nbaseurl=https://packages-staging.xdrsiem.wazuh.info/pre-release/|WAZUH_CURRENT_MAJOR|/yum/\nprotect=1' | tee /etc/yum.repos.d/wazuh.repo

   .. group-tab:: DNF

      .. code-block:: console

         # rpm --import https://packages-staging.xdrsiem.wazuh.info/key/GPG-KEY-WAZUH && \
           echo -e '[wazuh]\ngpgcheck=1\ngpgkey=https://packages-staging.xdrsiem.wazuh.info/key/GPG-KEY-WAZUH\nenabled=1\nname=EL-$releasever - Wazuh\nbaseurl=https://packages-staging.xdrsiem.wazuh.info/pre-release/|WAZUH_CURRENT_MAJOR|/yum/\npriority=1' | tee /etc/yum.repos.d/wazuh.repo

   .. group-tab:: ZYpp

      .. code-block:: console

         # rpm --import https://packages-staging.xdrsiem.wazuh.info/key/GPG-KEY-WAZUH && \
           cat > /etc/zypp/repos.d/wazuh.repo <<\EOF && zypper refresh
         [wazuh]
         gpgcheck=1
         gpgkey=https://packages-staging.xdrsiem.wazuh.info/key/GPG-KEY-WAZUH
         enabled=1
         name=Wazuh repository
         baseurl=https://packages-staging.xdrsiem.wazuh.info/pre-release/|WAZUH_CURRENT_MAJOR|/yum/
         EOF

Deploy a Wazuh agent
--------------------

Follow these steps to deploy the Wazuh agent on your Linux endpoint.

#. Select your package manager and run the following command. Replace ``<ENROLLMENT_TOKEN>`` with the token you created in :ref:`Generate the enrollment token <generate_enrollment_token>`. Replace ``<AGENT_NAME>`` with a name that no other agent uses, for example, the endpoint's host name. If you omit ``WAZUH_AGENT_NAME``, the agent enrolls under the host name. To set other options, such as the agent group, add more variables to this command. See :doc:`Deployment variables </user-manual/agent/agent-enrollment/deployment-variables/index>`.

   .. tabs::

      .. group-tab:: APT

         .. code-block:: console

            # WAZUH_ENROLLMENT_TOKEN='<ENROLLMENT_TOKEN>' WAZUH_AGENT_NAME='<AGENT_NAME>' apt-get install -y wazuh-agent|WAZUH_AGENT_DEB_PKG_INSTALL|

      .. group-tab:: Yum

         .. code-block:: console

            # WAZUH_ENROLLMENT_TOKEN='<ENROLLMENT_TOKEN>' WAZUH_AGENT_NAME='<AGENT_NAME>' yum install -y wazuh-agent|WAZUH_AGENT_RPM_PKG_INSTALL|

      .. group-tab:: DNF

         .. code-block:: console

            # WAZUH_ENROLLMENT_TOKEN='<ENROLLMENT_TOKEN>' WAZUH_AGENT_NAME='<AGENT_NAME>' dnf install -y wazuh-agent|WAZUH_AGENT_RPM_PKG_INSTALL|

      .. group-tab:: ZYpp

         .. code-block:: console

            # WAZUH_ENROLLMENT_TOKEN='<ENROLLMENT_TOKEN>' WAZUH_AGENT_NAME='<AGENT_NAME>' zypper install -y wazuh-agent|WAZUH_AGENT_ZYPP_PKG_INSTALL|

#. Enable and start the Wazuh agent service:

   .. tabs::

      .. group-tab:: Systemd

         .. code-block:: console

            # systemctl daemon-reload
            # systemctl enable wazuh-agent
            # systemctl start wazuh-agent

      .. group-tab:: SysV Init

         Choose one option according to your operating system.

         #. RPM-based operating systems:

            .. code-block:: console

               # chkconfig --add wazuh-agent
               # service wazuh-agent start

         #. Debian-based operating systems:

            .. code-block:: console

               # update-rc.d wazuh-agent defaults 95 10
               # service wazuh-agent start

      .. group-tab:: No service manager

         On some systems, you need to start the Wazuh agent manually:

         .. code-block:: console

            # /var/ossec/bin/wazuh-control start

#. Check that the Wazuh agent is enrolled and connected:

   .. code-block:: console

      # grep ^status /var/ossec/var/run/wazuh-agentd.state
      # grep 'Token bootstrap: enrollment succeeded' /var/ossec/logs/ossec.log

   The first command prints ``status='connected'``. If it prints ``status='pending'`` or ``status='disconnected'``, wait 30 seconds and run it again. The second prints a line that ends in ``Token bootstrap: enrollment succeeded; the manager's CA is now the agent's trust anchor.`` In the Wazuh dashboard, **Agents management** > **Summary** lists the agent as **Active**. Its first findings can take a few minutes to appear on a new deployment.

The deployment process is now complete, and the Wazuh agent is successfully running on your Linux endpoint.

.. _troubleshooting_agent_installation_linux:

Troubleshooting Wazuh agent installation and startup
-----------------------------------------------------

Right after enrolling, the Wazuh agent can be refused once and log ``credential rejected (401); re-enrolling.`` and ``Manager unreachable``. It enrolls again by itself and connects.

If ``systemctl start wazuh-agent`` failed or the agent didn't enroll, the cause is one of these:

-  The install command printed ``No manager configured [INFO_NO_MANAGER]``: the token didn't reach the installer, for example because ``sudo`` dropped it.
-  The install command printed ``deployment variables refused [ERR_BAD_TOKEN]``: the token changed when you copied it.
-  ``/var/ossec/logs/ossec.log`` shows ``Enrollment-token bootstrap failed``. The Wazuh manager refused the enrollment. For example, the token was revoked, expired, or used up, or another agent already uses the name. With a name that another agent uses, ``ossec.log`` shows ``Duplicate name`` instead, and the agent keeps running and retries.

In each case, stop the agent, save a valid token to a file, enroll the agent, delete the file, and start the agent. In the first two cases, the installer kept no agent name, so the agent enrolls under the endpoint's host name. Replace ``<TOKEN_FILE_PATH>`` with a file path, for example, ``/root/wazuh-token``. The first command waits for the token. Paste it, press **Enter**, and then press **Ctrl+D**.

If the manager refused the name (``Duplicate name``), either remove the other agent from the Wazuh manager, as :doc:`Remove agents </user-manual/agent/agent-management/remove-agents>` describes, or give this agent another name first: edit ``<agent_name>`` inside ``<enrollment>`` in ``/var/ossec/etc/ossec.conf``, then run the steps below.

.. code-block:: console
   :emphasize-lines: 2,3,4

   # systemctl stop wazuh-agent
   # (umask 077 && cat > <TOKEN_FILE_PATH>)
   # /var/ossec/bin/wazuh-agent-auth --token-file <TOKEN_FILE_PATH>
   # rm -f <TOKEN_FILE_PATH>
   # systemctl start wazuh-agent

Disable Wazuh updates
---------------------

The Wazuh agent works with a Wazuh manager of the same version or later. To keep an upgrade from taking the Wazuh agent past the Wazuh manager version, disable the Wazuh repository:

.. tabs::

   .. group-tab:: APT

      .. code-block:: console

         # sed -i "s/^deb /#deb /" /etc/apt/sources.list.d/wazuh.list
         # apt-get update

      Alternatively, you can set the package state to ``hold``. This action stops updates. To upgrade or uninstall the Wazuh agent later, run ``apt-mark unhold wazuh-agent`` first.

      .. code-block:: console

         # echo "wazuh-agent hold" | dpkg --set-selections

   .. group-tab:: Yum

      .. code-block:: console

         # sed -i "s/^enabled=1/enabled=0/" /etc/yum.repos.d/wazuh.repo

   .. group-tab:: DNF

      .. code-block:: console

         # sed -i "s/^enabled=1/enabled=0/" /etc/yum.repos.d/wazuh.repo

   .. group-tab:: ZYpp

      .. code-block:: console

         # sed -i "s/^enabled=1/enabled=0/" /etc/zypp/repos.d/wazuh.repo
