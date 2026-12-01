.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to install Wazuh agents on Linux, Windows, and macOS hosts without Internet access, using the agent package you download on a system with Internet access.

Install Wazuh agents on hosts without Internet access
=====================================================

Download the Wazuh agent packages separately. On the system with Internet access, download the package for each endpoint from :doc:`Packages list </installation-guide/packages-list>`, and copy it to the endpoint. Create an enrollment token on the Wazuh manager, as :ref:`Generate the enrollment token <generate_enrollment_token>` describes. On the Wazuh manager master node, run:

.. code-block:: console

   # /var/wazuh-manager/bin/wazuh-manager-authd --create-enrollment-token --address <WAZUH_MANAGER_ADDRESS>

The token is the only line on standard output, and it starts with ``eyJ``. Copy only that line. The ``id``, ``endpoint``, ``expires``, ``pin``, and ``credential`` lines go to standard error and describe the token. Don't paste the ``pin`` value as the token. If ``<WAZUH_MANAGER_ADDRESS>`` is an IP address, the command also prints a ``WARNING`` that the token stops working if that address changes. The token still works. Use a DNS name if the Wazuh manager's address can change.

In the following commands, replace ``<ENROLLMENT_TOKEN>`` with the token and ``<AGENT_NAME>`` with a name that no other agent uses. Use the file name of the package you downloaded.

For the graphical installers, the deployment variables, and troubleshooting, see the :doc:`Linux </installation-guide/wazuh-agent/wazuh-agent-package-linux>`, :doc:`Windows </installation-guide/wazuh-agent/wazuh-agent-package-windows>`, and :doc:`macOS </installation-guide/wazuh-agent/wazuh-agent-package-macos>` agent pages.

After you start the Wazuh agent, it shows as active in **Agents management** > **Summary** in the Wazuh dashboard.

Linux
-----

#. Install the package as root, from the directory that holds it:

   .. tabs::

      .. group-tab:: DEB

         .. code-block:: console

            # WAZUH_ENROLLMENT_TOKEN='<ENROLLMENT_TOKEN>' WAZUH_AGENT_NAME='<AGENT_NAME>' dpkg -i ./wazuh-agent_|WAZUH_CURRENT|-|WAZUH_AGENT_CURRENT_REV|_|WAZUH_AGENT_x64_DEB|.deb

      .. group-tab:: RPM

         .. code-block:: console

            # WAZUH_ENROLLMENT_TOKEN='<ENROLLMENT_TOKEN>' WAZUH_AGENT_NAME='<AGENT_NAME>' rpm -ivh ./wazuh-agent-|WAZUH_CURRENT|-|WAZUH_AGENT_CURRENT_REV|.|WAZUH_AGENT_x64_RPM|.rpm

#. Enable and start the Wazuh agent:

   .. code-block:: console

      # systemctl daemon-reload
      # systemctl enable --now wazuh-agent

#. Check that the Wazuh agent is connected. Run the following command as root:

   .. code-block:: console

      # grep status= /var/ossec/var/run/wazuh-agentd.state

   The output shows ``status='connected'``.

   If the token is malformed, the package still installs, but the Wazuh agent has no Wazuh manager configured. The installer prints ``deployment variables refused [ERR_BAD_TOKEN]`` and adds it to ``/var/ossec/logs/ossec.log``. To fix it, do one of the following:

   -  **Enroll the agent again.** The installer didn't write the name or group you gave, so first set them in the ``<enrollment>`` block of ``/var/ossec/etc/ossec.conf``, with ``<agent_name>`` and ``<groups>``. Without ``<agent_name>``, the agent enrolls with the host name. Then save a correct token to a file on the endpoint, and run ``/var/ossec/bin/wazuh-agent-auth --token-file <TOKEN_FILE_PATH>``, as :doc:`wazuh-agent-auth </user-manual/reference/tools/wazuh-agent-auth>` describes.
   -  **Reinstall the package.** Remove it with ``apt remove wazuh-agent``, ``dpkg --purge wazuh-agent``, or ``rpm -e wazuh-agent``, and install it again with all the deployment variables.

   Don't reinstall the same version without removing it, for example with ``apt install --reinstall`` or ``dnf reinstall``. That keeps the existing configuration: it reads only ``WAZUH_ENROLLMENT_TOKEN`` and ignores ``WAZUH_AGENT_NAME`` and the group.

Windows
-------

#. Run one of the following commands as an administrator, from the directory that holds the installer:

   .. tabs::

      .. group-tab:: CMD

         .. code-block:: doscon

            > start /wait wazuh-agent-|WAZUH_CURRENT_WINDOWS|-|WAZUH_REVISION_WINDOWS|.msi /q WAZUH_ENROLLMENT_TOKEN="<ENROLLMENT_TOKEN>" WAZUH_AGENT_NAME="<AGENT_NAME>"

      .. group-tab:: PowerShell

         .. code-block:: ps1con

            > Start-Process -FilePath ".\wazuh-agent-|WAZUH_CURRENT_WINDOWS|-|WAZUH_REVISION_WINDOWS|.msi" -ArgumentList '/q WAZUH_ENROLLMENT_TOKEN="<ENROLLMENT_TOKEN>" WAZUH_AGENT_NAME="<AGENT_NAME>"' -Wait

#. Start the Wazuh agent:

   .. tabs::

      .. group-tab:: CMD

         .. code-block:: doscon

            > NET START WazuhSvc

      .. group-tab:: PowerShell

         .. code-block:: ps1con

            > Start-Service wazuhsvc

macOS
-----

#. Run the command for your architecture as root, from the directory that holds the package. The command saves the token in ``/tmp/wazuh_envs``, and the installer deletes that file when it finishes.

   .. tabs::

      .. group-tab:: Intel

         .. code-block:: console

            # (umask 077 && echo "WAZUH_ENROLLMENT_TOKEN='<ENROLLMENT_TOKEN>'" > /tmp/wazuh_envs && echo "WAZUH_AGENT_NAME='<AGENT_NAME>'" >> /tmp/wazuh_envs) && installer -pkg wazuh-agent-|WAZUH_CURRENT_OSX|-|WAZUH_REVISION_OSX|.intel64.pkg -target /

      .. group-tab:: Apple silicon

         .. code-block:: console

            # (umask 077 && echo "WAZUH_ENROLLMENT_TOKEN='<ENROLLMENT_TOKEN>'" > /tmp/wazuh_envs && echo "WAZUH_AGENT_NAME='<AGENT_NAME>'" >> /tmp/wazuh_envs) && installer -pkg wazuh-agent-|WAZUH_CURRENT_OSX|-|WAZUH_REVISION_OSX|.arm64.pkg -target /

#. Start the Wazuh agent:

   .. code-block:: console

      # launchctl bootstrap system /Library/LaunchDaemons/com.wazuh.agent.plist
